# Umbrella — Applications and Integrations

**Updated:** 2026-11-04

## Priority and scope

**Accepted:** Build for the owner's daily life. The current starting direction is a minimal browser view of files; **SlutTV** and **SlutOS** remain key applications to connect. The [whole-life vision](VISION.md) also includes files, Google Docs and Sheets or FOSS equivalents, receipts, databases, and other information the owner wants to bring together. AI should help find useful connections across the connected sources.

Start with useful integrations while keeping the shared contract small and open to independent developers. The broader scope does not require connecting everything before any part can be useful.

## Small independent tools and storage integrations

The E46 audio-CD burner is an example of a small application that already solves a useful job. It should be able to participate without becoming a large suite or moving its code into Umbrella.

Connections to iCloud, Google Drive/Photos, Dropbox, or FOSS alternatives can bring accumulated material into storage the owner controls. These services expose different kinds of data and do not provide one universal synchronization protocol. Import/copy, ongoing synchronization, backup, metadata preservation, and deletion propagation need explicit choices for each connection. No cloud connector has been selected or implemented here.

Nextcloud could provide capabilities when useful, but its footprint makes it a poor default assumption for the current minimal file-browser direction. Forking Nextcloud or another application is not a requirement for belonging under Umbrella.

## Google Workspace: local files first

**Accepted workflow direction — 2026-11-04; not implemented:** pull selected office files to local disk, search/edit/version them with existing tools, and upload selected changes back to Google when wanted. Prefer occasional import and reviewed publishing to maintaining live read/write integration. Keep source IDs/URLs, import time, and the last imported baseline in Umbrella-owned storage. Check for intervening Google changes before updating an existing remote document; do not silently replace a newer copy.

Use Markdown for suitable prose. For spreadsheets, **XLSX is the first export candidate to test**, with ODS another supported option; retain an editable workbook rather than flattening it to Markdown. CSV exports are limited to one sheet and do not represent an entire workbook. Google lists the [available export formats](https://developers.google.com/workspace/drive/api/guides/ref-export-formats). Test representative files for formulas, formatting, and Google-specific features before trusting a round trip. An export does not capture Google's entire collaboration environment.

Git can retain workbook snapshots and a consistent text extraction of cells/formulas for comparison. The extraction mainly feeds Umbrella and AI; people see useful changes such as “Inventory D42: $20 → $22.” Keep familiar spreadsheet editors, including Google Sheets when useful. Switching to terminal spreadsheet editing or a new office suite is not a requirement. Extraction storage, source linkage, and restoration follow the general [source/representation methodology](DATA-AND-HISTORY.md#8-sources-representations-and-presentation). Manual import/export remains a valid starting point, and no Google API implementation is selected here.

## SlutTV — media domain

SlutTV has replaced StashOS as the media application to connect. Earlier references to StashOS describe the prior direction; the capabilities below remain design context, not verified SlutTV features.

**Working direction:** a media catalog/metadata/discovery/playback application, developed as a clean-sheet, Stashapp-inspired system rather than simply turning existing Stashapp into Umbrella.

Features discussed or in related development work:

- Media inventory, scanning, metadata and tagging.
- Search and discovery (including a single search input returning grouped categories such as **Videos**, **Performers**, and **Movies**).
- Playback, with **mpv** discussed as a preferred playback path.
- Metadata retrieval and a browsing experience designed around the owner's preferences: **no preview images**, with comfortable, controllable typography.
- Presenting analysis and recommendations supplied by SlutOS or other tools. Scene markers and other navigation aids remain possible; they do not imply preview images.

**Important distinction:** these are not all shipped features. The prior audio analysis implementation exists separately; integration choices, feature order, and how mpv works with a browser UI remain open.

### Whisparr

Whisparr is a specialized external tool whose functionality might be connected or forked. The aspiration to avoid fragile dependency on Whisparr was discussed; the connector-vs.-fork strategy is **open**. Do not equate Whisparr with Umbrella itself.

## SlutOS — data collection, analysis, and recommendations

**Clarified direction:** SlutOS collects and derives data, including **DRC**, **LUFS** measurements, **video embeddings**, **eye-contact detection**, and **recommendation engines**. The exact DRC workflow and its relationship to measurement or processing remain to be specified. It can expose results for SlutTV and other tools without owning the media browsing interface or duplicating the catalog schema.

Related analysis discussed earlier includes video similarity and perceptual hashes, duplicate/related-item discovery, FFmpeg processing, audio-stream discovery, and EBU R128 analysis. The prior audio analyzer exists separately; integration and execution details remain open.

Earlier notes also described observations, experiences, and personal-improvement workflows. Preserve that context, but do not let it replace the concrete analysis scope clarified by the owner. The full boundary between these capabilities remains open.

- Source facts, user observations, software measurements, and model inference remain distinguishable. Preserve the method/version and analyzed item for reproducible results.
- AI relationship-finding and practical suggestions are part of the intended Umbrella experience. Which work belongs to SlutOS versus other components remains open.
- User control, provenance, and explicit access boundaries are fundamental.
- Data may eventually include calendar events, receipts, and other non-media records; do not make the first release depend on integrating every such source.

**Open:** exact SlutTV/SlutOS ownership boundaries, cross-app permissions, export and query mechanisms, and AI workflows.

## Etsy listing changes — local and remote history

**Accepted direction — 2026-11-04; not implemented:** keep local history both for changes requested through Umbrella and for changes observed when reading Etsy again.

Etsy remains authoritative for its live listings. Umbrella deliberately saves timestamped observations and action records locally; fetching an API response alone does not preserve history. Keep listing, variation/offering identifiers, currency, and observation time with the relevant values.

- **Umbrella to Etsy:** preserve the observed baseline, intended change, request outcome, and subsequent read-back. Keep drafts, pending actions, confirmed results, failures, and uncertain outcomes distinguishable.
- **Etsy to Umbrella:** compare a fresh API observation with the previous saved observation and preserve meaningful differences in local Git history. A first fetch establishes a baseline; unchanged fetches need not create commits. Refreshing a local observation must not trigger a write back to Etsy.
- **Explain the evidence:** an observed difference means the value changed between observations. It does not establish who changed it, its exact time, or any intermediate changes. A confirmed read-back records what Etsy reported, not proof that no concurrent change occurred.
- **Handle overlap:** compare current remote values with the baseline before applying a local edit. Surface conflicting edits instead of silently overwriting them. A fresh read alone cannot guarantee an atomic remote update; concurrency protection and API capabilities still need design.
- **Restore deliberately:** restoring local history does not change the live listing. Applying a historical price to Etsy is a new explicit action against current remote state.
- **Recover honestly:** a timeout may leave the remote outcome unknown. Reconcile before retrying, and avoid duplicate history or feedback loops between outgoing actions and later observations.

For example, history might say “Requested $20 → $22 through Umbrella; Etsy subsequently reported $22,” or “Etsy now reports $24; our previous observation was $22.” The latter is an observation, not an invented user transaction.

The [journal specification](docs/specifications/journal.md) still governs protocol review before PostgreSQL–Git synchronization. Polling/event support, refresh frequency, field scope, normalization, action identifiers, conflict handling, and recovery are not specified by this decision. The existing Etsy helper should remain independently useful.

## Identifying old scans

**Accepted direction — 2026-11-04; not implemented:** a small independent analysis tool inspects a selected folder, extracts text, and suggests what the scans contain. Umbrella connects the results to file identities, corrections, relationships, and the shared search interface. This capability need not become another large application or be assigned to SlutOS merely because it performs analysis.

Tesseract is the starting OCR candidate for printed text; OCRmyPDF is an option for creating searchable PDF derivatives. OCR reads text, while classification and relationship-finding are separate steps. The [scan-identification workflow](DATA-AND-HISTORY.md#scan-identification-workflow) owns the details, and the [roadmap](ROADMAP.md#planned-identify-old-scans) tracks implementation.

## Other apps and developers

Umbrella should also allow future applications and tools—including existing Etsy work—to choose whether to share identities, relationships, and history. Each app need not adopt Umbrella's internal database or rewrite its domain model.

A future external developer should be able to say, in effect, “these are the identities/types I expose and these are the Umbrella capabilities I elect to use,” without requiring a special core change.

## AI assistance and the deferred workbench

Automatic relationship-finding and useful suggestions are central to the vision; their implementation and ordering remain open. The previously deferred all-purpose interactive AI workbench is a separate idea and is not a prerequisite for providing that help.
