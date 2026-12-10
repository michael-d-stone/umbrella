# Durable journal

Status: Accepted for covered file actions. Protocol review and implementation are pending.

The file journal coordinates covered save operations and Git history, with one commit per meaningful covered save action. Logical history preserves revisions, tombstones, and restorations. Borg preserves binary revision contents referenced by Git. ZFS snapshots provide recovery checkpoints.

The December 10 catalog-history decision uses attributable PostgreSQL revisions for catalog actions. This journal's Git commit and review requirements apply to the covered file-history workflow. See [U-007 and U-008](../../DECISIONS.md).

## Agreed direction — 2026-11-14

Automatic capture includes changes made outside Umbrella within coverage still to be defined. Observed changes must remain distinguishable from known user actions; stable revision boundaries, baseline capture, and attribution are unresolved.

The conceptual sequence is durable pending capture → confirmed content storage (Borg where applicable) → corresponding Git commit → durable completion record. A completed revision must not reference unavailable contents. Required contents and history must be durably recorded before completion is acknowledged. The sequence does not specify database transaction placement, persistence guarantees, or retry behavior yet.

Periodically establish a checkpoint by gating new history writes, completing in-flight work, and snapshotting the coordinated datasets before releasing the gate. Coordinate repository maintenance as well as capture writers. The journal supports interruption recovery; ZFS checkpoints protect completed state. Optional source snapshots provide stable capture input and are distinct from history checkpoints. See [rationale and consequences](../decisions/0002-automatic-history-and-checkpoints.md).

## Required review before implementation

A protocol proposal must define:

- What constitutes a meaningful saved action and how it is identified across retries and applications.
- Journal durability, representation, ordering, and acknowledgement conditions.
- PostgreSQL transaction boundaries, action-envelope serialization, Git repository partitioning, and commit contents and references.
- Idempotency, concurrency, conflict handling, and prevention of duplicate action commits.
- Recovery after interruption at every persistence boundary, including disk-full and unavailable-store conditions.
- Reconciliation and detection of missing, duplicated, or divergent records and commits.
- Tombstone and restoration semantics, sensitive-data handling, and historical access controls.
- Snapshot consistency, checkpoint gates/locks, database recovery requirements, cross-pool/remote-store handling, restore coordination, and operational recovery verification.
- Borg archive/path and content-hash references, retention dependencies, and recovery if content succeeds but Git or journal completion fails.
- Automatic capture baselines, event coalescing, stable input, missed-event reconciliation, and honest coverage reporting.

These questions refine the conceptual sequence above; no detailed write protocol or distributed transaction design has been reviewed. A reviewed specification should include invariants, a failure matrix, and testable recovery scenarios.

Do not implement PostgreSQL–Git synchronization until its protocol is specified and reviewed. The current discovery experiment never opens PostgreSQL, writes a journal, creates commits, or takes snapshots.
