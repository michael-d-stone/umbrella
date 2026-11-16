# Independent modules

Status: Requirements plus an experimental discovery format; no stable module protocol yet.

## Requirements

An application can be developed and released independently, run standalone, and retain its own storage. It decides which records and capabilities it can expose. No approval, code merger, registry listing, or maintenance by Umbrella is required. A module may be a small adapter beside an existing application rather than a rewrite.

## Shared discovery and reading

**Accepted priority — 2026-11-15; implementation pending:** prioritize reusable source observation, format recognition, readers, record comparison, identity, and history over separate deep integrations for each application. The declaration experiment below is one discovery route; it is not a requirement that every observed application advertise itself or be modified for Umbrella.

A minimal progression within authorized roots is: scan or notice a change, inspect the candidate, recognize a supported format, use an existing reader, compare observations, and connect identified records. Unknown formats or meanings can remain unknown. No new plugin framework or autonomous code execution is implied.

Keep container access separate from record meaning. A SQLite reader can reveal tables and values across many databases, but identifying appointments, recurrence, deletion, and record identity may require schema-specific knowledge. Read a consistent view using supported database mechanisms or exports; a filesystem notification does not identify a changed row or guarantee a completed transaction. Remote databases can enter through supported connections without local filesystem observation.

Prefer shared readers and maintained tools, then small application-specific mappings where needed. Evaluate internal database access against supported exports and APIs by reliability and ongoing upkeep, rather than assuming the lowest storage layer is always simplest. Observation and reading do not authorize writes to source records. Reader selection, schema-change handling, consistent capture, comparison, and identity reconciliation remain design work.

## Making an existing application compatible

For this experiment, create a UTF-8 `umbrella-module.json` beside your application or in a separate adapter directory:

```json
{
  "manifest_version": 1,
  "id": "org.example.notes",
  "name": "Independent Notes",
  "capabilities": ["org.example.notes.read"]
}
```

Run `python3 /path/to/umbrella/poc/discover.py /path/to/adapter-parent`. The application and its data can stay outside Umbrella's repository. Removing the manifest from the scanned tree removes it from subsequent discovery. The example uses an illustrative capability name, not a standardized or implemented records API.

Version 1 requires exactly these four fields. `manifest_version` is integer 1; `id` is a nonempty string with no whitespace; `name` is a nonempty string; `capabilities` is a list of unique nonempty strings with no whitespace. Empty capability lists are allowed. IDs must be unique within one scan. These checks are local experiment rules, not global identity guarantees. Module IDs are not umbrellaIDs.

Only files named `umbrella-module.json` under the selected root are read. Symbolic-link files and directories are excluded. Discovery sorts paths and capabilities for consistent output. Invalid declarations, duplicate IDs, missing roots, or unreadable manifests produce an error and no partial result. Declarations are untrusted metadata, never code to load or commands to run.

## Siloing, selective sharing, and disconnection

Today discovery shares no records and invokes no capability. To keep an application entirely outside discovery, omit its manifest or keep it outside selected directories. Discovery itself grants no access.

The future integration contract must default to no sharing and let users grant selected information and capabilities to selected recipients. The manifest is an advertisement, not consent. Existing applications should preserve their standalone interfaces and keep adapters optional. Do not implement a speculative authorization mechanism as if it were agreed.

Future disconnection must revoke future access, stop integration activity, and leave standalone storage usable. Treatment of already shared copies, in-flight actions, identity links, and permanent history needs specification; removing a declaration alone cannot revoke previously issued credentials or erase copies. This proof of concept issues no credentials.

## Storage access adapters

**Accepted boundary — 2026-11-04; interface not specified:** Umbrella delegates filesystem/network access to existing mounts, storage software, and source-specific adapters. An adapter may be a small integration with an existing tool, not another standalone service.

The common boundary should expose source identification, listing/enumeration, available metadata, and authorized reads. Optional capabilities include source-native search, change cursors, writes, conditional/version-aware updates, and seek/range access. Declare unsupported or unknown capabilities rather than silently promising local-filesystem semantics.

Normalize results for search and identity while preserving original source identifiers, locators, version tokens, and relevant limitations. Paths, timestamps, rename behavior, permission checks, and consistency guarantees differ by source. The core remains source-independent; adapters handle those differences, errors, and reconnect behavior.

OS-mounted local/NFS/SMB paths are the minimal first integration; API sources can follow through the same conceptual boundary. Umbrella's indexes, analysis outputs, managed history, and caches stay in its configured storage, outside the indexed roots. See [delegated storage access](../../ARCHITECTURE.md#delegate-storage-access).

This is a requirements boundary, not a finalized API or permission system. It adds no fields or behavior to the current experimental discovery manifest.

## Maintainable service connectors

**Design guidance — 2026-11-04; implementation pending:** ordinary files first, maintained tools next, small direct API connectors where needed. Add ongoing synchronization when its usefulness justifies maintaining it. Judge each connection by the continuing responsibility it adds and the work it saves.

Keep provider-specific authentication, fields, pagination, version handling, and errors inside a small connector. Browsing, search, and OCR consume understandable records and files with their source attached; changing providers should not require rewriting those consumers.

- **Access and dependencies:** reuse OS mounts, exports, and maintained download tools when sufficient. Direct APIs should earn their upkeep through useful capabilities such as permissions, remote history, change tracking, or publishing. Choose libraries by documented behavior, supported releases, security maintenance, compatibility guarantees, and an exit path, rather than age alone. Use a maintained authentication library or SDK where helpful; a small HTTP client may suffice for a small API.
- **Interruption and recovery:** set timeouts, follow pagination, save resumable progress, respect rate limits, and retry temporary failures with bounded increasing delays and jitter. Use supported change tracking where useful; define recovery when a saved cursor expires. Resume safely after restarts and interrupted downloads.
- **Writes:** treat publishing as a separate capability. Use supported idempotency/request identifiers and version checks. If an outcome is uncertain, reconcile with the provider before retrying a potentially duplicating operation. A lost response does not prove failure, and providers do not all offer the same guarantees.
- **Authentication:** use supported login flows, refresh credentials where supported, keep secrets separately, and request only necessary permissions. Explain when user reconnection is required.
- **Visibility:** expose last successful refresh, coverage, and failures. An unavailable source is not evidence of deletion. Keep useful diagnostics without logging credentials or private document contents.
- **Evidence and validation:** preserve source IDs, versions, and suitable downloaded originals so local analysis can be rerun. Test expired credentials, interruptions, pagination, unexpected fields, rate limits, uncertain write outcomes, and compatibility changes at the connector boundary. Prefer stable API versions with documented compatibility policies.

For example, download a spreadsheet and record its source and version, then let local tools extract and index it. Browsing and searching the retained copy can continue during a provider outage, with freshness visible. Publishing is deliberate and checks for remote changes first. This extends the [local office-file workflow](../../APPLICATIONS.md#google-workspace-local-files-first); it does not require permanent two-way synchronization.

Provider-specific protocols, dependencies, credentials storage, retry limits, and reconciliation rules still need implementation decisions. These requirements do not change the discovery manifest or imply implemented connectors.

## Longer-term: AI-assisted module creation

**Owner's goal — 2026-11-04; not implemented:** consistent source representations and module contracts should eventually let AI help people add capabilities for information not yet represented.

An assistant could use source documentation, representative samples, existing tools, and expected results to propose an extractor, mapping, or small integration. Reuse the [source/representation methodology](../../DATA-AND-HISTORY.md#8-sources-representations-and-presentation), preserving evidence, limitations, access boundaries, and original data. A module can remain a small command or function; generated integrations do not require a new service.

Validate proposed behavior against representative fixtures and expected changes before enabling real writes. Missing source access or documentation may require user input; this goal does not promise automatic support for every format or service. Neither a final module-authoring interface nor an autonomous execution policy is selected. This goal is distinct from requiring a general AI workbench as the first implementation.

## Open decisions

Capability schemas, schema evolution, and version negotiation, transport, authentication, consent, revocation, domain trust, interoperability tests, relationship schemas and vocabulary, record formats and mapping, export, standalone/offline reconciliation, and API/SDK endpoint design remain unresolved. A future protocol must allow independent implementations without a central approval gate.
