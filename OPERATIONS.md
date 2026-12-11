# Umbrella operations checkpoint

Umbrella's owner must be able to install, operate, inspect, maintain, troubleshoot, and recover the system independently. App-specific instructions live with each app. The shared audit records how those apps fit together on the operating host. See the [engineering philosophy](UMBRELLA.md#operational-sovereignty) and [checkpoint status](ROADMAP.md#operations-and-documentation-checkpoint).

## Inventory and documentation

The December 2026 audit inventoried known Umbrella components, reviewed their normal entry points, and compared source and deployment declarations with the operating environment. It recorded observed installations, shared dependencies, documentation gaps, and follow-up for prototypes and sources that could not be inspected. The owner keeps the detailed inventory and recovery notes in the local audit.

SlutTV, Library, and Roundtrip have app-specific operations and recovery instructions in their respective repositories. Umbrella's own [preview instructions](poc/README.md) cover the read-only browser and discovery experiment.

## Verification and recovery

The audit exercised the Umbrella preview and discovery tests and relevant app fixture suites. It also verified that recovered SQLite copies opened through the corresponding applications and that the Roundtrip PostgreSQL pilot could restore its fixture database together with its evidence files.

The checkpoint stays open until the owner has followed the manuals independently and completed the remaining active-system recovery checks. Local recovery, loss of the host, and independent restore each require their own evidence.

## PostgreSQL readiness

The audit recorded current storage and ownership and prepared an isolated second-domain trial using Library. The trial will check repeatable imports, separate application ownership, read-only shared queries, recovery of the database and evidence together, and rollback. Production database topology remains a separate decision.
