/**
 * Correctness checks every replica must pass, whatever its library or level:
 * the TypeScript twin of `jupyter_rtc_test/tests/replica_checks.py`.
 */

import { Cell, makeCell, Oracle, Replica } from '../bench/model';

export type Factory = (peer: number) => Replica;

export const CELLS: Cell[] = [makeCell('a', 'alpha'), makeCell('b', 'beta', ['out']), makeCell('c', '')];

/** Deliver the local updates of `source` to `target`. */
export function sync(source: Replica, target: Replica): void {
  for (const update of source.takeUpdates()) {
    target.applyUpdate(update);
  }
}

/** Two replicas that hold the same cells. */
export function pair(factory: Factory): [Replica, Replica] {
  const first = factory(1);
  const second = factory(2);
  first.load(CELLS);
  sync(first, second);
  second.takeUpdates();
  return [first, second];
}

const ids = (replica: Replica) => replica.toJSON().cells.map(cell => cell.id);

export const CHECKS: Record<string, (factory: Factory) => void> = {
  'edits match the oracle': factory => {
    const replica = factory(1);
    const oracle = new Oracle();
    for (const target of [replica, oracle]) {
      target.load(CELLS);
      target.insertText(0, 5, '!');
      target.insertText(0, 0, '>');
      target.deleteText(1, 1, 2);
      target.insertCell(1, 'd', 'delta');
      target.moveCell(0, 2);
      target.deleteCell(3);
      target.setSource(0, 'replaced');
      target.appendOutput(1, 'one ');
      target.appendOutput(1, 'two');
    }
    expect(replica.toJSON()).toEqual(oracle.toJSON());
    expect(replica.cellCount()).toBe(3);
    expect(replica.textLength(0)).toBe('replaced'.length);
  },

  'load replaces the content': factory => {
    const replica = factory(1);
    replica.load(CELLS);
    replica.load([makeCell('z', 'only')]);
    expect(replica.toJSON()).toEqual({ cells: [makeCell('z', 'only')] });
  },

  'updates reach a peer': factory => {
    const [first, second] = pair(factory);
    expect(second.toJSON()).toEqual({ cells: CELLS });
    first.insertText(2, 0, 'typed');
    first.appendOutput(0, 'printed');
    sync(first, second);
    expect(second.toJSON()).toEqual(first.toJSON());
    expect(second.toJSON().cells[2].source).toBe('typed');
    expect(second.toJSON().cells[0].outputs).toEqual(['printed']);
  },

  'local edits become updates, in order': factory => {
    const [first] = pair(factory);
    first.insertText(0, 0, 'x');
    first.insertText(0, 1, 'y');
    const updates = first.takeUpdates();
    expect(updates.length).toBeGreaterThanOrEqual(1);
    expect(updates.every(update => update.length > 0)).toBe(true);
    expect(first.takeUpdates()).toEqual([]);
  },

  'remote updates are not sent back': factory => {
    const [first, second] = pair(factory);
    first.insertText(0, 0, 'x');
    sync(first, second);
    expect(second.takeUpdates()).toEqual([]);
  },

  'concurrent typing converges': factory => {
    const [first, second] = pair(factory);
    first.insertText(0, 0, 'AAA');
    second.insertText(0, 5, 'BBB');
    sync(first, second);
    sync(second, first);
    expect(first.toJSON()).toEqual(second.toJSON());
    const source = first.toJSON().cells[0].source;
    expect(source.length).toBe('alpha'.length + 6);
    expect(source).toContain('AAA');
    expect(source).toContain('BBB');
  },

  'concurrent cell inserts converge': factory => {
    const [first, second] = pair(factory);
    first.insertCell(0, 'x', 'from first');
    second.insertCell(3, 'y', 'from second');
    sync(first, second);
    sync(second, first);
    expect(first.toJSON()).toEqual(second.toJSON());
    expect(ids(first).sort()).toEqual(['a', 'b', 'c', 'x', 'y']);
  },

  'a deletion reaches a peer': factory => {
    const [first, second] = pair(factory);
    first.deleteText(0, 0, 3);
    first.deleteCell(2);
    sync(first, second);
    expect(second.toJSON()).toEqual(first.toJSON());
    expect(second.fingerprint()).toBe(first.fingerprint());
    expect(ids(second)).toEqual(['a', 'b']);
  },

  'the fingerprint tells replicas apart': factory => {
    const [first, second] = pair(factory);
    expect(first.fingerprint()).toBe(second.fingerprint());
    first.insertText(0, 0, 'x');
    expect(first.fingerprint()).not.toBe(second.fingerprint());
    sync(first, second);
    expect(first.fingerprint()).toBe(second.fingerprint());
  },

  'two replicas catch up both ways': factory => {
    const [first, second] = pair(factory);
    first.insertText(0, 0, 'one');
    second.insertText(1, 0, 'two');
    second.insertCell(3, 'late', '');
    first.takeUpdates();
    second.takeUpdates();
    second.applyUpdate(first.updatesSince(second.version()));
    first.applyUpdate(second.updatesSince(first.version()));
    expect(first.toJSON()).toEqual(second.toJSON());
    expect(first.toJSON().cells[0].source).toBe('onealpha');
    expect(first.toJSON().cells[1].source).toBe('twobeta');
    expect(first.cellCount()).toBe(4);
  },

  'a snapshot restores a replica': factory => {
    const [first] = pair(factory);
    first.insertText(0, 0, 'x');
    const restored = factory(3);
    restored.applyUpdate(first.snapshot());
    expect(restored.toJSON()).toEqual(first.toJSON());
    expect(restored.takeUpdates()).toEqual([]);
    expect(first.updatesSince().length).toBeGreaterThan(0);
  },
};

/** Two clients move the same cell at the same time: the ids, in order, afterwards. */
export function concurrentMove(factory: Factory): string[] {
  const [first, second] = pair(factory);
  first.moveCell(0, 2);
  second.moveCell(0, 2);
  sync(first, second);
  sync(second, first);
  expect(first.toJSON()).toEqual(second.toJSON());
  return ids(first);
}
