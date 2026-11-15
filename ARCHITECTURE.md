# Umbrella — Architecture and Boundaries

**Updated:** 2026-11-14; automatic history and checkpoint direction recorded

## What this architecture supports

Umbrella aims to bring the owner's whole life into one connected place, with AI that notices useful relationships and helps make daily life easier. See the [vision](VISION.md) for the intended experience.

The **shared technical core** stays small: it supports identity, relationships, access, provenance, and meaningful history across applications. Years later, files and records should still have discoverable meaning, context, origin, relationships, and revision history. SlutTV, SlutOS, Etsy tools, and future applications can retain their own interfaces, data structures, and development schedules. A small core supports a broad experience.

## Guiding decisions (accepted)

1. **Personal usefulness first:** begin with a lightweight browser view of real files; SlutTV and SlutOS remain key applications to connect. Let useful work drive the common foundation.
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


A future inventory capability may discover configurations and dotfiles within selected roots, then track chosen files. Observing a change made by an external application does not establish its author or intent. Expose only selected content through the browser; tracking a dotfile does not make `.git` directories or credentials downloadable.

Nextcloud, Filestash, and other existing tools remain possible integrations or implementation candidates, rather than selected foundations. Extending or wrapping an existing tool may be enough; a source fork needs a concrete reason and brings ongoing maintenance.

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

Endpoint names, authentication, versioning, schema evolution, transport, and standalone/offline reconciliation are **open**. Do not treat the list as a finished API.
