# Umbrella Roadmap

**Updated:** 2026-11-14. Planned capabilities, not deployed software.

## Starting point

Build the agreed plain HTML directory browser with JetBrains Mono, close to the filesystem. Add useful write/history actions in small steps. See [interface and private hosting](UI-AND-DEPLOYMENT.md).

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
