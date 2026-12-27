/**
 * What every backend edits: an ordered list of cells. A cell is
 * `{id, source, outputs}`: its source is text, its outputs are stream texts.
 * The Python harness has the same model in `jupyter_rtc_test/bench/model.py`.
 */

import { Rng } from './rng';

export type Cell = { id: string; source: string; outputs: string[] };
export type Content = { cells: Cell[] };

export function makeCell(id: string, source = '', outputs: string[] = []): Cell {
  return { id, source, outputs: [...outputs] };
}

/** The cells a scenario starts from or loads. */
export function generateCells(
  rng: Rng,
  cells: number,
  cellSize = 0,
  outputs = 0,
  outputSize = 0,
): Cell[] {
  const out: Cell[] = [];
  for (let index = 0; index < cells; index++) {
    const source = rng.text(cellSize);
    const texts: string[] = [];
    for (let o = 0; o < outputs; o++) {
      texts.push(rng.text(outputSize));
    }
    out.push(makeCell(`cell-${index}`, source, texts));
  }
  return out;
}

export type NbformatCell = {
  id: string;
  cell_type: 'code';
  source: string;
  metadata: Record<string, never>;
  execution_count: null;
  outputs: Array<{ output_type: 'stream'; name: 'stdout'; text: string }>;
};

export function toNbformatCell(cell: Cell): NbformatCell {
  return {
    id: cell.id,
    cell_type: 'code',
    source: cell.source,
    metadata: {},
    execution_count: null,
    outputs: cell.outputs.map(text => ({ output_type: 'stream', name: 'stdout', text })),
  };
}

/** The cells as an nbformat notebook. */
export function toNbformat(cells: Cell[]) {
  return { cells: cells.map(toNbformatCell), metadata: {}, nbformat: 4, nbformat_minor: 5 };
}

/** The edits of a scenario. Positions are character indexes, cells are addressed by position. */
export interface Editable {
  /** Replace the whole content. */
  load(cells: Cell[]): void;
  cellCount(): number;
  insertCell(index: number, id: string, source: string): void;
  deleteCell(index: number): void;
  /** Move a cell so that it ends at `toIndex`. */
  moveCell(fromIndex: number, toIndex: number): void;
  textLength(cell: number): number;
  insertText(cell: number, position: number, text: string): void;
  deleteText(cell: number, position: number, length: number): void;
  /** Replace a cell's source, the way the level's API does it. */
  setSource(cell: number, text: string): void;
  /** Append to the cell's stream output, as a kernel printing does. */
  appendOutput(cell: number, text: string): void;
  toJSON(): Content;
}

/** One participant's copy of the document, and what a transport needs from it. */
export interface Replica extends Editable {
  /** What this replica has, as the library encodes it (state or version vector). */
  version(): Uint8Array;
  /** What a peer at `version` misses; everything without one. */
  updatesSince(version?: Uint8Array): Uint8Array;
  /** Apply bytes that came from a peer. */
  applyUpdate(update: Uint8Array): void;
  /** The updates of the local edits made since the last call, in order. */
  takeUpdates(): Uint8Array[];
  /** The whole document as the library persists it. */
  snapshot(): Uint8Array;
  /** Read a snapshot into a new, empty document of the library (timed as the decode). */
  decodeSnapshot(data: Uint8Array): void;
  /** Whether a peer at `version` must be sent something. */
  hasMoreThan(version: Uint8Array): boolean;
  /** Equal on two replicas exactly when they hold the same operations. */
  fingerprint(): string;
}

export function bytesKey(bytes: Uint8Array): string {
  let out = '';
  for (let i = 0; i < bytes.length; i++) {
    out += String.fromCharCode(bytes[i]);
  }
  return out;
}

/**
 * A plain list of cells that receives the same edits, in the order they were
 * issued. It is the expected result wherever a scenario defines one.
 */
export class Oracle implements Editable {
  cells: Cell[] = [];

  load(cells: Cell[]): void {
    this.cells = cells.map(c => makeCell(c.id, c.source, c.outputs));
  }

  cellCount(): number {
    return this.cells.length;
  }

  insertCell(index: number, id: string, source: string): void {
    this.cells.splice(index, 0, makeCell(id, source));
  }

  deleteCell(index: number): void {
    if (index >= 0 && index < this.cells.length) {
      this.cells.splice(index, 1);
    }
  }

  moveCell(fromIndex: number, toIndex: number): void {
    if (fromIndex >= 0 && fromIndex < this.cells.length) {
      const [cell] = this.cells.splice(fromIndex, 1);
      this.cells.splice(toIndex, 0, cell);
    }
  }

  textLength(cell: number): number {
    return this.cells[cell].source.length;
  }

  insertText(cell: number, position: number, text: string): void {
    const target = this.cells[cell];
    if (target) {
      target.source = target.source.slice(0, position) + text + target.source.slice(position);
    }
  }

  deleteText(cell: number, position: number, length: number): void {
    const target = this.cells[cell];
    if (target) {
      target.source = target.source.slice(0, position) + target.source.slice(position + length);
    }
  }

  setSource(cell: number, text: string): void {
    this.cells[cell].source = text;
  }

  appendOutput(cell: number, text: string): void {
    const outputs = this.cells[cell].outputs;
    if (outputs.length) {
      outputs[outputs.length - 1] += text;
    } else {
      outputs.push(text);
    }
  }

  toJSON(): Content {
    return { cells: this.cells.map(c => makeCell(c.id, c.source, c.outputs)) };
  }
}
