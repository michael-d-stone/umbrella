# Umbrella Roadmap

**Updated:** 2026-12-10. Milestones advance when their acceptance checks pass.

## Where things stand

This repository contains design documents, a read-only browser preview, and a small application-discovery experiment. Roundtrip is the first evidence pilot. The operations checkpoint takes priority before substantial new functionality.

## Operations and documentation checkpoint

Six of eight audit items recorded. Application verification and backup and recovery still require sign-off.

| # | Item | Status | Evidence or remaining check |
|---|---|---|---|
| 1 | Inventory existing Umbrella repositories | Recorded | Known repositories, prototypes, and unresolved source locations are in the local audit. |
| 2 | Determine what has been implemented | Recorded | The inventory records source, fixture, and deployment evidence. |
| 3 | Identify missing operational documentation | Recorded | Documentation gaps have an app owner and a next check. |
| 4 | Document and verify existing applications | Open | App runbooks and fixture results are available. Owner walkthroughs and device checks remain open. |
| 5 | Inventory shared infrastructure | Recorded | The local audit records services, networking, storage, and databases. |
| 6 | Identify undocumented dependencies | Recorded | The local audit records discovered dependencies and outstanding checks. |
| 7 | Establish backup and recovery procedures | Open | Isolated restore exercises passed. Active-system recovery acceptance remains open. |
| 8 | Prepare for PostgreSQL consolidation | Recorded | The baseline and isolated second-domain trial criteria are documented. |

Close the checkpoint after the owner can use the manuals independently and active-system recovery checks pass. Record next checks for prototypes and inactive projects. Resume substantial feature work after the checkpoint closes. See the [operations summary](OPERATIONS.md).

## Roundtrip and shared evidence milestones

1. **Explain a title from the terminal.** The opt-in PostgreSQL 16 pilot imports a reviewed saved page, preserves eligible evidence bytes, and exposes citations, conflicting claims, and reversible title revisions. The PostgreSQL suite and an isolated backup-and-restore drill passed against generated data. Acceptance with a reviewed saved publisher page is pending. See the Roundtrip checkout's `PILOT.md` for setup and recovery.
2. **Connect one reviewed Roundtrip record to SlutTV.** A versioned read-only SQL view exposes the app identifiers and the citation behind each reviewed link. A link from SlutTV's CLI against its synthetic catalog and the analytics role both passed validation. A reviewed link from the owner's catalog is pending.
3. **Try the standalone workflow interactively.** The pilot includes Textual and a responsive web interface for finding scenes, tracking intent and possession, and reading evidence. Both use the CLI's validated operations. The Textual workflow and Chromium at desktop and phone sizes passed fixture tests on December 10. A physical iPhone check remains a release gate.
4. **Delegate one permitted download to Spool.** Start when Spool's content-download service can accept a durable submission and return a verified output manifest. Require restart recovery and explicit import acknowledgement. Manual acquisition continues through Roundtrip.

Use Library's ebook collection as the next domain test for shared evidence. Revisit production database topology after a second app and a restore drill. Each existing app gets a trial import and tested rollback before its separately authorized cutover.

## File, discovery, and whole-life milestones

### 1. A private place to browse files

**Outcome:** Open one private address and browse and download selected ordinary files from a phone, desk, or couch.

**Current status:** The loopback preview passed fixture tests for named roots, downloads, and persistent view modes at desktop and phone widths. Private HTTPS and physical-device verification remain deployment steps. See the [preview instructions](poc/README.md#read-only-file-browser).

**Complete when:**

- Selected roots can be browsed through a simple HTML directory listing with locally served JetBrains Mono and a fallback, without requiring JavaScript or AI. Sensitive directories and credentials are not exposed.
- Private HTTPS access works from the intended devices over a VPN, with backend access restricted and a documented, repeatable setup. The host, network reachability, domain, authentication, and firewall choices are resolved for that installation.
- iPhone access and Near, Touch, and Couch modes are tested; the selected mode can be overridden and remembered per device.

See [interface and private hosting](UI-AND-DEPLOYMENT.md). This slice does not require PostgreSQL. The next useful write operation remains a decision to make after browsing works.

**Steps toward the outcome:**

1. **Browsing experience agreed.** Use a names-only directory listing with parent navigation, file access, and the same simple layout across Near, Touch, and Couch modes. See [the interface direction](UI-AND-DEPLOYMENT.md#1-start-with-files-and-html); review it with representative sample folders during development.
2. **Browse configured roots locally.** Browse and download files from selected sample roots through a read-only, plain HTML interface with JetBrains Mono and a fallback. Show inaccessible folders clearly, without requiring a JavaScript framework or AI service.
3. **Verify everyday use.** Test navigation and downloads on desktop and iPhone, including manually selectable modes remembered per device. Verify that access stays within configured roots and does not expose sensitive directories or credentials.
4. **Prepare private hosting.** Select the host and actual roots; check network reachability and decide the VPN, HTTPS, authentication, and firewall setup for the installation. The options in the interface and hosting document remain recommendations until chosen.
5. **Launch and maintain.** Verify private-address access from intended devices and confirm exposure boundaries. Document reproducible setup, upgrades, and rollback; use experience with the browser to choose the next useful file operation.

Uploads, editing, history, and search are later work. The first steps use sample folders; selecting real roots is part of deployment.

### 2. Useful file actions and recovery

**Outcome:** Perform a chosen everyday file operation through Umbrella and recover from mistakes with a clear account of what can be restored.

**Complete when:**

- The next operation is selected from actual use, implemented with explicit permissions, and tested for expected failures; its scope and recovery limits are visible to the user.
- A baseline and tested restoration exist for the content claimed to have history. The history design distinguishes known actions from observed external changes and does not promise revisions outside its coverage.
- Before PostgreSQL–Git synchronization is implemented, the [journal protocol](docs/specifications/journal.md#required-review-before-implementation) is specified and reviewed, including durability, retries, reconciliation, and recovery. The automatic-history track supplies coordinated history and checkpoints as that capability is introduced.
- A tested backup and recovery procedure covers the data this milestone asks the owner to rely on; a local history checkpoint alone is not an off-site backup. The backup track supplies the planned off-site recovery path.

### 3. Find things across selected storage

**Outcome:** Search selected local and mounted sources without moving the files or scattering Umbrella metadata through them.

**Complete when:**

- Selected read-only roots can be registered and searched, with source identity separate from location and Umbrella metadata stored centrally.
- Results show source coverage, freshness, and availability. A disconnected source is not treated as deleted, and access permissions are checked when content is served.
- Reconciliation and recovery from changes, outages, remounts, and permission changes are tested; derived indexes can be rebuilt without losing durable corrections or relationships.

The [storage-location track](#planned-search-across-storage-locations) defines the adapter work. Start with operating-system mounts; API connectors are added when useful.

### 4. Connect applications and contexts

**Outcome:** Use information from independent applications and files together, so one thing can be useful in more than one part of life without repeated entry.

**Complete when:**

- A useful workflow connects SlutTV and SlutOS through a shared referent, while each remains independently useful and retains ownership of its own data.
- Identity, relationships, provenance, and access are defined for the participating sources, including how connections survive changes in source location or application. Resolve the necessary [identity](docs/specifications/identity.md) and [module](docs/specifications/modules.md) questions for this workflow.
- A person can find a connected item and understand the source and evidence for its relationships; durable corrections and relationships survive rebuilding derived indexes.

The exact application boundaries and integration mechanisms remain open. The [representation track](#planned-consistent-representations-for-analysis) can supply reusable reading and comparison work as sources need it.

### 5. Offer useful, evidence-backed help

**Outcome:** Umbrella helps notice a connection or suggests a practical improvement relevant to the owner's life, with enough context to judge it.

**Complete when:**

- At least one useful suggestion is grounded in connected source information and presents supporting evidence and uncertainty. Observations, generated suggestions, and user-confirmed information remain distinguishable.
- The user can review and correct the result, and corrections persist across reanalysis. The sources, consent and access boundaries, and chosen analysis tools are explicit for the workflow.
- Basic access and control remain usable without AI. Model choice and the division of analysis work among applications are decided for the chosen use case rather than assumed in advance.

## Parallel tracks

These tracks retain the accepted directions and outstanding work behind the milestones. Backup and recovery can start immediately; scans, office files, and representations can provide useful results as the necessary source access and search capabilities become available.

### Visible demonstrations of shared learning

These are intended outcomes, not implemented capabilities. Each should produce something the owner can inspect and use while advancing the milestones above.

- **Own a spreadsheet:** edit a Git-readable representation, inspect a meaningful change, and open the rebuilt workbook. Compare formulas, links, formatting, and other features; solve round-trip gaps against real examples.
- **Connect related media:** show related files with the evidence for their connection and a way to confirm or correct it. Distinguish a similarity suggestion from known edit history.
- **Share a discovery:** show an observation from one independent tool becoming useful in another context, with its source and any owner correction visible.
- **Keep control:** demonstrate exporting or using originals and learned information independently of a particular application or cloud service. Google and other services can hold copies or support reviewed exchange.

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
