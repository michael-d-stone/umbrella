# Umbrella — Architecture and Boundaries

**Updated:** 2026-11-14; automatic history and checkpoint direction recorded

## What this architecture supports

Umbrella aims to bring the owner's whole life into one connected place, with AI that notices useful relationships and helps make daily life easier. See the [vision](VISION.md) for the intended experience.

The **shared technical core** stays small: it supports identity, relationships, access, provenance, and meaningful history across applications. Years later, files and records should still have discoverable meaning, context, origin, relationships, and revision history. SlutTV, SlutOS, Etsy tools, and future applications can retain their own interfaces, data structures, and development schedules. A small core supports a broad experience.

## Guiding decisions (accepted)

1. **Personal usefulness first:** use the Roundtrip evidence pilot and one reviewed SlutTV reference to drive the shared data foundation. Advance the lightweight file browser in parallel.
2. **Universal identity, not universal schema:** Umbrella assigns or recognizes stable, addressable `umbrellaID`s. It does not dictate how every kind of record must be modeled internally.
3. **Applications are independently useful:** other developers can build compatible software without needing permission from Umbrella's author or modifications to its core.
4. **Sharing is optional:** an application can operate standalone or within a silo; Umbrella participation should not require publishing every piece of its data to every other app.
5. **Relationships cross domains:** a media item, a file, an event, a purchase, or a person may be linked when there is useful meaning in that relationship. The exact relationship vocabulary is extensible.
6. **History is not casually overwritten:** corrections, reversions, and deletions preserve context; derived AI interpretations are not silently promoted to observed facts.
7. **FOSS-first and approachability matter:** prefer open standards and replaceable dependencies; integration should be a comprehensible contract. [License selection remains pending](CONTRIBUTING.md#license-policy).
8. **Keep access independent of AI and the screen:** basic access and control must work headlessly and without AI. AI assistance and a supportive everyday screen are central experience goals; the core must remain usable independently of them.
9. **Deployments are reproducible:** pin component versions and keep upgrades under user control; see [deployment requirements](UI-AND-DEPLOYMENT.md#7-hosting-and-maintenance).

## Logical responsibilities

### Umbrella's small common layer

- Resolve stable identity, including references to external application identities.
- Carry basic type/domain metadata so a record can be understood without forcing a common payload schema.
- Express relationships between identified records.
- Define access boundaries and permissions for shared data (authorization mechanism not designed yet).
- Record provenance, timestamps, durable actions, and lifecycle history.
- Provide integration/retrieval contracts that apps can use voluntarily.

### Application-owned domains

- App-specific records, fields, indexes, workflows, search, editing, playback, and user experience.
- Domain-specific interpretation and validation.
- Ability to continue operating without depending on every other Umbrella app.

### Not an immediate Umbrella requirement

- One universal record table containing all domain data.
- One mandatory database/schema/service/repository for every application.
- An interactive AI workbench (an optional, later-stage idea).
- Migrating all old tools before useful applications can exist.

## Filesystem-first starting point

Expose selected ordinary directories through a small web interface. Start with browsing and downloading, then add upload, rename/move, editing, and history deliberately. The interface direction and network recommendation live in [UI and deployment](UI-AND-DEPLOYMENT.md). Existing tools should continue to work on the same files without an import into an opaque application store.

The first browse/download slice can use nginx directory listings or simple generated HTML. Write operations need a backend. There is no requirement to introduce a JavaScript framework, PostgreSQL, Nextcloud, a forked file manager, or an always-running AI service just to browse files. PostgreSQL remains the target for future shared structured transactional state; that target does not force the initial file browser to depend on it.

Separate file content from derived indexing and analysis. A derived search index should be rebuildable; user corrections, relationships, and history are durable information, not disposable cache. Automatic history must include covered edits made by other tools, with Git for suitable text/logical history and Borg for binary revisions. Change detection and capture belong to the shared foundation; coverage, revision boundaries, and failure/recovery behavior remain open. See [automatic capture](DATA-AND-HISTORY.md#automatic-capture-across-applications). The PostgreSQL–Git journal remains subject to its [required protocol review](docs/specifications/journal.md).

A future inventory capability may discover configurations and dotfiles within selected roots, then track chosen files. Observing a change made by an external application does not establish its author or intent. Expose only selected content through the browser; tracking a dotfile does not make `.git` directories or credentials downloadable.

Nextcloud, Filestash, and other existing tools remain possible integrations or implementation candidates, rather than selected foundations. Extending or wrapping an existing tool may be enough; a source fork needs a concrete reason and brings ongoing maintenance.

## Files stay where they belong

**Accepted requirements — 2026-11-04:** search and record identity must not depend on files living on the Umbrella server. Supported sources may include local directories, mounted NFS/SMB shares, and connected services. Files remain at their source unless the user chooses to copy or move them. A source needs a working adapter or mount, permission, and connectivity; this goal is not a claim of implemented support for every storage system.

Keep indexes, OCR/analysis outputs, caches, identity mappings, and managed history in Umbrella's own configurable storage. Do not create .Umbrella folders, metadata sidecars, or Git repositories throughout indexed source directories. Reading and indexing a source should work with read-only access. Creating or updating a user's actual file is a separate explicit operation. Supporting a source must not require that source to provide its own search index.

Treat a source, its current path/remote identifier, and a record's durable identity as distinct concepts. Preserve provenance and confirmed identity across known moves; do not merge records solely because their content hashes match. Exact source identifiers, move recognition, and cross-source identity matching still require design.

A disconnected share or failed scan is unavailable, not evidence that its files were deleted. Keep prior indexed results with an availability indicator and last-successful-scan time; content access may need to wait for reconnection. Show search coverage, freshness, and failures rather than silently presenting an incomplete search as complete. Recheck permissions when serving content, and account for revoked access in cached search results.

Changes on network sources need reconciliation/rescans or source-specific change tracking; do not assume a local filesystem watcher sees every remote edit. Define restart, remount, reconnect, and deletion-detection behavior before claiming reliable history. These requirements are independent of Spotlight or a particular NAS implementation.

## Delegate storage access

**Accepted direction — 2026-11-04; not implemented:** keep Umbrella's core independent of the underlying filesystem and network protocol. Let existing operating-system mounts, storage software, or service-specific adapters perform access to the source. Umbrella uses their supported operations to build shared search, identities, relationships, and history.

**Lowest practical level, lowest useful complexity:** reuse standard Linux file operations for both local paths and OS-mounted NFS/SMB shares. Linux handles the network protocol; Umbrella's file-reading code need not know which protocol lies beneath a path. Configured-root availability and ordinary access errors still need handling.

A path-based adapter here can be a small function around existing file operations, not a new service or plugin framework. Prefer an existing mount, command, export, or file format before maintaining a new direct API integration. Add a source-specific adapter only when the useful job requires capabilities those simpler interfaces cannot provide. Follow the [service connector guidance](docs/specifications/modules.md#maintainable-service-connectors) for dependency selection, authentication, resumable reads, deliberate publishing, and visible failures.

For Google Workspace, the preferred first workflow is explicit import/export, local files and Git history, and occasional reviewed publishing. Local work should continue between exchanges. Manual downloads/uploads are a valid first implementation; automation can remain a small boundary tool rather than a permanent two-way synchronization system. It still needs authorization if automated and conflict checks before replacing a changed remote copy. See [office-file workflow](APPLICATIONS.md#google-workspace-local-files-first).

The intended boundary is:

Browser → Umbrella search/access interface → source adapter → existing mount, storage service, or application API.

The adapter supplies listings/records, available metadata, and authorized content reads. It advertises optional operations such as writing, version-aware updates, range reads, native search, or change tracking; the core must not assume every source behaves like a local disk. The [module requirements](docs/specifications/modules.md#storage-access-adapters) describe this boundary without selecting a protocol or library.

Search/indexing may still need to enumerate and read content; delegated transport does not make remote content searchable automatically. Umbrella can stream authorized content through its backend or use an appropriate source link, so an iPhone browser need not speak NFS/SMB. Credentials stay server-side. Adapter availability, errors, and permissions feed the existing coverage/freshness model.

## Shared discovery and reading first

**Accepted priority — 2026-11-15; not implemented:** put effort into shared discovery, format recognition, reading, record comparison, identity, and history so improvements help across applications. Application-specific integrations should be small additions where shared capabilities fall short. A person should be able to choose a useful calendar or editor without making a deep integration with that application a prerequisite.

Discover information before requiring identification of its application. Within selected, authorized sources, an initial scan or observed filesystem change can lead to recognizing a format, reading its records, and finding useful relationships. A module declaration or application API is not required when accessible data and an available reader are sufficient. Scans establish the initial inventory and reconcile missed changes; filesystem notifications prompt inspection rather than proving what changed or why.

**Umbrella can own what it learns without owning what it observes.** Source applications remain authoritative for their domain records. Umbrella preserves its observations, provenance, identity mappings, user corrections, and relationships in its own storage. Preserving those connections across application replacement requires deliberate identity reconciliation; it is not automatic merely because files remain accessible.

Lowest practical sophistication means the least useful machinery and ongoing burden. Reuse existing readers and standard formats. Recognizing a database container does not establish the meaning of its tables; an undocumented internal schema can require more maintenance than a supported export or API. Shared reading still needs maintenance and does not imply automatic support for arbitrary applications. See the [reading guidance](docs/specifications/modules.md#shared-discovery-and-reading) and [calendar example](docs/specifications/one-thing-many-contexts.md#calendar-discovery-from-files-to-records).

## Discovery boundary

An optional adapter advertises capabilities; discovery reads those declarations. Discovery does not establish trust, authenticate identities, grant permission, or execute capabilities. The local JSON/Python proof of concept is experimental, not a stable interoperability standard. It installs no dependencies, imports no plugins, makes no network calls, and writes neither databases nor Git history. See [module requirements and discovery format](docs/specifications/modules.md).

## Example of a cross-app relationship

An application might know a video by its own database ID and filesystem path. Umbrella's stable identity gives that item an addressable shared referent. A SlutOS analysis result may then point to that referent without copying the SlutTV video schema or having to adopt SlutTV's internal ID.

Identity protocol questions belong in the [identity specification](docs/specifications/identity.md); integration questions belong in the [module specification](docs/specifications/modules.md).

## Integration contract: intent, not finalized protocol

A minimum useful contract likely exposes:

- Stable identity and the app/domain that owns a record.
- A type or capability descriptor without a universal rigid schema.
- Shared relationship operations and referent resolution.
- Explicit access rules for what the requesting app may read/change.
- Origin/provenance and change/history information.

This list describes intent, not a finished API. See the [module specification](docs/specifications/modules.md#open-decisions) for unresolved integration details, the [journal specification](docs/specifications/journal.md) for the required review before synchronization, and [data and history](DATA-AND-HISTORY.md) for storage responsibilities.

```text
Initial file access:
  Browser -> VPN + HTTPS -> nginx / small backend -> selected directories
                            Git history added through deliberate actions

Broader shared foundation:
  Independent apps / external sources
    -> optional identity, relationship, access and provenance contracts
    -> PostgreSQL shared transactional state
       journal/outbox -> Git logical history
       file/object storage -> ZFS snapshots
```

This is conceptual, not a process, service, or deployment topology.
