# Umbrella — Data, Identity, and Durable History

**Updated:** 2026-11-14

## 1. Identity and provenance

**Accepted intent:** Every shareable record can have a stable `umbrellaID` that remains meaningful even if its filename, location, label, or owning app-specific ID changes. Identity is cross-domain; detailed domain schemas remain independent.

Separate at least conceptually:

- Stable Umbrella identity.
- Native source/app identifier(s).
- Filesystem path(s), which may change.
- File content hashes, which identify content but are not necessarily the same thing as conceptual object identity.
- Provenance: source, ingest method, observations, edits and the version of tools/models that produced *derived* information when applicable.

Local paths, network paths, and remote-service locators belong to a source mapping; they are not the durable identity itself. See [files stay where they belong](ARCHITECTURE.md#files-stay-where-they-belong) for centralized metadata, network availability, and search-coverage requirements.

See the [identity specification](docs/specifications/identity.md) for unresolved identity protocol questions; relationship and exposure contracts remain in the [module specification](docs/specifications/modules.md#open-decisions).

## 2. PostgreSQL and current tools

**Accepted Umbrella target direction:** PostgreSQL 16 holds new structured transactional state and catalog revisions. Roundtrip exercises this in an opt-in database. Ordinary file content remains on the filesystem. The directory browser works independently, and existing applications can retain their own storage.

Existing media/audio analysis work was described as using SQLite; that is a current implementation fact of a separate tool, not a contradiction of Umbrella's later PostgreSQL architecture decision. Database boundaries, schemas, migrations, and multi-app ownership remain open.

Do **not** expose PostgreSQL directly to browser clients. Umbrella/backend services mediate access.

## 3. Git and the saved-action journal

**File-history direction:** one meaningful covered file action corresponds to one logical Git commit, subject to the journal protocol review. Catalog corrections and reversions use attributable PostgreSQL revisions. See the December 10 decision in the [decision register](DECISIONS.md).

Git is the underlying local version-control engine. GitHub is not required, and commits are not automatically published anywhere. Users should see Save, History, Compare, and Restore; Umbrella can call ordinary Git without forking it merely to change the interface vocabulary. Repository layout and local versus remote storage remain design choices.

Use Git selectively for suitable files and logical record representations. Keep live media in ordinary storage, preserve binary revisions through Borg, and reference those revisions from Git; do not assume all fifteen years of content belongs in a single Git repository. The interaction between file writes, commits, retries, restoration, permissions, and changes outside Umbrella needs design before implementation.

PostgreSQL and Git do different jobs:

| Component | Intended responsibility |
| --- | --- |
| PostgreSQL | Live, transactional/queryable state |
| Durable journal/outbox | Safely coordinate saved actions and the production of corresponding history entries |
| Git | Human-inspectable logical history, suitable text, and references to binary revisions |
| Borg | Recoverable binary revisions with chunk deduplication; storage savings depend on actual content |
| ZFS | Filesystem-level snapshots and recovery |

**Important:** A database transaction and a Git commit are not naturally one atomic operation. A durable handoff/journal (or outbox) is the chosen *architectural intention*, not an implemented protocol. It must tolerate interruption, retry, duplication, and repair without silently losing actions.

The [journal specification](docs/specifications/journal.md) owns the protocol questions and required review before implementation. No tested synchronization implementation exists yet.

### Automatic capture across applications

**Accepted direction — 2026-11-14; not implemented:** history should accumulate automatically for covered sources, including edits made outside Umbrella. A shared change-detection and capture capability serves configuration files, documents, and photos; basic history must not require a participating editor or an explicit Umbrella Save. Coverage and exclusions remain unresolved, rather than implying that every accessible file is already included.

Preserve an initial baseline before claiming earlier contents can be restored. Filesystem events indicate changes, not necessarily completed user actions or their authors. Grouping multiple writes or replacement saves into stable revisions, reconciling missed events, and capturing intermediate versions require design. Participating applications can provide richer operation descriptions; without that evidence, record an observed file change rather than inventing an edit recipe or attribution.

Use Git for suitable text and logical revision records, and Borg for binary revision contents such as PNGs. Git records must identify the exact recoverable Borg archive/path and content hash using a reference format still to be specified. Borg deduplication does not guarantee small storage costs for visually small changes to compressed images. Restore a preserved version as a new action. Retention must preserve every Borg revision required by retained history; deduplication is not itself a retention policy.

A revision is complete only when its required contents and history are durably recorded. The conceptual direction is pending journal entry → successful content capture → corresponding Git history → completed journal entry. This is a design outline, not a reviewed crash-recovery or PostgreSQL transaction protocol. See [the decision record](docs/decisions/0002-automatic-history-and-checkpoints.md).

## 4. Edits and deletion

**Accepted:** corrections and deletion should leave an auditable lifecycle instead of making inconvenient history vanish. Tombstones are the intended mechanism for representing deletion while retaining the fact it happened.

**Open:** privacy-sensitive permanent erasure, cascading effects, restoration/reversal, tombstone payload, retention, and legal/privacy exceptions.

## 5. ZFS and backup

ZFS snapshots provide a recovery layer for filesystems/datasets, including relevant datasets for the database and projects. They are complementary to Git, Borg, and PostgreSQL, not substitutes for a planned backup and restore procedure.

**Accepted checkpoint direction — 2026-11-14; not implemented:** capture revisions continuously and periodically checkpoint the completed history system. Briefly gate new history writes, finish in-flight captures, and snapshot the coordinated datasets before resuming queued work. Borg maintenance/pruning and Git writers must participate in that coordination; simply invoking a snapshot after one command finishes leaves a race with the next writer. Snapshot cadence need not match individual revisions.

A journal makes interrupted work recoverable; a coordinated snapshot preserves a recovery point. Neither replaces the other. Place related storage in a topology that supports a consistent snapshot scope where practical. ZFS recursive snapshots are simultaneous across descendants, but filesystem consistency alone does not establish application-level completion. PostgreSQL data and required recovery files need an explicit coordinated recovery plan; cross-pool and remote stores cannot be assumed to share one atomic ZFS snapshot.

Separately, an optional source snapshot can give Borg stable input when the source resides on ZFS. That source snapshot and the later history checkpoint serve different purposes. Coverage must also support sources without ZFS; source snapshots do not establish that every application save has been captured.

References: [OpenZFS snapshots](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Datasets/Snapshots%20and%20Clones.html), [Borg repository locking](https://borgbackup.readthedocs.io/en/stable/usage/lock.html), and [Borg storage structures](https://borgbackup.readthedocs.io/en/stable/internals/data-structures.html).

**Do not assume** a raw filesystem snapshot of a live database is by itself a complete, tested disaster-recovery plan. Backup consistency, replication/off-machine backups, recovery point expectations, and restore tests are open.

Working repositories, historical archives, and off-site backups have different jobs. Git bundles and storage through Nextcloud were earlier possibilities. **Accepted direction — 2026-11-04:** use ZFS send streams and rclone with the owner's existing Backblaze B2 storage, encrypted before upload. See the [implementation roadmap](ROADMAP.md#planned-encrypted-zfs-backups-to-backblaze-b2).

### Planned backup flow

ZFS snapshot → completed local send-stream file → encryption → rclone upload → B2.

[ZFS send](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-send.8.html) already produces a full or incremental dataset stream; no tar wrapper is needed. A filename ending in .tar.gz does not convert the format. Preserve on-disk compression with compressed sends where compatible; additional compression can be evaluated if useful.

Stage completed streams locally before uploading, allowing the input to be reread after failure. Define staging-space limits. Direct streaming through [rclone rcat](https://rclone.org/commands/rclone_rcat/) remains an alternative if space requires it, but whole-stream retries may require regenerating the stream.

Use [rclone crypt](https://rclone.org/crypt/) for client-side encryption, or evaluate raw sends from already-encrypted ZFS datasets. A raw send does not encrypt an unencrypted dataset. Select and document the mode and keep recovery keys separately accessible; transport encryption alone is insufficient.

Retain a full stream and every incremental dependency needed for each retained recovery point. Record dataset/snapshot identities, stream order and prerequisites, send options, integrity checks, and key references without embedding secrets. Source snapshot/bookmark retention must support future incremental sends. Verify uploads before deleting local staged files. B2 lifecycle rules and backup retention must preserve required restore chains.

Recover by downloading/decrypting the required streams and applying the full stream and dependent incrementals with zfs receive on a compatible ZFS system. Test this in an isolated dataset before relying on the backup; individual-file recovery generally requires receiving the dataset first. The recovery scope must cover files, databases, configuration, Git history, and encryption keys. Database-consistent recovery still needs a coordinated plan. Automated synchronization alone is not a retention policy or a tested backup.

## 6. Source observations vs. interpretation

Keep human observations, imported facts, and AI/algorithm-derived suggestions distinguishable. Preserve provenance and algorithm/model version where feasible; the user remains the authority on personal interpretations. This is especially important for SlutOS analysis and future suggestions.

## 7. Understanding accumulated files and configurations

A concrete use case is bringing together fifteen years of material from three places and asking what it is. Preserve originals and source locations while deriving hashes, extracted text, classifications, and suggested relationships. Duplicate detection and AI labels are reviewable findings, not automatic permission to delete, relocate, or redefine records.

### Scan identification workflow

**Accepted direction — 2026-11-04; not implemented.** Start with an on-demand command operating on a selected folder, saving results for Umbrella's search. No continuously running AI service is required.

1. **Inspect:** record format, dimensions/page information, existing metadata, source location, and content hash.
2. **Read text:** evaluate [Tesseract](https://tesseract-ocr.github.io/tessdoc/) for printed text in images. For scanned PDFs, [OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) can create a searchable derivative; reuse existing text where suitable. Test orientation, language, layout, and image quality on representative files.
3. **Suggest an identity:** use extracted text and optional image analysis to propose a document type, description, names, or dates. OCR alone does not establish what an image depicts. Keep uncertain fields unknown rather than inventing details.
4. **Suggest connections:** compare with known files and records for related items, purchases, dates, or inventory references. Treat proposed matches and duplicates as findings for review.
5. **Review and search:** expose evidence and suggestions through Umbrella, allow corrections, and make accepted information and extracted text searchable. Keep recognized text, model suggestions, and user-confirmed information distinguishable.

For example, scan0042.tif might be suggested as a Chevrolet magazine advertisement based on recognized words, with publication and date left unknown. This is an illustrative suggestion, not a reliable identification from the filename.

Keep original bytes intact. Store OCR text, any searchable PDF, and analysis outputs in Umbrella's own configured storage, linked to the source file/hash; do not place automatic sidecars or hidden directories beside indexed files. Record the tool/model version, processing time, and available evidence so results can be understood or regenerated. Reprocessing must preserve user corrections and durable relationships. Decide output formats, storage, search integration, model choice, and change/history rules before implementation.

Configuration files and dotfiles are another possible capability. An inventory can discover candidates; tracking scope, secret handling, attribution of external changes, and reconstructing a working environment remain open. Some settings live outside plain files, so a dotfile repository alone is not a complete machine backup.

## 8. Sources, representations, and presentation

**Accepted methodology — 2026-11-04; not implemented:** keep original/source information, derive consistent machine-readable representations, and present the parts useful to the person. The representation primarily supports Umbrella, AI, search, relationships, and change analysis. Users keep suitable familiar editing interfaces; they do not need to read or edit raw representations.

For example, preserve a workbook snapshot for reopening/restoration and extract sheet/cell identities, values, and formulas into stable structured text for comparison. Link the extraction to the exact source snapshot/version and extraction tool/version. Distinguish changed formulas from changed calculated results where the source supports that distinction. An extraction need not reconstruct the full workbook, so retain the workbook itself. The office-file format and editor remain separate choices.

Apply the same method to supported documents, scans, media analysis, external-service observations, and configurations. Choose Markdown where it preserves prose well and structured text such as JSON where explicit fields are useful. Prefer consistent ordering and stable identifiers so incidental serialization differences do not dominate history. No universal payload schema or representation format is selected.

Preserve source identity/location, captured version and time, units/types where relevant, extraction method, evidence, and uncertainty. Mark information the extractor omits or cannot interpret. An AI interpretation remains distinct from extracted data and user-confirmed information. Deterministic derived outputs can be regenerated; user corrections, durable relationships, original snapshots, and meaningful history need preservation.

Keep these representations in Umbrella-owned storage rather than placing automatic sidecars in source directories. Search/index permissions and access changes still apply. Extraction/reconciliation protocols, field schemas, and change boundaries remain to be designed and tested.
