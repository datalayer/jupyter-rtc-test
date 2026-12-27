/**
 * The notebook-model level on Loro: loro-sync's `NotebookModel` (one
 * LoroTree), through its own API.
 */

import { NotebookModel } from '@datalayer/loro-sync/notebook';
import { Cell, Content, Replica, toNbformat } from '../model';
import { LoroDocReplica } from './docs';

export class LoroNotebookReplica extends LoroDocReplica implements Replica {
  readonly notebook: NotebookModel;

  constructor(peer: number) {
    super(peer);
    this.notebook = new NotebookModel(this.doc, { origin: 'rtc-test' });
  }

  private cell(index: number) {
    const cell = this.notebook.cellAt(index);
    if (!cell) {
      throw new RangeError(`No cell at index ${index}`);
    }
    return cell;
  }

  load(cells: Cell[]): void {
    this.notebook.fromJSON(toNbformat(cells));
  }

  cellCount(): number {
    return this.notebook.length;
  }

  insertCell(index: number, id: string, source: string): void {
    this.notebook.insertCell({ cell_type: 'code', id, source }, index);
  }

  deleteCell(index: number): void {
    this.notebook.deleteCell(this.cell(index).id);
  }

  moveCell(fromIndex: number, toIndex: number): void {
    this.notebook.moveCell(this.cell(fromIndex).id, toIndex);
  }

  textLength(cell: number): number {
    return this.cell(cell).sourceText.length;
  }

  insertText(cell: number, position: number, text: string): void {
    this.cell(cell).spliceSource(position, 0, text);
  }

  deleteText(cell: number, position: number, length: number): void {
    this.cell(cell).spliceSource(position, length);
  }

  setSource(cell: number, text: string): void {
    this.cell(cell).setSource(text);
  }

  appendOutput(cell: number, text: string): void {
    this.cell(cell).appendOutput({ output_type: 'stream', name: 'stdout', text });
  }

  toJSON(): Content {
    if (!this.notebook.isInitialized) {
      return { cells: [] };
    }
    return {
      cells: this.notebook.toJSON().cells.map(cell => ({
        id: cell.id,
        source: Array.isArray(cell.source) ? cell.source.join('') : cell.source,
        outputs: (cell.outputs ?? []).map(output =>
          Array.isArray(output.text) ? output.text.join('') : String(output.text ?? ''),
        ),
      })),
    };
  }
}
