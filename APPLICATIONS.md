# Umbrella — Applications and Integrations

**Updated:** 2026-11-04

## Priority and scope

**Accepted:** Build Umbrella primarily to make the owner's own applications useful. The first two integration targets are **StashOS** and **SlutOS**. In parallel, make the *small* Umbrella contract sufficiently general that independent developers can integrate their apps. Avoid a broad platform implementation or interactive AI workbench now.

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

**Open:** exact StashOS/SlutOS ownership boundaries, cross-app permissions, export and query mechanisms, and AI workflows.

## Other apps and developers

Umbrella should also allow future applications and tools—including existing Etsy work—to choose whether to share identities, relationships, and history. Each app need not adopt Umbrella's internal database or rewrite its domain model.

A future external developer should be able to say, in effect, “these are the identities/types I expose and these are the Umbrella capabilities I elect to use,” without requiring a special core change.

## AI assistance and the deferred workbench

Automatic relationship-finding and useful suggestions are central to the vision; their implementation and ordering remain open. The previously deferred all-purpose interactive AI workbench is a separate idea and is not a prerequisite for providing that help.
