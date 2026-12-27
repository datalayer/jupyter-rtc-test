/**
 * The backends of the TypeScript runtime, by level and name.
 *
 * - `crdt`: the CRDT library alone (yjs, loro-crdt), in one process;
 * - `notebook`: the notebook model (@jupyter/ydoc, @datalayer/loro-sync/notebook), in one process;
 * - `wire` and `jupyter`: run by the Python harness (`jupyter rtc-test run
 *   --level wire,jupyter`), whose room servers and clients are the ones Jupyter uses.
 */

import { Replica } from '../model';
import { Backend, BackendUnavailable, Level, Session } from './base';
import { InProcessSession } from './inprocess';

export * from './base';

type ReplicaFactory = (peer: number) => Replica;

async function replicaFactory(level: Level, backend: Backend): Promise<ReplicaFactory> {
  if (level === 'crdt') {
    const { YjsCrdtReplica, LoroCrdtReplica } = await import('./crdt');
    return backend === 'yjs' ? peer => new YjsCrdtReplica(peer) : peer => new LoroCrdtReplica(peer);
  }
  if (level === 'notebook') {
    if (backend === 'yjs') {
      const { YNotebookReplica } = await import('./notebookYjs');
      return peer => new YNotebookReplica(peer);
    }
    const { LoroNotebookReplica } = await import('./notebookLoro');
    return peer => new LoroNotebookReplica(peer);
  }
  throw new BackendUnavailable(
    `The ${level} level runs in the Python harness: jupyter rtc-test run --level ${level}`,
  );
}

/** A new session; rejects with `BackendUnavailable` when the backend cannot run here. */
export async function createSession(level: Level, backend: Backend): Promise<Session> {
  let factory: ReplicaFactory;
  try {
    factory = await replicaFactory(level, backend);
  } catch (error) {
    if (error instanceof BackendUnavailable) {
      throw error;
    }
    throw new BackendUnavailable(`${level}/${backend}: ${(error as Error).message}`);
  }
  return new InProcessSession(level, backend, factory);
}
