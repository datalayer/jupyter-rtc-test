"""Per-round cost of importing concurrent edits, with loro alone.

N documents share a text. Each round every document inserts one character,
then every document imports the others' updates of that round in one batch.
The work per round is the same, so the time per import should stay flat.

    python loro_import_rounds.py [documents] [rounds]
"""
import random
import sys
import time

import loro
from loro import ExportMode, LoroDoc

documents = int(sys.argv[1]) if len(sys.argv) > 1 else 100
rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 10

random.seed(1)
first = LoroDoc()
first.get_text("text").insert(0, "x" * 800)
first.commit()
snapshot = first.export(ExportMode.Snapshot())

docs, outboxes = [], []
for peer in range(1, documents + 1):
    doc = LoroDoc()
    doc.peer_id = peer
    doc.import_(snapshot)
    outbox = []
    # Keep the subscription: it ends when its handle is dropped.
    outboxes.append((outbox, doc.subscribe_local_update(lambda update, outbox=outbox: outbox.append(update) or True)))
    docs.append(doc)

version = getattr(loro, "__version__", None)
if version is None:
    from importlib.metadata import version as installed
    version = installed("loro")
print(f"loro {version}, {documents} documents, {rounds} rounds")
for number in range(rounds):
    for doc in docs:
        text = doc.get_text("text")
        text.insert(random.randrange(len(text.to_string()) + 1), "k")
        doc.commit()
    updates = [list(outbox) for outbox, _ in outboxes]
    for outbox, _ in outboxes:
        outbox.clear()
    spent = 0
    for index, doc in enumerate(docs):
        others = [update for other, batch in enumerate(updates) if other != index for update in batch]
        start = time.perf_counter_ns()
        doc.import_batch(others)
        spent += time.perf_counter_ns() - start
    assert all(doc.get_text("text").to_string() == docs[0].get_text("text").to_string() for doc in docs)
    print(f"round {number + 1}: {spent / 1e6 / documents:6.2f} ms per import_batch of {documents - 1} updates")
