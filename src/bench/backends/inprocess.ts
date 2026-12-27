/**
 * A session in one process: a hub replica relays updates between client
 * replicas, as a room server does, without a network. What it measures is
 * the library (or the notebook model) alone.
 */

import { Cell, Content, Replica } from '../model';
import { Backend, Level, Session, WireStats } from './base';

const HUB_PEER = 1_000_000;

export class InProcessSession implements Session {
  readonly wire = new WireStats();
  replicas: Replica[] = [];
  connected = new Set<number>();
  private hub!: Replica;
  private hubPeer = HUB_PEER;

  constructor(
    readonly level: Level,
    readonly backend: Backend,
    private readonly factory: (peer: number) => Replica,
  ) {}

  async start(clients: number, cells: Cell[]): Promise<void> {
    this.hub = this.factory(this.hubPeer);
    this.replicas = [];
    for (let index = 0; index < clients; index++) {
      this.replicas.push(this.factory(index + 1));
      this.connected.add(index);
    }
    this.replicas[0].load(cells);
    await this.settle();
  }

  async stop(): Promise<void> {
    this.replicas = [];
    this.connected = new Set();
  }

  private relay(source: number | undefined, update: Uint8Array): void {
    const size = update.length;
    if (source !== undefined) {
      this.wire.up(size);
      this.hub.applyUpdate(update);
    }
    for (const index of this.connected) {
      if (index !== source) {
        this.replicas[index].applyUpdate(update);
        this.wire.down(size);
      }
    }
  }

  private online(): number[] {
    return [...this.connected].sort((a, b) => a - b);
  }

  async settle(): Promise<void> {
    // One pass is enough: applying a remote update creates no local one.
    for (const index of this.online()) {
      for (const update of this.replicas[index].takeUpdates()) {
        this.relay(index, update);
      }
    }
    for (const update of this.hub.takeUpdates()) {
      this.relay(undefined, update);
    }
  }

  /** The two-way catch-up of a (re)connecting client. */
  private sync(client: number): void {
    const replica = this.replicas[client];
    replica.takeUpdates(); // what it queued offline travels in the catch-up
    const wire = this.wire;
    const version = replica.version();
    wire.sync(version.length);
    const missing = this.hub.updatesSince(version);
    wire.sync(missing.length);
    replica.applyUpdate(missing);
    const hubVersion = this.hub.version();
    wire.sync(hubVersion.length);
    if (!replica.hasMoreThan(hubVersion)) {
      return;
    }
    const offlineEdits = replica.updatesSince(hubVersion);
    wire.sync(offlineEdits.length);
    this.hub.applyUpdate(offlineEdits);
    for (const index of this.connected) {
      if (index !== client) {
        this.replicas[index].applyUpdate(offlineEdits);
        wire.down(offlineEdits.length);
      }
    }
  }

  async join(): Promise<number> {
    this.replicas.push(this.factory(this.replicas.length + 1));
    const client = this.replicas.length - 1;
    this.connected.add(client);
    this.sync(client);
    return client;
  }

  async disconnect(client: number): Promise<void> {
    this.connected.delete(client);
  }

  async reconnect(client: number): Promise<void> {
    this.connected.add(client);
    this.sync(client);
  }

  async leave(client: number): Promise<void> {
    this.connected.delete(client);
  }

  async reseed(): Promise<void> {
    const content = this.hub.toJSON();
    this.hubPeer += 1;
    this.hub = this.factory(this.hubPeer);
    this.hub.load(content.cells);
    this.hub.takeUpdates();
    for (const client of this.online()) {
      this.sync(client);
    }
  }

  hubContent(): Content | undefined {
    return this.hub.toJSON();
  }
}
