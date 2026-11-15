# Umbrella — Open Questions (Not Decisions)

**Updated:** 2026-11-14

These are placeholders for decisions as the implementation gets real. They are intentionally **not** an instruction to design everything now.

## First: enough to make the initial apps work

1. **Identity:** resolve the [identity protocol questions](docs/specifications/identity.md).
2. **Integration boundary:** define the [module contract](docs/specifications/modules.md#open-decisions), including relationships, access, and standalone/offline reconciliation.
3. **Application ownership:** the detailed boundary between SlutTV browsing/catalog work, SlutOS data collection and analysis, and other applications.
4. **Persistence topology:** which databases/schemas/processes belong to Umbrella vs. individual apps; migration strategy for existing SQLite-based analyzer data.
5. **Journal/Git implementation:** specify and review the [journal protocol](docs/specifications/journal.md#required-review-before-implementation) before implementation.
6. **Private hosting:** check endpoint reachability/CGNAT and choose the host, domain, DNS provider, application authentication, and firewall configuration. [WireGuard + nginx + DNS-01 HTTPS is the current recommendation](UI-AND-DEPLOYMENT.md#5-recommended-vpn-wireguard), not an implemented or finally approved deployment.
7. **First UI slice:** choose exposed roots and implement the agreed plain HTML directory browser with JetBrains Mono; test iPhone, Near/Touch/Couch modes, and per-device settings. Decide the next useful write/history operation after browsing works.

## Later, when there is a concrete reason

- Tombstone policy vs. privacy-preserving permanent deletion; restore behavior.
- [ZFS-to-B2 backup implementation](ROADMAP.md#planned-encrypted-zfs-backups-to-backblaze-b2): datasets, schedule, staging space, compression/encryption mode, keys, retention, and restore testing. PostgreSQL-consistent recovery still needs design.
- Local playback interface: browser-native playback vs. mpv and companion process.
- Video similarity/perceptual hashes and where computation runs.
- Whisparr connector versus fork (or no dependency).
- PWA installation/offline behavior.
- AI relationship-finding and practical help: models, data/consent boundaries, explainability, and implementation order. The goal is established in the [vision](VISION.md); the design remains open.
- Interactive AI workbench (last-stage optional idea).

## Documentation process

When a discussion changes the architecture:

1. Add or change an entry in `DECISIONS.md` with a date and status.
2. Update the appropriate subject document rather than growing one giant notes file.
3. Keep discarded ideas or reversals visible as history instead of silently rewriting the past.
4. Commit documentation changes to this repository when ready for review.

The original conversation-source inventory was incomplete; see [documentation sources](DECISIONS.md#documentation-sources-and-status-labels).

## Questions raised by the filesystem-first direction

- Coverage and exclusions for automatic history: which sources/files qualify, initial baselines, unavailable or inaccessible sources, and how coverage is explained. **Discussion question — 2026-11-14:** can accumulated discovery records inform inclusion over time? No automatic inclusion policy or learning mechanism has been selected.
- Repository partitioning and exact Git–Borg references; retention that preserves referenced contents.
- How filesystem events become stable revisions, how missed changes are reconciled, and what attribution is supported by evidence. Automatic capture outside Umbrella is now an agreed direction, not an open yes/no choice.
- File-action durability, ordering, retries, recovery, and restore behavior before adding write/history operations. The [Git/Borg capture and periodic ZFS checkpoint direction](docs/decisions/0002-automatic-history-and-checkpoints.md) is agreed; the detailed journal protocol and checkpoint coordination still require specification and review.
- Selected configuration/dotfile inventory, secret handling, and rebuilding settings that are not ordinary files.
- Which cloud sources to import or synchronize, and how originals, provenance, duplicates, metadata, and deletion are handled.
- How ownership and records survive application replacement; universal interchange and semantic mapping remain design work.

## Etsy history implementation

The [two directions of Etsy history](APPLICATIONS.md#etsy-listing-changes--local-and-remote-history) are accepted goals. Define refresh/event support and frequency, fields and variation identities, meaningful-difference normalization, durable action states, conflict detection, read-back/reconciliation, retry behavior, and correlation of outgoing actions with later observations. Do not infer a complete remote event history from snapshots or automatically push changes just because a refresh found a difference.

## Scan identification implementation

For the [planned scan-analysis capability](ROADMAP.md#planned-identify-old-scans), choose sample files and languages, evaluate OCR quality and mixed image/text layouts, define output/provenance storage and search integration, and decide if image analysis adds useful identification. Tool packaging, optional model selection, correction preservation, and analysis-history behavior remain open.

## Storage adapter implementation

Define the [adapter interface](docs/specifications/modules.md#storage-access-adapters), source configuration, capability reporting, content streaming/source-link behavior, credentials and permission checks, error/reconnect mapping, and consistency/version handling. Reuse OS mounts first. Native protocol stacks and a universal filesystem are not prerequisites.
