/** The notebook-model level on Yjs: `@jupyter/ydoc`'s `YNotebook`, through its own API. */

import { YCodeCell, YNotebook } from '@jupyter/ydoc';
import { Cell, Content, Replica, toNbformat, toNbformatCell } from '../model';
import { YDocReplica } from './docs';

function joined(text: unknown): string {
  return Array.isArray(text) ? text.join('') : String(text ?? '');
}

export class YNotebookReplica extends YDocReplica implements Replica {
  readonly notebook: YNotebook;

  constructor(peer: number) {
    const notebook = new YNotebook();
    super(peer, notebook.ydoc);
    // No presence here: the awareness would keep a timer alive in the process.
    notebook.awareness.destroy();
    this.notebook = notebook;
  }

  load(cells: Cell[]): void {
    this.notebook.fromJSON(toNbformat(cells) as any);
  }

  cellCount(): number {
    return this.notebook.cells.length;
  }

  insertCell(index: number, id: string, source: string): void {
    this.notebook.insertCell(index, toNbformatCell({ id, source, outputs: [] }) as any);
  }

  deleteCell(index: number): void {
    this.notebook.deleteCell(index);
  }

  moveCell(fromIndex: number, toIndex: number): void {
    // YNotebook deletes the cell and inserts a copy: Yjs has no move.
    this.notebook.moveCell(fromIndex, toIndex);
  }

  textLength(cell: number): number {
    return this.notebook.getCell(cell).ysource.length;
  }

  insertText(cell: number, position: number, text: string): void {
    this.notebook.getCell(cell).updateSource(position, position, text);
  }

  deleteText(cell: number, position: number, length: number): void {
    this.notebook.getCell(cell).updateSource(position, position + length);
  }

  setSource(cell: number, text: string): void {
    this.notebook.getCell(cell).setSource(text);
  }

  appendOutput(cell: number, text: string): void {
    const target = this.notebook.getCell(cell) as YCodeCell;
    const count: number = target.ymodel.get('outputs').length;
    if (count === 0) {
      target.updateOutputs(0, 0, [{ output_type: 'stream', name: 'stdout', text }]);
    } else {
      target.appendStreamOutput(count - 1, text);
    }
  }

  toJSON(): Content {
    return {
      cells: this.notebook.cells.map(cell => ({
        id: cell.id,
        source: cell.getSource(),
        outputs:
          cell.cell_type === 'code'
            ? (cell as YCodeCell).getOutputs().map(output => joined(output.text))
            : [],
      })),
    };
  }
}
