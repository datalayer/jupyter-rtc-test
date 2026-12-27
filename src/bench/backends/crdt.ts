/**
 * The CRDT-library level: the cells as each library's own shared types (an
 * array of maps with a text and an array of texts), no notebook model.
 *
 * A move is what the library offers: Yjs has none, so a cell is deleted and
 * inserted again (as JupyterLab does); Loro's movable list moves it.
 * Replacing a source deletes the text and inserts the new one in both.
 */

import { LoroList, LoroMap, LoroMovableList, LoroText } from 'loro-crdt';
import * as Y from 'yjs';
import { Cell, Content, Replica } from '../model';
import { LoroDocReplica, YDocReplica } from './docs';

type YCell = Y.Map<any>;

function ycell(id: string, source: string, outputs: string[]): YCell {
  const cell = new Y.Map<any>();
  cell.set('id', id);
  cell.set('source', new Y.Text(source));
  const streams = new Y.Array<Y.Text>();
  streams.push(outputs.map(output => new Y.Text(output)));
  cell.set('outputs', streams);
  return cell;
}

export class YjsCrdtReplica extends YDocReplica implements Replica {
  private readonly cells: Y.Array<YCell>;

  constructor(peer: number) {
    super(peer);
    this.cells = this.doc.getArray<YCell>('cells');
  }

  private source(cell: number): Y.Text {
    return this.cells.get(cell).get('source');
  }

  load(cells: Cell[]): void {
    this.doc.transact(() => {
      this.cells.delete(0, this.cells.length);
      this.cells.push(cells.map(c => ycell(c.id, c.source, c.outputs)));
    });
  }

  cellCount(): number {
    return this.cells.length;
  }

  insertCell(index: number, id: string, source: string): void {
    this.cells.insert(index, [ycell(id, source, [])]);
  }

  deleteCell(index: number): void {
    this.cells.delete(index, 1);
  }

  moveCell(fromIndex: number, toIndex: number): void {
    this.doc.transact(() => {
      const cell = this.cells.get(fromIndex);
      const copy = ycell(
        cell.get('id'),
        cell.get('source').toString(),
        (cell.get('outputs') as Y.Array<Y.Text>).map(output => output.toString()),
      );
      this.cells.delete(fromIndex, 1);
      this.cells.insert(toIndex, [copy]);
    });
  }

  textLength(cell: number): number {
    return this.source(cell).length;
  }

  insertText(cell: number, position: number, text: string): void {
    this.source(cell).insert(position, text);
  }

  deleteText(cell: number, position: number, length: number): void {
    this.source(cell).delete(position, length);
  }

  setSource(cell: number, text: string): void {
    const source = this.source(cell);
    this.doc.transact(() => {
      source.delete(0, source.length);
      source.insert(0, text);
    });
  }

  appendOutput(cell: number, text: string): void {
    const outputs: Y.Array<Y.Text> = this.cells.get(cell).get('outputs');
    if (outputs.length === 0) {
      outputs.push([new Y.Text(text)]);
    } else {
      const stream = outputs.get(outputs.length - 1);
      stream.insert(stream.length, text);
    }
  }

  toJSON(): Content {
    return {
      cells: this.cells.map(cell => ({
        id: cell.get('id'),
        source: cell.get('source').toString(),
        outputs: (cell.get('outputs') as Y.Array<Y.Text>).map(output => output.toString()),
      })),
    };
  }
}

export class LoroCrdtReplica extends LoroDocReplica implements Replica {
  private readonly cells: LoroMovableList;

  constructor(peer: number) {
    super(peer);
    this.cells = this.doc.getMovableList('cells');
  }

  private write(index: number, id: string, source: string, outputs: string[]): void {
    const cell = this.cells.insertContainer(index, new LoroMap());
    cell.set('id', id);
    const text = cell.setContainer('source', new LoroText());
    if (source) {
      text.insert(0, source);
    }
    const streams = cell.setContainer('outputs', new LoroList());
    for (const output of outputs) {
      const stream = streams.pushContainer(new LoroText());
      if (output) {
        stream.insert(0, output);
      }
    }
  }

  private cell(index: number): LoroMap {
    return this.cells.get(index) as LoroMap;
  }

  private source(cell: number): LoroText {
    return this.cell(cell).get('source') as LoroText;
  }

  load(cells: Cell[]): void {
    this.cells.clear();
    cells.forEach((cell, index) => this.write(index, cell.id, cell.source, cell.outputs));
    this.doc.commit();
  }

  cellCount(): number {
    return this.cells.length;
  }

  insertCell(index: number, id: string, source: string): void {
    this.write(index, id, source, []);
    this.doc.commit();
  }

  deleteCell(index: number): void {
    this.cells.delete(index, 1);
    this.doc.commit();
  }

  moveCell(fromIndex: number, toIndex: number): void {
    this.cells.move(fromIndex, toIndex);
    this.doc.commit();
  }

  textLength(cell: number): number {
    return this.source(cell).length;
  }

  insertText(cell: number, position: number, text: string): void {
    this.source(cell).insert(position, text);
    this.doc.commit();
  }

  deleteText(cell: number, position: number, length: number): void {
    this.source(cell).delete(position, length);
    this.doc.commit();
  }

  setSource(cell: number, text: string): void {
    const source = this.source(cell);
    if (source.length) {
      source.delete(0, source.length);
    }
    if (text) {
      source.insert(0, text);
    }
    this.doc.commit();
  }

  appendOutput(cell: number, text: string): void {
    const outputs = this.cell(cell).get('outputs') as LoroList;
    const stream =
      outputs.length === 0
        ? outputs.pushContainer(new LoroText())
        : (outputs.get(outputs.length - 1) as LoroText);
    stream.insert(stream.length, text);
    this.doc.commit();
  }

  toJSON(): Content {
    const cells = this.cells.toJSON() as Array<{ id: string; source: string; outputs: string[] }>;
    return {
      cells: cells.map(cell => ({ id: cell.id, source: cell.source, outputs: [...cell.outputs] })),
    };
  }
}
