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

**Not yet done:** these files have not been added or committed to any existing GitHub/local repository. The Project source inventory available during this pass included three `Responsive view modes.txt` files, not a complete archive of all earlier materials.
