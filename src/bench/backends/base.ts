/** The backend interface: a session of replicas that edit one document. */

import { Cell, Content, Replica } from '../model';

export const LEVELS = ['crdt', 'notebook', 'wire', 'jupyter'] as const;
export const BACKENDS = ['yjs', 'loro'] as const;
export type Level = (typeof LEVELS)[number];
export type Backend = (typeof BACKENDS)[number];

/** The backend does not exist at this level in this runtime, or what it needs is missing. */
export class BackendUnavailable extends Error {}

/** The backend cannot play this step of a scenario. */
export class Unsupported extends Error {}

/**
 * Bytes and messages a session put on the wire: `up` is client to server,
 * `down` is server to clients (the fan-out), `sync` is what an initial sync or
 * a catch-up exchanges in both directions.
 */
export class WireStats {
  upBytes = 0;
  upMessages = 0;
  downBytes = 0;
  downMessages = 0;
  syncBytes = 0;
  syncMessages = 0;

  reset(): void {
    this.upBytes = this.upMessages = this.downBytes = 0;
    this.downMessages = this.syncBytes = this.syncMessages = 0;
  }

  up(size: number): void {
    this.upBytes += size;
    this.upMessages += 1;
  }

  down(size: number): void {
    this.downBytes += size;
    this.downMessages += 1;
  }

  sync(size: number): void {
    this.syncBytes += size;
    this.syncMessages += 1;
  }

  get totalBytes(): number {
    return this.upBytes + this.downBytes + this.syncBytes;
  }
}

/**
 * A server (the hub) and the clients connected to it. Edits are made on
 * `replicas[i]`, synchronously. Nothing travels until `settle()`, which
 * delivers everything and resolves when every connected replica holds the
 * same operations: what clients do between two settles is concurrent.
 */
export interface Session {
  readonly level: Level;
  readonly backend: Backend;
  readonly wire: WireStats;
  readonly replicas: Replica[];
  readonly connected: Set<number>;
  /** Open the session with `clients` replicas that all hold `cells`. */
  start(clients: number, cells: Cell[]): Promise<void>;
  stop(): Promise<void>;
  settle(): Promise<void>;
  /** A new client joins and syncs. Resolves with its index in `replicas`. */
  join(): Promise<number>;
  /** The client goes offline; it keeps its replica and may edit it. */
  disconnect(client: number): Promise<void>;
  /** The client comes back and catches up, both ways. */
  reconnect(client: number): Promise<void>;
  /** The client is gone for good. */
  leave(client: number): Promise<void>;
  /**
   * The server drops its document and builds a new one from the content, then
   * every client catches up with its old replica.
   */
  reseed(): Promise<void>;
  /** The server's content, when the session can read it. */
  hubContent(): Content | undefined;
}
