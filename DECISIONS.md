# Umbrella — Decision Register

**Updated:** 2026-12-10 (operational sovereignty and retrospective checkpoint recorded)

Statuses reflect accepted requirements and conversation direction, *not* implementation completion. Accepted architecture may still require a specified and reviewed protocol. The [foundational decision](docs/decisions/0001-foundational-architecture.md) records rationale and consequences; subject documents and specifications own the details.

| ID | Status | Decision / direction | Notes |
| --- | --- | --- | --- |
| U-001 | **Accepted; clarified 2026-11-01** | A small shared technical core supports the broader whole-life experience. | Connected apps keep their independence; see [vision](VISION.md). |
| U-002 | **Accepted; updated 2026-12-10** | Deliver Roundtrip evidence first and connect SlutTV next. Continue the minimal private file browser as a parallel track. | See the [roadmap](ROADMAP.md). |
| U-003 | **Accepted** | Independently developed apps can integrate without asking for core changes. | Optional standalone / siloed operation. |
| U-004 | **Accepted** | Stable `umbrellaID`s enable cross-domain references. | Not a universal domain schema; exact ID design open. |
| U-005 | **Accepted** | Relationships and provenance persist across application domains. | Edge schema / permissions open. |
| U-006 | **Accepted target; updated 2026-12-10** | Use PostgreSQL 16 for new structured state and catalog revisions. | Current databases enter the target topology through deliberate app-by-app migrations. |
| U-007 | **Superseded for catalog actions 2026-12-10** | Catalog saves create attributable PostgreSQL revisions. The earlier Git-per-action rule remains part of the file-history design where applicable. | Git retains source, documentation, and schema migrations. |
| U-008 | **Accepted for file history** | A durable journal coordinates covered file actions and Git/Borg history. | The recovery protocol remains subject to [review](docs/specifications/journal.md). |
| U-009 | **Accepted architecture** | Deletion/lifecycle history uses tombstones where appropriate. | Hard-delete/privacy rules open. |
| U-010 | **Accepted** | ZFS snapshots are a supplementary recovery layer. | Backups and tested restores still required. |
| U-011 | **Accepted** | One responsive UI covers different devices and distances. | Near / Touch / Couch modes. |
| U-012 | **Accepted** | Remember view mode separately per device; user can override. | Independent of screen dimensions. |
| U-013 | **Agreed direction** | Build the primary UI as a web app. | Local native/helper components remain possible. |
| U-014 | **Agreed direction** | One private entry point: VPN + HTTPS + nginx, with application routes where needed. | Prefer paths; app authentication and concrete network setup remain open. |
| U-015 | **Open** | Run server on existing Debian computer or Raspberry Pi 4. | No host chosen. |
| U-016 | **Proposed later** | Installable PWA/app window for app-like couch experience. | Chromium app-window pattern also available. |
| U-017 | **Agreed starting direction; clarified 2026-11-20** | Plain HTML/CSS directory browser with no required frontend framework. | Start with names only, parent navigation, and directory markers; see [interface](UI-AND-DEPLOYMENT.md#1-start-with-files-and-html). Future additions can justify themselves. |
| U-018 | **Open** | Detailed integration API, identity schema, permission design and repo layout. | Keep app independence central. |
| U-019 | **Proposed later** | All-purpose interactive AI workbench. | Separate from the intended AI relationship-finding and suggestions; implementation ordering remains open. |
| U-020 | **Accepted; clarified 2026-11-01** | Basic access and control work headlessly and without AI. | Preserves choice alongside the intended screen and AI assistance; [vision](VISION.md). |
| U-021 | **Accepted** | Prefer FOSS components, open standards, and replaceable dependencies. | License pending; see [policy](CONTRIBUTING.md#license-policy). |
| U-022 | **Accepted** | Reproducible deployments, supported/pinned versions, user-controlled upgrades. | [Hosting and maintenance](UI-AND-DEPLOYMENT.md#7-hosting-and-maintenance). |
| U-023 | **Accepted direction — 2026-11-01** | Lowest practical footprint and direct use of ordinary files. | [Filesystem-first architecture](ARCHITECTURE.md#filesystem-first-starting-point); no mandatory workspace suite. |
| U-024 | **Selected — 2026-11-01** | JetBrains Mono for the initial file-browser interface. | Serve locally; earlier typefaces remain historical exploration. |
| U-025 | **Clarified — 2026-11-01** | Git is the underlying engine; GitHub and a Git source fork are not required. | [Local history and open protocol work](DATA-AND-HISTORY.md#3-git-and-the-saved-action-journal). |
| U-026 | **Recommended — 2026-11-01** | Native WireGuard for private access; verify network reachability first. | [VPN recommendation](UI-AND-DEPLOYMENT.md#5-recommended-vpn-wireguard); not yet deployed. |
| U-027 | **Recommended — 2026-11-01** | nginx HTTPS with automated Let's Encrypt DNS-01 issuance/renewal. | [HTTPS recommendation](UI-AND-DEPLOYMENT.md#6-recommended-https-nginx-and-automated-dns-validation); domain/provider open. |
| U-028 | **Possible capability — 2026-11-01** | Discover and selectively track configurations/dotfiles. | Scope, attribution, and secret handling remain open. |
| U-029 | **Accepted direction — 2026-11-04** | Preserve local Etsy history for outgoing Umbrella actions and incoming observations of remote changes. | [Etsy history](APPLICATIONS.md#etsy-listing-changes--local-and-remote-history); distinguish observations from confirmed actions; protocol pending. |
| U-030 | **Accepted direction — 2026-11-04** | ZFS send streams, staged locally and encrypted before rclone upload to existing B2 storage. | [Roadmap](ROADMAP.md#planned-encrypted-zfs-backups-to-backblaze-b2); preserve incremental dependencies and test recovery; not implemented. |
| U-031 | **Accepted direction — 2026-11-04** | Identify old scans through a small on-demand analysis tool; Umbrella connects and searches results. | [Workflow](DATA-AND-HISTORY.md#scan-identification-workflow); Tesseract/OCRmyPDF are candidates; preserve originals, uncertainty, and corrections. |
| U-032 | **Accepted requirements — 2026-11-04** | Files can stay across supported storage locations; keep metadata in Umbrella-owned storage with no automatic per-folder .Umbrella directories or sidecars. | [Architecture](ARCHITECTURE.md#files-stay-where-they-belong); read-only indexing, explicit coverage/freshness, and outage-aware reconciliation. |
| U-033 | **Accepted direction — 2026-11-04** | Delegate filesystem/network access to existing mounts, storage software, and adapters; keep the core independent of storage protocols. | [Access boundary](ARCHITECTURE.md#delegate-storage-access); capabilities differ; interface not implemented. |
| U-034 | **Accepted principle — 2026-11-04** | Use existing software at the lowest practical level and minimize the complexity Umbrella adds. | Ordinary Linux paths, small commands, Git, portable formats, and readable interfaces; abstractions must earn their upkeep. |
| U-035 | **Accepted workflow direction — 2026-11-04** | Google office work uses local exports and Git, with occasional reviewed publishing. | [Office-file workflow](APPLICATIONS.md#google-workspace-local-files-first); spreadsheet format/editor evaluation remains open. |
| U-036 | **Accepted methodology — 2026-11-04** | Preserve sources, derive consistent representations for Umbrella/AI/history, and present useful results through familiar interfaces. | [Data methodology](DATA-AND-HISTORY.md#8-sources-representations-and-presentation); text extraction does not require text-based user editing. |
| U-037 | **Longer-term goal — 2026-11-04** | AI helps people create modules for information not yet represented. | [Module-authoring goal](docs/specifications/modules.md#longer-term-ai-assisted-module-creation); documented contracts, samples, and validation; not implemented. |
| U-038 | **Design guidance — 2026-11-04** | Keep API knowledge inside small connectors; prefer files and maintained tools, and handle interruptions predictably. | [Connector guidance](docs/specifications/modules.md#maintainable-service-connectors); resumable reads, explicit publishing, authentication, evidence, and repairable failures; implementation pending. |
| U-039 | **Accepted direction — 2026-11-14** | Capture history automatically for covered changes, including edits made outside Umbrella. | Shared detection/capture capability; coverage, exclusions, baselines, revision boundaries, and attribution remain open. |
| U-040 | **Accepted direction — 2026-11-14** | Combine Git logical/text history with Borg binary revisions. | Exact references, retention, durability, and recovery protocol pending; [decision record](docs/decisions/0002-automatic-history-and-checkpoints.md). |
| U-041 | **Accepted direction — 2026-11-14** | Periodically checkpoint completed history with coordinated ZFS snapshots; retain journal recovery between checkpoints. | Gate writers and maintenance; optional source snapshots stabilize input; database/cross-store recovery still open. |
| U-042 | **Accepted priority — 2026-11-15** | Invest in shared discovery and reading before deep application-specific integrations; discover accessible information without requiring application declarations. | [Architecture](ARCHITECTURE.md#shared-discovery-and-reading-first) and [reading guidance](docs/specifications/modules.md#shared-discovery-and-reading); source authority remains separate from Umbrella observations and relationships; not implemented. |
| U-043 | **Accepted direction — 2026-12-10** | Build complete domain operations and CLI first. Prefer Textual for interactive terminal use and use a responsive web counterpart where phone interaction is required. | Roundtrip is the initial terminal and responsive web pilot. |
| U-044 | **Accepted direction — 2026-12-10** | Roundtrip tracks catalog knowledge, wanted intent, monitoring, and possession independently. Spool owns execution for delegated jobs. | Spool delivery, production schema topology, and any consolidation remain separate design work. |
| U-045 | **Accepted — 2026-12-10** | Operational sovereignty is foundational. A feature is done when it works, is verified and documented, and the owner can operate and maintain it independently. | [Documentation and completion](UMBRELLA.md#documentation-and-completion). |
| U-046 | **Accepted direction — 2026-12-10** | Umbrella should become the authoritative shared administrative layer, informed by live inspection. | Commands are proposals. App-specific procedures stay with the app. See [central administration](UMBRELLA.md#central-administration). |
| U-047 | **Accepted priority — 2026-12-10** | Audit existing software, infrastructure and recovery before commissioning substantial new functionality. | Inventory the whole ecosystem and verify active systems first. See the [checkpoint](ROADMAP.md#operations-and-documentation-checkpoint). |

## Conflict resolution / migration notes

Older SlutOS/media-analyzer discussions mentioned **SQLite** as the working store and **PostgreSQL** as a possible future destination. The explicit later Umbrella architecture discussions (2026-10-28) chose PostgreSQL as the **Umbrella target**. This is a temporal distinction; it should not be rewritten as if earlier tools already use PostgreSQL.

Earlier design exploration sometimes used SlutOS and Umbrella interchangeably as the shared connective layer. The more recent architecture differentiates **Umbrella's shared technical core** (common layer) from **SlutTV** (media application) and **SlutOS** (data collection, analysis, and recommendations, with earlier observations/pattern context retained). Precise ownership is still subject to design.

## Vision clarification — 2026-11-01

The owner described Umbrella as a home for their whole life: applications, files, documents, spreadsheets, receipts, databases, and other information. AI should automatically notice relationships and offer practical help. A screen should hold what the owner wants and support a sense of containment and co-regulation. Running the system should be simple and standardized, without repeated infrastructure churn.

The initial whole-life clarification established the scope and experience in [VISION.md](VISION.md), preserving application independence and a small technical core. Subsequent starting-interface choices and deployment recommendations are recorded below; models, connectors, and detailed implementation remain open.

## Portability and minimal tools — 2026-11-01

The owner traced the seed to a JDE-to-SAP migration that left dependence on the old application. Records and their meaning/history should outlive individual software. The ERP idea became a lens for running the owner's life flexibly, rather than a commitment to deliver a commercial ERP. The E46 CD burner illustrates small tools that solve useful jobs and can stay useful.

The agreed practical starting direction is now a plain browser directory listing, close to the filesystem, with JetBrains Mono. Nextcloud, Filestash, other file managers, Git bundles, and encrypted Backblaze backups were discussed as possibilities, not selected dependencies. The WireGuard/HTTPS entries are recommendations in response to the owner's hosting question, not owner-confirmed deployments. Configuration inventory is a possible future capability.

## Documentation sources and status labels

The original architecture notes reconstructed conversations from 2026-10-28–30 and three Project sources titled `Responsive view modes.txt`, with earlier SlutOS discussions supplying context on media-analysis tools. That reconstruction was a first pass, not a complete audit of prior conversations, attachments, or repositories. The owner clarified the vision directly on 2026-11-01.

Accepted means an explicitly chosen requirement or direction, not implemented functionality. A direction is an agreed working default; a recommendation is advice awaiting selection; a proposal or possible capability is an idea rather than a requirement; open means no settled decision. Earlier SQLite-based tools remain distinct from the later PostgreSQL target.

## Media application replacement — 2026-11-15

The owner clarified that **SlutTV has replaced StashOS**. Current media-application integration references now use SlutTV. Earlier StashOS discussions remain historical context; this correction does not establish which capabilities SlutTV implements or settle its integration boundary with SlutOS.
