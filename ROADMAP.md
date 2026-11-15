# Umbrella Roadmap

**Updated:** 2026-11-14. Planned capabilities, not deployed software.

## Starting point

Build the agreed plain HTML directory browser with JetBrains Mono, close to the filesystem. Add useful write/history actions in small steps. See [interface and private hosting](UI-AND-DEPLOYMENT.md).

## Private Git history

Keep repositories on the owner's server, with cgit providing the simple browser view behind the VPN and HTTPS. Applications such as the Etsy helper contribute meaningful local history while remaining independently useful. See [data and history](DATA-AND-HISTORY.md) and [Etsy history](APPLICATIONS.md#etsy-listing-changes--local-and-remote-history).

## Planned: automatic history and coordinated checkpoints

**Accepted direction — 2026-11-14; not implemented.** See [automatic capture](DATA-AND-HISTORY.md#automatic-capture-across-applications) and the [journal review requirements](docs/specifications/journal.md).

- [ ] Define coverage/exclusions and initial baseline capture; evaluate discovery records as policy input.
- [ ] Specify stable revision boundaries, missed-change reconciliation, and capture from external editors.
- [ ] Define Git logical records and Borg binary references, retention dependencies, and restoration.
- [ ] Specify and review journal invariants, durability, retry/reconciliation, and failure scenarios before implementation.
- [ ] Define coordinated checkpoint gates, repository maintenance locking, dataset topology, and database recovery requirements.
- [ ] Evaluate optional source snapshots for stable input and test recovery from interrupted captures and completed checkpoints.

## Planned: encrypted ZFS backups to Backblaze B2

**Accepted direction — 2026-11-04.** Use ZFS send streams and rclone with the owner's existing B2 storage.

- [ ] Select datasets and recovery scope: Git repositories, configuration, files, and database recovery requirements.
- [ ] Produce a full snapshot stream, then incremental streams; stage completed streams locally before upload.
- [ ] Encrypt before upload and keep recovery keys separately accessible.
- [ ] Upload with rclone, verify the stored backup, and record stream dependencies and recovery requirements.
- [ ] Define schedule, staging-space limits, and retention that preserves complete restore chains.
- [ ] Restore the full stream and incrementals into an isolated test dataset, inspect recovered files/repositories, and document recovery.

ZFS send produces the backup stream itself; no tar wrapper is required. [Backup design notes](DATA-AND-HISTORY.md#5-zfs-and-backup) own compression, encryption, retention, verification, and recovery details. Implementation and scheduling are still pending.

## Planned: identify old scans

**Accepted direction — 2026-11-04.** A small analysis tool does the work; Umbrella makes the results findable and connected.

- [ ] Inventory a selected folder while preserving original files.
- [ ] Evaluate Tesseract on representative scans, with OCRmyPDF for searchable PDF derivatives where useful.
- [ ] Save extracted text, suggested descriptions/categories, evidence, and processing provenance.
- [ ] Allow unknown results and user corrections; preserve corrections when analysis is rerun.
- [ ] Expose the results through Umbrella search and suggest relationships to existing records.

Start with on-demand processing. Image analysis and model selection remain open. See the [scan-identification workflow](DATA-AND-HISTORY.md#scan-identification-workflow) for the intended behavior.

## Planned: search across storage locations

**Accepted requirements — 2026-11-04.** Files can stay on local storage, NFS/SMB shares, and supported connected services. Keep Umbrella's metadata in its own storage.

- [ ] Define source registration and separate durable identity from current location.
- [ ] Define the [storage adapter boundary](docs/specifications/modules.md#storage-access-adapters); first reuse OS mounts for local/NFS/SMB access, then add API sources as useful.
- [ ] Advertise source capabilities and normalize access/errors without assuming every source offers local filesystem semantics.
- [ ] Index selected read-only local and mounted network roots without writing .Umbrella directories, sidecars, or Git repositories into those roots.
- [ ] Test remote changes, outages, remounts, reconnects, and permission changes; distinguish unavailable sources from deleted content.
- [ ] Show source coverage, last successful refresh, and availability in search results.

See [storage-location requirements](ARCHITECTURE.md#files-stay-where-they-belong). Specific connectors and reliable reconciliation are still to be implemented.

## Planned: local office files and occasional Google publishing

Follow the [local-file workflow](APPLICATIONS.md#google-workspace-local-files-first), keeping ordinary work independent of a permanent Google integration.

- [ ] Try manual Markdown/document and XLSX workbook exports on representative files; preserve source mapping and an imported baseline centrally.
- [ ] Choose editing tools based on the actual work, including couch/iPhone use; do not require a new office suite.
- [ ] Keep local versions with Git and evaluate readable spreadsheet extracts for search/comparison.
- [ ] Test reviewed reupload, remote-change conflicts, and format fidelity before automating the exchange.

Apply the simplicity test to each addition: reuse an existing file operation, command, or format when it completes the job with less ongoing maintenance.

## Planned: consistent representations for analysis

Apply the [source/representation methodology](DATA-AND-HISTORY.md#8-sources-representations-and-presentation) while keeping familiar user-facing editors.

- [ ] Prove the method on workbook snapshots and another useful source, such as scan extraction or Etsy observations.
- [ ] Preserve exact source/version linkage, stable structured output, tool provenance, and unknown/omitted fields.
- [ ] Compare meaningful data changes and show understandable summaries with supporting evidence.
- [ ] Keep source snapshots and user corrections independently of rebuildable indexes.

**Longer-term goal:** let AI help draft and validate small modules for unsupported sources using documented contracts, samples, and existing tools. See [AI-assisted module creation](docs/specifications/modules.md#longer-term-ai-assisted-module-creation). No automatic module builder is implemented.
