# Umbrella handoff from the November 16 Spool conversation

Historical assistant-written handoff, copied verbatim below. This summarizes the discussion; proposals remain proposals. See the full transcript for corrections and context.

Paste this into the Umbrella conversation:

---

We began discussing Spool and Roundtrip, but realized the central architectural question belongs to **Umbrella: how it discovers information and activity across arbitrary software, preserves useful history, connects observations, and learns collectively.**

**Scope and intent**

- Design Umbrella so it can work with anything, without requiring every application to be rewritten, advertise a module, use Umbrella’s database, or surrender its standalone operation.
- Prefer shared discovery, format recognition, readers, comparison, identity, and history. Add application-specific mappings where needed.
- Umbrella can own what it learns without owning what it observes.
- Don’t let storage mechanisms or application boundaries prematurely define what Umbrella can understand.

**Context from Spool and Roundtrip**

- Roundtrip is a complete media website archiver: authenticate → crawl files/links → catalog in a database → download → mark outcomes → verify against server hashes where available.
- Spool’s scope remains open. Download engines could be existing applications, libraries, or custom machinery. **No engine implementation decision was made.**
- SABnzbd already performs the NZB pipeline, analogous to FFmpeg handling underlying machinery.
- Umbrella should be able to observe software whether it runs through Spool or independently. We stopped deliberating over Spool to examine Umbrella’s architecture.

**Documentation review**

Reviewed Umbrella’s committed documentation through `8e91b88`, including vision, architecture, decisions, open questions, data/history, module and identity requirements, journal requirements, and roadmap.

Findings:

- Broad interoperability, independent applications, stable identities, relationships, provenance, optional sharing, preservation across application replacement, and AI relationship-finding are established goals.
- Preservation and recovery are documented more thoroughly than observation and collective learning.
- Most actual integration protocols remain unresolved.
- The implemented discovery experiment only reads application declarations. It does not observe activity, exchange records, authorize access, or persist history.
- The journal was already called an architectural requirement in the first commit, `f299be9`. That proves documentary history, **not how thoroughly the owner discussed or approved its design**.
- The journal protocol is not designed or implemented. It currently means durable coordination of database changes, preserved contents, and Git history—not a designed general-purpose activity or learning system.

Important uncovered design areas:

1. Observation beyond filesystem changes: APIs, logs, database records, application events, transient activity.
2. How observations express source, time, affected identities, evidence, and uncertainty.
3. Correlation, duplication, ordering, causality, and contradictions across sources.
4. Accumulated understanding: interpretations, corrections, reprocessing, and learning.
5. Different depths of integration and honest reporting of what Umbrella can know.
6. Which changes deserve identifiable revisions versus observations, progress records, or broader recovery capture.
7. Identity reconciliation, relationship semantics, permissions, and offline/restart reconciliation.

**Documentation changes committed**

Four pre-existing uncommitted documentation changes were reviewed and committed at the owner’s request:

`d3e0f5e — docs: prioritize shared discovery and reading`

Files:

- `ARCHITECTURE.md`: “Shared discovery and reading first”; discover information without requiring application identification or declarations; source authority stays separate from Umbrella’s knowledge.
- `DECISIONS.md`: adds U-042 recording that priority.
- `docs/specifications/modules.md`: shared observation/read/compare approach; recognizing SQLite doesn’t establish what its tables mean; consistent reads and schema mappings remain necessary.
- `docs/specifications/one-thing-many-contexts.md`: calendar example, from discovering files to understanding appointments and connecting related information.

Whitespace checks passed; working tree was clean immediately after the commit. No implementation changes were made.

**Current discussion: what constitutes a revision?**

The owner raised `/home`, `/etc`, permissions, and editing a photo in an ordinary editor. Umbrella should notice the saved change and preserve it so it can be reverted.

Points discussed, still design exploration rather than settled protocol:

- A filesystem notification prompts investigation; it does not establish a completed save, author, intent, or meaningful revision.
- Umbrella needs to recognize object continuity even when an editor replaces a file during saving.
- Preserving a photo version does not require knowing the exact editing operations. “Observed a new version” can be honest and useful; “cropped and changed exposure” needs additional evidence.
- A baseline must exist before overwriting if the previous contents are to be recovered.
- Observation, preservation, and restoration require separate permissions. Reading selected `/etc` files does not imply permission to restore them.
- We began reasoning from **what would not ordinarily be a revision**:
  - Changing `/proc` values.
  - Reads or availability changes at `/dev/sr0`.
  - Sockets, pipes, locks, PID files.
  - Intermediate writes and temporary files during saving.
  - Rebuildable caches, thumbnails, and indexes.
  - Duplicate notifications or access-time changes without changed content.
- These exclusions are examples, not a finalized policy. Some activity, such as disc insertion, can be a meaningful observation without being a restorable revision.
- Database file changes require interpretation: they might represent an appointment edit, cache maintenance, or download progress.

**Critical owner correction: keep all storage layers in view**

Do not equate every revision or meaningful event with a Git commit. Git has a limited, realistic scope because Umbrella also uses:

| Component | Intended responsibility |
|---|---|
| Umbrella database / PostgreSQL | Queryable identities, observations, relationships, interpretations, and current shared state |
| Durable journal | Tracks unfinished preservation/history work and completion for recovery |
| Git | Suitable text history and logical revision records/references |
| Borg | Preserved contents, especially binary revisions |
| ZFS snapshots | Dataset recovery points and coordinated checkpoints |

An edited photo could have contents preserved in Borg, version/identity information in the database, a logical reference in Git where appropriate, and preservation coordinated through the journal. ZFS supplies a broader recovery layer. **Exact coordination remains unresolved.**

The committed docs currently require one meaningful saved action per logical Git commit. How that applies to frequent observations, progress, measurements, and inferred relationships still needs examination; the owner emphasized Git’s limited practical role.

The current useful distinction is:

- What should Umbrella **observe**?
- What contents should it **preserve**?
- What deserves an **identifiable place in history**?

A change may be captured by a snapshot without being a separately described revision. An observation may belong in the database without being a restorable file version.

**Continue from here**

Work in `/storage/projects/umbrella`, read its current instructions and working-tree state, and continue designing these distinctions against the existing docs. Treat discussion proposals as proposals, preserve application independence, and avoid assuming that Git or the journal is the universal destination for all activity.

The owner’s message “there isn’t anywhere to do that” was sent to the wrong window and explicitly withdrawn; do not treat it as a requirement or architectural conclusion.

---
