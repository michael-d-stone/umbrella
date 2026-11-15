# 0002 — Automatic history, Git/Borg storage, and ZFS checkpoints

Date: 2026-11-14

Status: Accepted architectural direction; detailed protocol unresolved, review and implementation pending.

## Context

History should work when the owner edits a configuration file in an ordinary editor or changes a photo, without requiring an Umbrella Save or an application rewrite. Git alone does not give binary images meaningful text diffs. Filesystem snapshots and the durable journal serve complementary recovery purposes.

## Decision

Provide shared automatic change detection and capture for covered sources. Preserve a baseline and distinguish observed file changes from actions whose meaning and author are known. Coverage and exclusions are not settled.

Use Git for suitable text and logical revision records; preserve binary revisions through Borg and link exact captured contents from history. A revision becomes complete only after its required contents and history are durably recorded. The conceptual ordering is pending journal record, successful content capture, Git history, and journal completion; this is not yet a reviewed persistence protocol.

Capture revisions continuously and periodically checkpoint completed history with ZFS. Gate new history writes, finish in-flight work, coordinate maintenance, snapshot the relevant datasets, and resume processing. Optional source snapshots can stabilize input independently of the later checkpoint. Retain the journal for recovery between checkpoints.

## Consequences and open work

Applications remain independently useful; participating editors may provide richer descriptions but are not required for basic file history. Files and managed history retain the existing source/storage separation. Borg savings must be measured on representative binary edits, and retention must preserve contents referenced by retained Git history.

Specify event grouping, baseline coverage, missed-event reconciliation, identities, exact references, repository layout, persistence acknowledgements, idempotency, failure recovery, locks, snapshot cadence, and database/cross-store recovery before implementation. A local checkpoint is not an off-site backup. This direction complements the existing ZFS-send/rclone/B2 backup plan.

The [journal specification](../specifications/journal.md) owns protocol review; [data and history](../../DATA-AND-HISTORY.md) owns the user-facing methodology. Database-informed discovery is an open discussion, not an accepted automatic inclusion policy.
