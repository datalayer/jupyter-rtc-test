# Correctness

Speed is half of the comparison. The other half is whether the replicas end up with the right notebook. Every run checks it, and a few scenarios exist only for that: the trouble spots.

```bash
jupyter rtc-test run --scenario trouble --level crdt,notebook,wire
```

| Scenario | What happens | Yjs (`pycrdt`, `YNotebook`) | Loro (`loro`, `NotebookModel`) |
|---|---|---|---|
| `trouble-concurrent-move` | Two clients move the same cell at the same time. | The cell is there twice. | The cell is there once. |
| `trouble-offline-move` | A client moves cells while offline; another types in those cells. | What was typed in the moved cells is lost. | Nothing is lost. |
| `trouble-reseed` | The server rebuilds the room from the file; clients reconnect with the replica they had. | Every cell is there twice. | `crdt` level: every cell is there twice. `notebook` and `wire` levels: the notebook is the file's, once. |
| `trouble-set-source` | Two clients set the same source of a cell at the same time. | The text is there twice. | The text is there twice. |
| `concurrent-cells` | Clients insert, delete and move cells at random. | Duplicated cells whenever two clients move the same cell in one round. | No duplicate. |

`jupyter_rtc_test/tests/harness/test_scenarios.py` asserts this table: when a library or a model changes one of these verdicts, that test fails. Update the test and this page together.

## Why

**Yjs has no move.** `YNotebook` and JupyterLab move a cell by deleting it and inserting a copy. Two clients doing so leave two copies. And the copy is made from what the mover has: what another client typed in the original, which the mover had not received yet, goes away with the original. `jupyter_ydoc` hides part of it when it saves: `YNotebook.get()` drops a cell that is an exact duplicate and gives a new id to one that is not. The shared document, which is what the other clients see, still holds both. Loro has a movable list and a tree whose nodes move: the cell stays the same object.

**Two documents built from the same file are two histories.** When a server drops its room and builds a new one from the file (the file changed out of band, the room was cleaned up, the server restarted without its store) and a client comes back with the replica it had, merging the two gives the content twice. `jupyter-collaboration` avoids the merge with a session id: a client from another session is told to reload. A Loro list of cells behaves the same as Yjs. The Loro notebook is a tree with one root and its model reads the first root, so the notebook stays the file's; the second root stays in the document, unseen. That is weight, and a reason to keep refusing such a client rather than merging it.

**The same text set twice is inserted twice.** Replacing a whole source is a deletion and an insertion; two clients doing it concurrently both insert, and neither library can know the two insertions are meant to be the same. Both models offer a call that writes only what differs, which makes it rarer, not impossible: tools that rewrite a source (formatters, restores, agents) should apply a diff, and one writer should do it.

## Found by the stress suite

The stress scenarios that aim the clients at the same cells ([scenarios](./scenarios.md)) check every run against what the operations define. Two things came out of them.

**On Yjs, the missing move again.** `move-conflict` ends on another notebook from 2 clients on: cells there twice, the characters typed and the output streamed into a cell while it was moved lost, and a cell deleted after two moves had doubled it still there once. `cell-move`, where every client only moves cells, ends with cells there twice from 10 clients on. The same mechanism as the two move trouble spots above.

**On Loro, a deleted cell came back; nbmodel now keeps it deleted.** `structure-conflict` ended, with 100 clients (and with 50 on some runs), with a few deleted cells still in the notebook, on every replica alike. Two clients insert a cell at the same place at the same time: the notebook is a Loro tree whose nodes are ordered by fractional indexes, and the two cells hold the same index. Later one client deletes the second of the two while another inserts a cell between them. Nothing fits between two equal indexes, so Loro gives the second cell a new one, which is a move of that cell, and the move wins over the concurrent deletion. A plain `LoroTree` does the same without any notebook model, in Python and in JavaScript; Loro describes this re-indexing as "extra move operations" in its post on the movable tree.

nbmodel no longer asks Loro for it. A cell aimed between cells of one index is put beside them (an insert at the nearer end, a move past them in its direction), so an insert or a move writes the place of one cell and of no other, and nothing brings a deleted cell back. `structure-conflict` is correct with 100 clients. `test_deleting_a_cell_while_another_client_inserts_next_to_it` in `jupyter_rtc_test/tests/notebook/test_notebook.py` plays it with two replicas and four edits and asserts the same end on Yjs and on Loro. What stays is Loro's rule for one and the same cell: when one client moves a cell while another deletes it, the later of the two operations decides.

## Reported against the Yjs stack

The trouble spots reproduce what users of `jupyter-collaboration` reported:

- Damaged notebook (duplicate cells) in RTC-active hosted hub https://github.com/jupyterlab/jupyterlab/issues/14031
- CRITICAL - data loss and notebook corruption on a hosted Lab instance https://github.com/jupyterlab/jupyterlab/issues/12154
- Collaboration mode rolls back progress https://github.com/jupyterlab/jupyterlab/issues/14224
- Collaboration rolls back progress https://github.com/jupyterlab/jupyterlab/issues/14278
- Collaboration breaks notebooks https://github.com/jupyterlab/jupyterlab/issues/14343
- Non-empty notebooks appear as blank https://github.com/jupyterlab/jupyterlab/issues/13930
- Lab 4 editor corrupting simple CSV files when collaborative mode is on https://github.com/jupyterlab/jupyterlab/issues/14715

The scenarios do not claim to be the cause of each report: they are the mechanisms that can be reproduced deterministically below the browser.
