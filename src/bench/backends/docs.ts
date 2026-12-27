/** The transport half of a replica, per CRDT library. */

import { LoroDoc, VersionVector } from 'loro-crdt';
import * as Y from 'yjs';

/** The origin given to what a peer sent, so that it is not sent back. */
const REMOTE = 'rtc-test:remote';

/** A replica held in a Yjs document. */
export abstract class YDocReplica {
  readonly doc: Y.Doc;
  private pending: Uint8Array[] = [];

  constructor(peer: number, doc?: Y.Doc) {
    this.doc = doc ?? new Y.Doc();
    this.doc.clientID = peer;
    this.doc.on('update', (update: Uint8Array, origin: unknown) => {
      if (origin !== REMOTE) {
        this.pending.push(update);
      }
    });
  }

  version(): Uint8Array {
    return Y.encodeStateVector(this.doc);
  }

  updatesSince(version?: Uint8Array): Uint8Array {
    return Y.encodeStateAsUpdate(this.doc, version);
  }

  applyUpdate(update: Uint8Array): void {
    Y.applyUpdate(this.doc, update, REMOTE);
  }

  takeUpdates(): Uint8Array[] {
    const pending = this.pending;
    this.pending = [];
    return pending;
  }

  snapshot(): Uint8Array {
    return Y.encodeStateAsUpdate(this.doc);
  }

  decodeSnapshot(data: Uint8Array): void {
    Y.applyUpdate(new Y.Doc(), data);
  }

  hasMoreThan(_version: Uint8Array): boolean {
    // The delete set is not in the state vector: the y-protocol always
    // answers a sync step 1 with a step 2.
    return true;
  }

  fingerprint(): string {
    // State vector and delete set: a deletion does not move the state vector.
    // Sorted: two encodings of one snapshot may order clients differently.
    const snapshot = Y.snapshot(this.doc);
    const state = [...snapshot.sv.entries()].map(([client, clock]) => `${client}:${clock}`).sort();
    const deleted = [...snapshot.ds.clients.entries()]
      .map(([client, ranges]) => `${client}:${ranges.map(range => `${range.clock}+${range.len}`).join('|')}`)
      .sort();
    return `${state.join(',')};${deleted.join(',')}`;
  }
}

/** A replica held in a Loro document. */
export abstract class LoroDocReplica {
  readonly doc: LoroDoc;
  private pending: Uint8Array[] = [];

  constructor(peer: number) {
    this.doc = new LoroDoc();
    this.doc.setPeerId(BigInt(peer));
    this.doc.subscribeLocalUpdates(update => {
      this.pending.push(update);
    });
  }

  version(): Uint8Array {
    return this.doc.oplogVersion().encode();
  }

  updatesSince(version?: Uint8Array): Uint8Array {
    return this.doc.export({
      mode: 'update',
      from: version && version.length ? VersionVector.decode(version) : undefined,
    });
  }

  applyUpdate(update: Uint8Array): void {
    this.doc.import(update);
  }

  takeUpdates(): Uint8Array[] {
    const pending = this.pending;
    this.pending = [];
    return pending;
  }

  snapshot(): Uint8Array {
    return this.doc.export({ mode: 'snapshot' });
  }

  decodeSnapshot(data: Uint8Array): void {
    new LoroDoc().import(data);
  }

  hasMoreThan(version: Uint8Array): boolean {
    // The version vector covers every operation, deletions included.
    const theirs = VersionVector.decode(version).toJSON();
    for (const [peer, counter] of this.doc.oplogVersion().toJSON()) {
      if ((theirs.get(peer) ?? 0) < counter) {
        return true;
      }
    }
    return false;
  }

  fingerprint(): string {
    // Sorted: two encodings of one vector may order peers differently.
    return [...this.doc.oplogVersion().toJSON()]
      .map(([peer, counter]) => `${peer}:${counter}`)
      .sort()
      .join(',');
  }
}
