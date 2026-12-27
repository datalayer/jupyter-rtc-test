/**
 * The notebook-model layer: `@jupyter/ydoc`'s YNotebook and loro-sync's
 * NotebookModel, through the same checks.
 */

import { LoroNotebookReplica } from '../../bench/backends/notebookLoro';
import { YNotebookReplica } from '../../bench/backends/notebookYjs';
import { CELLS, CHECKS, concurrentMove, Factory, pair, sync } from '../replicaChecks';

const REPLICAS: Record<string, Factory> = {
  yjs: peer => new YNotebookReplica(peer),
  loro: peer => new LoroNotebookReplica(peer),
};

describe.each(Object.keys(REPLICAS))('notebook replica on %s', backend => {
  it.each(Object.keys(CHECKS))('%s', check => {
    CHECKS[check](REPLICAS[backend]);
  });
});

describe('nbformat', () => {
  it('is what YNotebook holds', () => {
    const replica = new YNotebookReplica(1);
    replica.load(CELLS);
    const notebook = replica.notebook.toJSON();
    expect(notebook.nbformat).toBe(4);
    expect(notebook.cells.map(cell => [cell.id, cell.cell_type, cell.source])).toEqual(
      CELLS.map(cell => [cell.id, 'code', cell.source]),
    );
  });

  it('is what the Loro notebook holds', () => {
    const replica = new LoroNotebookReplica(1);
    replica.load(CELLS);
    const notebook = replica.notebook.toJSON();
    expect(notebook.nbformat).toBe(4);
    expect(notebook.cells.map(cell => [cell.id, cell.cell_type, cell.source])).toEqual(
      CELLS.map(cell => [cell.id, 'code', cell.source]),
    );
    expect(replica.notebook.cellIds).toEqual(['a', 'b', 'c']);
  });
});

describe('two clients move the same cell', () => {
  it('leaves two copies in a YNotebook, which has no move', () => {
    expect(concurrentMove(REPLICAS.yjs)).toEqual(['b', 'c', 'a', 'a']);
  });

  it('moves it once in the Loro tree', () => {
    expect(concurrentMove(REPLICAS.loro)).toEqual(['b', 'c', 'a']);
  });
});

describe('typing in a cell another client moved', () => {
  const play = (factory: Factory) => {
    const [first, second] = pair(factory);
    first.moveCell(0, 2);
    second.insertText(0, 5, ' typed');
    sync(first, second);
    sync(second, first);
    expect(first.toJSON()).toEqual(second.toJSON());
    return first.toJSON().cells[2];
  };

  it('is lost in a YNotebook: the moved cell is a copy made before the typing arrived', () => {
    expect(play(REPLICAS.yjs)).toEqual({ id: 'a', source: 'alpha', outputs: [] });
  });

  it('stays in the Loro tree: the cell is the same node', () => {
    expect(play(REPLICAS.loro)).toEqual({ id: 'a', source: 'alpha typed', outputs: [] });
  });
});
