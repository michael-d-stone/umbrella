# Umbrella

## A modular personal ERP system and its engineering philosophy

**Status:** Revised working philosophy, revision 04, December 10, 2026

**Scope:** Umbrella applications and shared infrastructure

**Precedence:** Carries forward revision 03 and adds the confirmed decision on operations, documentation, and administration. Deployment and migration decisions are made in their own checkpoints.

## 1. Purpose

Umbrella is a modular personal ERP system built upon Unix principles, evidence-based information management, transactional integrity and historical continuity. It is both a governing engineering philosophy and a family of independently useful software components that express that philosophy. Umbrella itself supplies shared information-management infrastructure; domain applications give those records meaning and provide task-specific interfaces.

The objective is the quiet accumulation of objective competence. Work performed today should leave the system better informed, more capable, and less dependent on repetitive human effort tomorrow.

Information is the primary asset. Applications are interfaces for working with information. No application should unnecessarily become the owner, gatekeeper, or sole interpreter of a user's data.

## 2. ERP-style foundations and agility

Umbrella applications are fundamentally record-keeping systems with domain-specific frontends. The common foundation is the discipline of enterprise resource planning (ERP), adapted to a personal digital environment rather than a conventional business administration suite. The system is integrated without requiring a monolithic application or a universal graphical administration console.

A media player, book reader, acquisition utility, storage auditor, or inventory manager may look entirely different to the user. Underneath, each should maintain reliable records of the things it manages, their identities, relationships, evidence, changes, and operational history.

For any managed object, the system should be able to answer, where applicable:

- What is it?
- Where did it come from?
- Where is it now?
- What does it contain?
- Is it intact?
- What is it related to?
- What has changed since it was acquired?
- What evidence supports what we know about it?

Record keeping is a foundational capability, not an afterthought. The ordinary interface should not resemble an ERP administration console. Administrative work and analysis are CLI-first; graphical administrative views are task-specific.

**Confirmed refinement, December 10:** the owner conceived Umbrella as a philosophy capable of governing a more agile ERP than systems previously encountered. Personal applications are concrete proving grounds, not a limitation on the philosophy's applicability. Enterprise feature completeness is not a development requirement. The discussion of buyers, contracts, pricing, item lists and forecasts tests the architecture; it does not authorize building a commercial ERP.

Agility means composable domain operations, controlled extensibility, adaptable workflows, direct analytical access, portable records and replaceable interfaces. It does not mean bypassing validation, relational constraints, provenance or transaction boundaries. Avoid universal schemas consisting primarily of arbitrary key/value fields merely to accommodate unknown future requirements. Add real capabilities incrementally without sacrificing the meaning of existing records.

## 3. Evidence before conclusions

The objective of reconciliation is to establish the most accurate canonical representation supported by evidence, not to learn arbitrary user preferences for representing facts.

The following statement from the project discussion is foundational:

> It’s not that it needs to remember decisions it just has to remember everything leading to the decisions and the evidence makes the decisions…evident.

The system should aspire to one correct canonical representation for a fact in its proper context, with the rigor of scholarly citation. Different spellings, identifiers, historical names, and source claims are evidence to investigate, not automatically interchangeable preferences.

This does not mean the system can always establish the truth. Evidence may be incomplete, contradictory, or incorrect. Facts may change over time, and legitimately distinct editions, translations, or historical names may coexist. Preserve those distinctions; expose uncertainty rather than inventing certainty.

Separate four conceptual layers:

1. **Evidence:** original documents, source records, and observed information.
2. **Assertions:** individual claims extracted from or supplied with that evidence.
3. **Reconciliation:** assessment of identity, accuracy, authority, scope, and conflicts.
4. **Canonical records:** the current best-supported representation.

Each field should effectively have a bibliography. A citation should identify its source, relevant external identifier or document location, and observation or retrieval time when available. Preserve the source's original wording independently of normalization.

First-party evidence is often valuable, but authority is contextual. A publisher can be authoritative about its own release while another source may have stronger evidence about a different fact. Agreement among sources is not necessarily independent corroboration if they copied one another.

Manual corrections, source conflicts, and new observations must remain inspectable. Manual input is not, by itself, proof of accuracy. Citations may be attached to manual edits without making them mandatory for every edit. Distinguish a manual assertion from independently verified evidence; precedence and conflict-resolution rules remain explicit application policies.

## 4. Preserve the evidence

Retain the original information from which structured data was derived when lawful, appropriate, and practical. Do not discard it simply because a parser has extracted useful fields.

For example, Roundtrip can retain manually saved publisher catalog pages and the assertions extracted from them. A better parser can later reprocess those pages without fetching them again. An application can retain an external metadata response and cite the exact evidence supporting a field.

A shared evidence store is a desired Umbrella capability. A proposed implementation is an immutable, content-addressed store with cryptographic hashes, references from application records, and deduplication of identical evidence objects. Storage layout, hash algorithms, interfaces, retention, access controls, and backup mechanisms remain implementation decisions.

Evidence retention does not mean indiscriminate collection. Exclude credentials, authentication secrets, and unnecessary private information. Respect applicable access restrictions, source terms, and retention obligations. Preserve the original artifact when safe to do so; if redaction is necessary, record that the retained artifact was redacted.

**Store the evidence. Derive the data. Preserve the history.**

## 5. Identity is independent of representation

Distinguish the logical object from its physical representations.

A work may have multiple editions or encodings. An image set may be stored in an archive or a directory. A file may be renamed or moved without changing the identity of the work it represents. A change in file contents may constitute a new version rather than a new logical object.

Use stable internal identities and explicit relationships rather than treating names, paths, or external identifiers as universal primary keys. Preserve external identifiers with their namespaces and provenance. Keep aliases and historical representations where they describe the same entity; do not merge unrelated objects merely because their names are similar.

A filename is evidence, not identity. A hash identifies particular bytes or, for perceptual fingerprints, suggests similarity; neither establishes every semantic relationship on its own.

Inventory illustrates the same principle. A physical product, supplier offering, sale listing and individual stock unit are related but distinct. A digital work, publisher release, download candidate and local copy are likewise distinct. Shared primitives are desirable; a universal item schema is not a requirement.

## 6. Linux-style file identification

Identify files by examining what they actually contain, not simply by trusting their extensions or the application that created them.

Use the Unix/Linux approach to file recognition: magic signatures, format-aware inspection, container analysis, and validation. `libmagic` or the `file` utility can provide an initial classification, with specialized libraries supplying deeper inspection when needed.

A ZIP signature alone, for example, does not distinguish an EPUB from a DOCX or an ordinary archive. Inspect the internal structure. Record uncertainty and unsupported formats rather than forcing an incorrect classification.

An application name is not a file format. Office 2003, Office 2007, and Adobe Premiere are application products, not prerequisites for processing the information stored in their supported formats.

## 7. Use specialized primitives rather than application suites

Prefer established, narrowly focused libraries and utilities to large application-specific dependencies. Choose the smallest appropriate tool that can reliably perform the required operation.

Candidate building blocks include:

| Function | Candidate tools |
|---|---|
| File recognition | `file`, libmagic |
| Video and audio inspection and transformation | FFmpeg, libav |
| Image processing | libvips and format-specific libraries |
| Archives | libarchive |
| PDF processing | MuPDF, qpdf |
| Modern office documents | OOXML and ODF parsers |
| Legacy office containers | libolecf and format-specific parsers |
| HTML and XML | libxml2 and appropriate parsers |
| OCR | Tesseract |
| Structured operational records and analytics | PostgreSQL 16 (chosen platform direction) |
| Vector similarity, if needed | pgvector (candidate PostgreSQL extension) |
| Filesystem storage and integrity | ZFS |
| Source code version control | Git |
| Interactive terminal presentation | Python/Textual (preferred direction) |
| BitTorrent engine, if needed | Transmission engine (candidate; evaluate integration and licensing) |

This table is illustrative, not an approved dependency manifest. A library must be evaluated for format coverage, fidelity, security, licensing, maintenance, and the actual operation needed. Some proprietary formats and application behaviors may not be reproducible with available libraries; report limitations instead of silently degrading data.

Inspect, parse, extract, validate, and transform files through composable tools. Retain original files when appropriate, distinguish derived artifacts from originals, and document transformations. Replacing an application need not require replacing its competent underlying engine. Existing external applications can remain optional integrations rather than mandatory dependencies or immediate rewrite targets.

## 8. History, revisions, and reversibility

Retain actual Git for source code, documentation, and version-controlled schema migrations. Borrow Git's discipline for application history without requiring Git to store every record or large binary payload. Actual Git storage for selected catalog artifacts is an open implementation decision; do not confuse application-level revision history with repository commits or PostgreSQL recovery logs.

Maintain attributable revision history for relevant changes: record identity, old and new values, time, actor or process, supporting evidence, and transaction grouping where applicable. An application should be able to inspect earlier state, compare revisions, revert individual changes, and, where supported, restore a historical catalog state.

Reversion and restoration should create new historical transactions rather than erasing the intervening history. Preserve both what changed and why the change was justified. Do not conflate a record's historical state with the evidence supporting it.

Physical recovery is a separate issue. A journal can record that a file existed without retaining its original bytes. Restoring those bytes requires a retained version, backup, or snapshot. Coordinated ZFS and database checkpoints are a candidate approach, not a mandate for destructive filesystem rollback.

Operational event recording, such as FlightRecorder, and authoritative state revisions serve related but different purposes. They should have coherent interfaces and correlation identifiers without requiring every transient event to become a catalog revision.

## 9. Independent tools and shared capabilities

Follow the Unix tradition of composable tools with well-defined responsibilities. Applications should remain independently useful, communicate through documented interfaces, and avoid directly modifying one another's owned records. Shared database infrastructure does not imply unrestricted cross-application writes.

A shared capability does not necessarily require a central daemon or mandatory runtime service. It could be a library, command-line utility, protocol, portable schema, database capability or service, depending on actual needs. Logical ownership does not dictate process, repository or deployment boundaries.

The current ecosystem illustrates the philosophy. The following descriptions combine existing roles with agreed direction and proposed ownership; they are not claims that all functions have shipped.

| Component | Responsibility |
|---|---|
| SlutTV | Media catalog, metadata reconciliation, integrity, and playback |
| Library | Cataloging and reading written works; presently also contains acquisition functionality |
| Roundtrip | Format-agnostic acquisition inventory, procurement, local document ingestion, monitoring and reconciliation |
| Spool | Download execution and persistent job state; possible broader queue infrastructure |
| Stockroom | Physical inventory and Etsy shop/commerce management (under development; detailed boundaries open) |
| Dredge | Storage auditing and filesystem inventory |
| Quiet | Shared responsive browser interface design and presentation components |
| FlightRecorder | Durable operational events, sessions and activity accounting |
| Map | Audiovisual analysis, embeddings and model evaluation |
| SlutOS | Potential cross-application personal analysis; exact boundaries open |
| Umbrella Core | Common information-management infrastructure and system administration |

Desired shared capabilities include evidence storage, citations, revision journals, file identity and integrity, and eventually system-wide file management. Shared metadata interchange is another candidate capability.

Do not halt domain application development to build a comprehensive framework in anticipation of hypothetical needs. Establish sound boundaries now; extract common infrastructure when real use cases justify it. The precise service architecture remains open. A common schema, reusable core library and CLI are the proposed concrete expression of Umbrella itself.

## 10. Own the data

Favor documented formats, local ownership, predictable storage, portable exports, and recoverable records. External services are sources or optional capabilities, not the sole authority over locally managed data.

Keep source records separate from derived data. Make exports usable without the originating frontend where practical. Version interchange schemas and provide explicit migration paths. Backups should include enough data and documentation to recover the system, not merely its presentation layer.

Do not make ordinary access to local information unnecessarily dependent on internet availability, a vendor account, or a particular application version.

### Operational sovereignty

The owner must possess the knowledge necessary to independently install, configure, operate, inspect, maintain, troubleshoot and recover the system. Operational knowledge is an essential part of software delivery and must remain accessible without reliance on the developer or an AI assistant.

Owning the machinery also means knowing how to run it. AI should accelerate the accumulation of competence. Keep operating knowledge in readable, versioned manuals the owner can use offline.

## 11. Quiet on the outside

Sophisticated internals should not create a burdensome user interface.

Present the information and actions needed for the task at hand. Build complete functionality through the application core and CLI before investing in graphical administration. The CLI is the preferred operational and analytical interface. Reveal provenance, revisions, technical details, integrity reports, and other administrative information on demand. A clean reading or playback experience need not advertise the machinery beneath it.

Quiet provides a shared visual language and reusable browser presentation primitives. Individual applications define the policies and interactions appropriate to their domains.

Avoid gratuitous animation, distracting interface elements, unnecessary choices, and redundant administrative steps. The software should do the bookkeeping so the user does not have to perform it manually.

## 12. Deliberate automation and safety

Automate repetitive observation and processing where reliable. Distinguish a suggestion from a verified fact, and distinguish detection from authorization to take destructive action.

For example, detecting potential duplicate files does not authorize deletion. Detecting a changed path does not authorize moving a file. A historical catalog restore does not authorize rolling back unrelated filesystem data. Knowing a resource exists does not authorize its acquisition. Monitoring a collection is not equivalent to ordering or downloading it unless the applicable policy explicitly permits execution.

Make consequential operations explicit, inspectable, and reversible where feasible. Respect application-specific boundaries on acquisition, network access, copyright, source authorization and external submissions. Record failures and partial completion rather than disguising them as success.

## 13. Engineering discipline

- Prefer clear, durable interfaces over fashionable abstractions.
- Prefer tested, replaceable primitives over tightly coupled application suites.
- Maintain source code, versioned schemas, and meaningful documentation.
- Test against actual formats and representative fixtures, including malformed or ambiguous inputs.
- Make changes auditable and failures diagnosable.
- Avoid speculative complexity; introduce shared infrastructure when it serves demonstrable requirements.
- Distinguish confirmed requirements, proposals, and unresolved questions in project roadmaps.

The philosophy should guide implementation, not substitute for engineering evidence. A proposed capability is not an implemented feature, and a passing test is only evidence for what that test actually covers.

Use versioned planning checkpoints, a planning index when useful, bounded milestone plans and dated acceptance evidence. Preserve prior decisions and explicitly document supersession. Do not equate a design checkpoint with authorization to refactor or migrate a running system.

### Documentation and completion

Documentation must reflect what actually exists. Keep app-specific instructions beside the app and shared infrastructure and recovery instructions in Umbrella. Scale the documentation to the application. Small tools can cover several responsibilities in one document, and larger apps can use separate feature manuals.

| Category | Purpose |
|---|---|
| Quickstart | Installation and initial operation |
| Operations | Everyday administration |
| Configuration | Settings, locations and defaults |
| Maintenance | Updates and scheduled upkeep |
| Troubleshooting | Diagnosis and remediation |
| Recovery | Backup and restoration |
| Architecture | How the components work and connect |
| Changelog | Historical changes |
| Roadmap | Current state and future direction |

A feature is finished when it works, has been verified, is documented, and its owner understands how to operate and maintain it independently. Where recovery is relevant, verify it with an isolated restore. Record the version, environment and limits of each check.

## 14. CLI-first functionality and composability

**Confirmed direction:** build everything CLI-first. The owner prefers administration and data analysis at the terminal; add graphical functionality when there is a real use case. FFmpeg is a reference for functional design: express the requested operation, combine primitives, and let the tool perform it without requiring a separate graphical workflow for every combination.

> Functionality belongs to the core. Interfaces merely expose it.

The CLI, API, Textual TUI and Quiet frontend should invoke the same validated domain operations rather than implement separate business logic. CLI access must not bypass provenance, permissions, transaction boundaries or destructive-operation safeguards.

Common CLI conventions (proposed contract to refine across projects):

- Complete functional coverage, composable query and mutation operations, and clear built-in help.
- Standard input/output, predictable exit status, errors on stderr and machine-readable output (CSV, TSV, JSON). Keep diagnostic text out of data streams.
- Dynamic shell completion and explicit entity lookup using the same resolution logic as graphical search. Canonical names, aliases and stable identifiers should work consistently. Reject ambiguous or unknown references rather than silently inventing records.
- Scriptable execution; no mandatory interactive prompts for legitimate automated work when intent is explicit. Preview or dry-run consequential changes; apply against a well-defined target set and record the outcome.
- Bulk operations across an entire query result, not just a rendered page. Support CSV import/update/export with stable identifiers, validation and reversible transactions. Use richer interchange formats for structures CSV cannot represent faithfully.
- Consistent syntax across applications where sensible, without forcing unlike domains into artificial uniformity.

A terminal is not a second-class user interface. The graphical interface is deliberately selective, not the boundary of the system's capabilities. The goal is power without compulsory visual complexity.

## 15. PostgreSQL 16 and shared analytical access

**Confirmed direction:** standardize Umbrella projects on PostgreSQL 16. Do not introduce DuckDB merely for cross-application analytics; use PostgreSQL and ordinary SQL first. Existing databases remain operational until deliberate, tested migrations are authorized.

**Preferred proposed topology:** one PostgreSQL instance containing a database named `umbrella`, with independently owned application schemas:

```text
umbrella (database)
  umbrella       shared infrastructure
  sluttv         media catalog
  map            analysis and embeddings
  flightrecorder operational events and sessions
  roundtrip      acquisition inventory
  library        written works
  slutos         personal data, if appropriate
  spool          acquisition execution, if independently owned
  stockroom      physical inventory and commerce, if appropriate
  dredge         storage observations, if persistent storage is needed
```

The owner endorsed the meaning of the shared `umbrella` schema. The precise database/schema arrangement is a design direction discussed and recommended, not a finalized deployment contract. Additional schema names above are illustrative extensions for the newly discussed projects, not a requirement to create one schema for every tool. Confirm against existing implementations before migration.

Separate schemas permit ordinary cross-application SQL joins and foreign keys where justified, while distinct roles and schema ownership provide logical isolation. Prefer documented, versioned interfaces and read-only analytical views for cross-domain analysis. Each application controls its own mutations; shared operations must have an explicit owner. Avoid implicit dependencies, accidental cascades and unrestricted cross-schema writes. Shared schema and application migrations require dependency ordering and compatibility checks. Test coordinated backup and restore because independent schema recovery is more complicated than restoring entirely separate databases.

Use PostgreSQL relational constraints, transactions, recursive queries, full-text search, JSONB, temporal range representations and native aggregation/export facilities where appropriate. pgvector is a candidate for Map embeddings, not a mandatory extension. PostgreSQL WAL and point-in-time recovery address database disaster recovery; neither substitutes for meaningful record-level revisions and reversibility. ZFS remains the storage and integrity foundation for physical files and evidence artifacts, with coordinated recovery procedures to be designed.

The applications may expose convenient queries through their CLIs; a restricted read-only `psql` role can support arbitrary cross-application analysis without requiring another database engine or GUI. Raw database writes are not an administrative shortcut around Umbrella's domain rules.

## 16. Umbrella Core as software

Umbrella knows what a record is, how it is identified, where its claims came from and how it has changed. SlutTV knows what a movie is; Library knows what a book is. The common layer should not absorb the domain semantics of every application.

Proposed shared capabilities and ownership:

| Capability | Responsibility |
|---|---|
| Identity | Stable identifiers and cross-application references where justified |
| Evidence | Retained artifacts, digests, source observations and citations |
| Provenance | Link assertions to evidence and record origin |
| Revisions | Inspectable historical state, diffs and attributable changes |
| Transactions | Coherent grouped operations, previews and reversibility |
| File registry | Identity, paths, observed revisions and integrity |
| Application registry | Registered applications and schema versions |
| Jobs | Common scheduling/execution primitives where reuse is justified |
| Accounts | Shared user identity where needed |

Three proposed concrete components are a shared `umbrella` schema, a reusable core library (working name `libumbrella`) and an `umbrella` CLI. These names and the boundaries between library and service are not finalized. A universal object registry, shared account service and common job manager are candidates, not requirements to build immediately. Avoid a generic entity model that defeats relational integrity or forces all domain data into arbitrary key/value fields.

Illustrative future operations: `umbrella evidence inspect`, `umbrella history`, `umbrella diff`, `umbrella verify`, `umbrella jobs list`, and `umbrella applications list`. Exact syntax remains open.

FlightRecorder remains responsible for operational events and session accounting; revisions describe authoritative state changes. Map owns its analysis and model records, SlutTV owns media catalog data, and Roundtrip remains independently useful as an acquisition system. Do not move domain logic into Umbrella merely because it shares infrastructure.

### Central administration

Umbrella is intended to become the authoritative administrative layer for the ecosystem. Its inventory should cover repositories and installed versions, systemd services and timers, ports and private routes, domains and proxies, ZFS pools and mounts, PostgreSQL databases and roles, shared dependencies, backup and recovery, and the locations and ownership of configuration. Applications retain their own domain responsibilities.

Proposed CLI commands include `umbrella inventory`, `umbrella services`, `umbrella dependencies`, `umbrella storage`, `umbrella databases`, `umbrella doctor`, and `umbrella backup status`. Start future CLI work with read-only inspection of the actual environment. Use maintained records where live discovery cannot supply the answer, and identify what was observed, declared, or unavailable. Establish the initial inventory through a manual audit.

## 17. Terminal-first, not terminal-only

**Confirmed refinement, December 10:** Python/Textual is the preferred interactive terminal presentation direction across Umbrella where appropriate. Dredge is a practical architectural reference: the scanner produces typed inventory models and the CLI and Textual application consume them. Do not couple domain logic to widgets or require the TUI to run for ordinary CLI operations.

Textual is the preferred TUI technology, not a requirement that every existing application be rewritten. Task-specific web applications such as SlutTV retain their established user-facing workflows. A terminal desktop layout does not scale well to a phone; where a Textual application needs interactive mobile access, provide a responsive browser counterpart that preserves its information architecture, terminology, task flows and visual identity. Roundtrip explicitly requires such a counterpart. Do not literally reproduce terminal character cells or require pinch/zoom to operate the phone interface.

| Layer | Role |
|---|---|
| Core and CLI | Complete validated domain functionality, administrative operations, scripting and analysis |
| Textual | Keyboard-first interactive desktop/terminal presentation |
| Quiet responsive web | Touch-appropriate counterpart and task-specific browser interactions |

Phone use is secondary for most operational applications; mobile-first development is not a requirement. Desktop terminal fonts are user/terminal controlled. Locally served fonts, including JetBrains Mono where appropriate, are a presentation proposal, not a universal font mandate; preserve existing application-specific typography decisions.

Preferred implementation sequence for new terminal-oriented applications: core and CLI, Textual, then responsive web. Preserve a common operation layer, avoid duplicate business logic, and test the target devices. Browser-hosted Textual, already used by Library, is a possible implementation to evaluate, not proof of suitable phone usability. Quiet supplies reusable presentation conventions; it need not reproduce every administrative operation visually.

## 18. Knowledge, intent, action and possession

The Roundtrip design discussion established a useful distinction for any inventory or procurement system:

**The catalog is knowledge. The wanted list is intent. The queue is action. Possession is an observed or recorded condition.**

These must not collapse into a single record state. A complete external catalog can be useful without acquiring anything. A resource may be wanted without automated monitoring, possessed but monitored for an upgrade, or known but currently unavailable. Separate monitoring policy from the resource itself. Separate external availability, metadata completeness, local presence and integrity.

A metadata authority, indexer and acquisition provider answer different questions: what exists, where it is available, and how it can be obtained. One service may fill several roles; record the role of each observation. Failure to discover or retrieve information is not proof that an item does not exist.

The analogous distinctions in commerce include item master, supplier catalog, negotiated contract item, effective price, stock holding, requirement, purchase commitment and receipt. Keep observed facts, policy preferences, forecasts, recommendations and authorized transactions separate. Shared identity and evidence primitives can support these records without requiring common domain-specific schemas.

## 19. Spool and shared execution

**Confirmed historical context:** the owner wanted to replace SABnzbd and Transmission as applications and build Roundtrip. The Unix `/var/spool` convention suggested a persistent, potentially system-wide queue. The existing Spool repository is currently focused on NZB acquisition and plans a download service, not a universal job runner.

A useful working separation is that Roundtrip owns procurement intent and Spool owns execution, including persistent queue state, retrieval, verification, processing and retention. Workers or engine adapters perform protocol-specific operations. Manual acquisitions remain valid without Spool. Existing acquisition applications can be integrated while native capabilities develop. No immediate replacement of the Arr stack is required.

Roundtrip and Spool may eventually be consolidated, while retaining logical ownership boundaries. That is a confirmed possibility, not a merger decision. Shared execution primitives may eventually serve SlutTV, Map, Library and other tools if actual use cases justify them. The placement of common jobs in Spool or Umbrella Core remains open; avoid competing job authorities and premature universal scheduling infrastructure.

A proposed job contract would preserve durable identities, explicit submissions, idempotence, scheduling and retry policies, observable failure, restart recovery, result manifests and consumer acknowledgement. Domain applications remain responsible for deciding what work means and when it is authorized. Download completion, processing readiness, import acknowledgement, seeding and cleanup eligibility are distinct lifecycle dimensions. Exact contracts and dependencies require bounded implementation plans.

## 20. ERP applicability and domain ownership

An enterprise ERP governed by this philosophy might express separate domains for procurement, inventory, contracts, pricing, planning and finance. The buyer can consume data across these domains through a Roundtrip-like workstation without Roundtrip necessarily owning every record. The following is an illustrative model, not an approved list of repositories or features.

| Conceptual responsibility | Illustrative ownership |
|---|---|
| Procurement, sourcing and purchasing | Roundtrip-like procurement domain |
| Physical inventory, sales and fulfillment | Stockroom-like inventory/commerce domain |
| Item master and specifications | Appropriate master-data/domain owner |
| Contract lifecycle, obligations, amendments and renewal | Contract domain |
| Supplier/customer price lists and negotiated rates | Pricing domain or appropriate owning contract/commerce domain |
| Demand forecasts and replenishment requirements | Planning domain |
| Accounting, budget and settlement | Finance domain |
| Execution and operational queues | Spool or other appropriate execution service |
| Evidence, identity, revisions and shared primitives | Umbrella Core |

A signed contract is evidence for structured terms and obligations; preserve its versions and effective dates. Prices depend on scope, currency, quantity, unit, supplier/customer, contract and effective period, not just the identity of an item. Forecasts are predictions with assumptions and dates, not transactions. Purchase recommendations are not authorized orders. These examples demonstrate the philosophy's applicability to conventional ERP, not a mandate to implement these domains now.

Stockroom, Roundtrip, Dredge, Library and SlutTV expose different inventory and reconciliation requirements. Learn from real implementations before extracting common infrastructure. Keep logical application boundaries even if deployment becomes consolidated. Avoid designing a commercial ERP framework in advance of actual needs.

## 21. Summary

Umbrella is a modular personal ERP system and a philosophy applicable to agile ERP engineering more generally. It is built upon Unix principles, evidence-based information management, transactional integrity and historical continuity.

Its software consists of independently useful domain applications and a common foundation. PostgreSQL 16 supplies structured records and analytical access; ZFS supplies physical storage; Git supplies source control and inspires historical record keeping; the CLI supplies comprehensive operational power; Textual supplies keyboard-first interactive presentation; Quiet supplies task-specific responsive browser presentation.

Its purpose is not to accumulate software. Its purpose is to accumulate reliable information, useful capabilities, and the evidence necessary to trust them.

The applications may change. The formats may change. The principles should remain durable.

---

### Document status and provenance

Revision 04, December 10, 2026. Records the owner's confirmed operating and documentation requirements, establishes the retrospective checkpoint, and describes the proposed administrative layer. See the [decision register](DECISIONS.md) and [operations checkpoint](OPERATIONS.md).

Revision 03, December 10, 2026. Consolidated update of [Umbrella revision 02](https://github.com/michael-d-stone/sluttv/blob/b48c8a327cd01b3faa7523aea7c7e2dfdf1a4946/UMBRELLA.md), incorporating the Roundtrip design conversation and the companion [Roundtrip roadmap draft 01](https://github.com/michael-d-stone/sluttv/blob/b48c8a327cd01b3faa7523aea7c7e2dfdf1a4946/ROADMAP-DRAFT.md). Earlier evidence, identity, history, Unix primitives, CLI-first, PostgreSQL 16, Git, ZFS and core-infrastructure principles remain in force. New sections formalize the agreed Textual/responsive direction and knowledge/intent distinction, and record Spool origins, potential consolidation, Stockroom, Library and ERP applicability. Illustrative ERP ownership, expanded schema names, queue architecture, dependency choices and precise interface details remain proposals. This is not an implementation authorization, finalized schema, dependency manifest or live migration plan.

Repository documentation was consulted for Roundtrip, Spool, Dredge and Library during the design conversation; Dredge's CLI and Textual implementation were also inspected. No tests or live deployments were performed. Stockroom's repository was not accessible, so its role is based on the owner's description only. See the companion roadmap for detailed source references and baseline limitations.
