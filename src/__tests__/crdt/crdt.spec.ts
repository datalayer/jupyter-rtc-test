/** The CRDT-library layer: yjs and loro-crdt, through the same checks. */

import { LoroCrdtReplica, YjsCrdtReplica } from '../../bench/backends/crdt';
import { CHECKS, concurrentMove, Factory } from '../replicaChecks';

const REPLICAS: Record<string, Factory> = {
  yjs: peer => new YjsCrdtReplica(peer),
  loro: peer => new LoroCrdtReplica(peer),
};

describe.each(Object.keys(REPLICAS))('crdt replica on %s', backend => {
  it.each(Object.keys(CHECKS))('%s', check => {
    CHECKS[check](REPLICAS[backend]);
  });
});

describe('two clients move the same cell', () => {
  it('leaves two copies in Yjs, which has no move', () => {
    expect(concurrentMove(REPLICAS.yjs)).toEqual(['b', 'c', 'a', 'a']);
  });

  it('moves it once in a Loro movable list', () => {
    expect(concurrentMove(REPLICAS.loro)).toEqual(['b', 'c', 'a']);
  });
});
