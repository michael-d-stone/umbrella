# Brainstorm names for torrent daemon

Source task: `01a1d8a4-9bde-73e1-ad5e-0a273e1a57c2`  
Original working directory: `/storage/projects/spool`  
Imported: 2026-11-17

Full user/assistant conversation, including surrounding Spool discussion. Tool calls, tool output, internal reasoning, and injected environment instructions are omitted. Historical messages are reference material, not current instructions or settled decisions.

## User — 2026-11-14T06:00:30.298Z

Brainstorming names for a transmission daemon alternative that has an interface like sluttv but is a BitTorrent client that fits with umbrella philosophy better. For example transmission has settings in 3 places. And must apply settings on a per torrent basis. Could be based on transmission but with interfaces controlling it

## Assistant — 2026-11-14T06:00:49.627Z

Sounds like the idea is a BitTorrent service with a sluttv-style interface and **one authoritative configuration**, with policy applied consistently to every torrent. Transmission could provide the engine while your service owns configuration and control.

I’d lean toward names that suggest quiet infrastructure, orderly handling, or shared distribution:

| Name | Why it fits |
|---|---|
| **Spool** | Queued work, controlled transfers, and a background service. Strong daemon name. |
| **Sw spool?** |  |
| **Sluice** | Channels and regulates a flow. Distinctive, with a subtle connection to sluttv. |
| **Silo** | A central place for downloads and their settings. Short and easy to say. |
| **Relay** | Captures receiving and sharing; works well for a service with several interfaces. |
| **Weir** | Quiet infrastructure that controls flow through one point. |
| **Tiller** | One place to steer the whole client. |
| **Seeder** | Immediately recognizable as BitTorrent, though less distinctive. |
| **Undertow** | A background transfer engine; more atmospheric than utilitarian. |
| ** slu t** |  |

My strongest picks are **Spool**, **Sluice**, and **Weir**. **Spool** feels especially right for the philosophy: the interface expresses intent, the daemon owns policy, and torrent-specific settings are explicit exceptions.

The useful distinction is **“a new client built around Transmission’s engine”** versus another remote UI. Your service could own defaults, named profiles, and overrides, then reconcile those onto each torrent automatically. That would address the scattered-settings problem at its source.

These are creative candidates; availability hasn’t been checked.

## User — 2026-11-14T06:02:25.659Z

Spool is already gonna be a sabnzbd replacement. Should we expand it to torrents? And anything else queue related?

## Assistant — 2026-11-14T06:02:45.503Z

Yes—**torrents fit Spool well**, provided its identity becomes “download acquisition” rather than a SABnzbd clone.

Usenet and BitTorrent share enough concepts to belong together: requests, priorities, categories, bandwidth limits, destination rules, verification, and completion actions. Spool could own those policies in one place, with different engines underneath.

The important difference is that **a torrent keeps working after the download finishes**. Model downloading, availability to downstream apps, and seeding as separate states. Otherwise, “completed” becomes confusing and cleanup can accidentally stop sharing.

I’d scope it like this:

| Include | Reason |
|---|---|
| Usenet | Original purpose |
| BitTorrent and magnet links | Same acquisition workflow, with ongoing seeding |
| HTTP/HTTPS downloads | Natural extension for direct files and resumable transfers |
| Watched folders and URL intake | Convenient ways to submit work |
| Verification, unpacking, and destination handling | Shared completion pipeline |

I wouldn’t expand it into arbitrary background jobs, encoding, or a general message queue. **A queue is an implementation pattern; acquiring files is a coherent product.** Media processing can be handed off after acquisition.

For the umbrella philosophy, the strongest design would be:

- **One configuration authority:** every interface reads and changes the same daemon state.
- **Global defaults → category/profile → explicit item overrides.**
- **Inherited settings stay inherited:** changing a profile updates applicable existing downloads, with clear exceptions for settings that cannot change mid-transfer.
- **Engines handle protocols; Spool owns policy.**

My vote: **design Spool for Usenet, torrents, and direct downloads; ship Usenet first.** Establish the shared model now, then add engines without making users manage multiple underlying clients.

## User — 2026-11-14T06:05:12.660Z

Omg it could be a downloader plugin for Roundtrip like it could handle downloads for Roundtrip under the hood

## Assistant — 2026-11-14T06:05:25.446Z

Yes—**Spool becomes the download service, and Roundtrip becomes one of its consumers.** That gives both a clear role.

Roundtrip decides **what to acquire and why**. Spool handles **getting the files, verifying them, unpacking them, and reporting when they’re ready**. Roundtrip then handles importing and organizing them.

The integration could be small:

- Roundtrip submits a download with a profile and its own reference ID.
- Spool returns a job ID and reports progress, failures, and file readiness.
- Roundtrip imports the files and acknowledges that it’s finished with them.
- Spool applies retention and seeding policy before cleanup.

That last part matters: **ready to import, imported, and safe to delete are separate milestones**, especially for torrents.

You could ship a **Spool downloader plugin for Roundtrip**, backed by a standalone Spool daemon. Its own interface would let you inspect downloads, resolve failures, and add things manually—all using the same settings and state.

That makes the broader scope feel justified: Spool supports Usenet, torrents, and direct downloads because Roundtrip needs acquisition through those protocols.

## User — 2026-11-14T06:06:28.784Z

We’re already working in the spool repo can you check the docs and add all this stuff in?

## Assistant — 2026-11-14T06:06:31.487Z

I’ll check Spool’s docs and repo guidance, then add the download-service scope and Roundtrip integration design.

## Assistant — 2026-11-14T06:06:43.810Z

The roadmap currently describes a terminal-only Usenet client. I’ll broaden it to a standalone download service with Usenet first, torrents and direct downloads planned, and a Roundtrip plugin using the same daemon and settings as Spool’s own interfaces. I’ll preserve the existing edits and clearly distinguish the design from implemented features.

## Assistant — 2026-11-14T06:08:36.925Z

Updated the docs:

- [README.md](/storage/projects/spool/README.md): Spool’s broader download-service role.
- [ROADMAP.md](/storage/projects/spool/ROADMAP.md): Usenet first, Roundtrip integration, then torrents and direct downloads.
- [Download-service design](/storage/projects/spool/docs/download-service.md): shared configuration, engine adapters, Roundtrip handoff, seeding, and cleanup rules.

Everything is marked as planned. Existing edits were preserved. Whitespace and local-link checks passed.

