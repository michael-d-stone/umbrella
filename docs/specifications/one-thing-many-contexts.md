# One thing, many contexts

**Owner discussion — 2026-11-06.** This note records the product direction and visual concept developed in conversation. It describes intended benefits, not implemented capabilities or a new technical protocol. Reader selection, data schemas, and a finished logo remain open.

## Why Umbrella is relevant

You should not have to choose which part of your life a piece of information belongs to.

A furnace service receipt can be a purchase, a maintenance event, a warranty document, a contractor interaction, a potential tax record, and part of your house's history. You put it in once. Umbrella helps make those overlapping contexts useful without asking you to enter the same information in six applications.

**One thing. Six contexts. You filed it once.**

Those are possible uses, not facts that every receipt establishes. A receipt may supply a service date and amount without establishing warranty coverage, tax eligibility, or when maintenance is next due. Umbrella should show what the source supports, preserve uncertainty, and ask for clarification where needed.

The owner's expression of the purpose was:

> You put it in once it keeps your shit under the umbrella.

A concise explanatory line developed from the discussion:

> Put it where it makes sense to you. Umbrella connects where else it matters.

This is the benefit to explain first. Storage formats, extraction, identities, and adapters support that benefit; they should not crowd it out.

## However it arrives, use what it tells us

The same useful information might arrive through a handwritten note, a Markdown file, a spreadsheet, a PDF service receipt read with OCR, or an existing application record. These are examples, not five mandatory input channels or a fixed count of supported formats.

For example:

1. You add a scanned furnace service receipt.
2. Umbrella extracts candidate details and helps connect it to the furnace and contractor.
3. The supported information becomes useful in maintenance history, spending views, document search, and other relevant contexts.
4. If the source and your preferences support a next maintenance date, Umbrella can suggest a reminder.

You should not have to turn the receipt into Markdown first. Nor should you have to decide every future use before saving it.

The aspiration is that information entered through one supported route can participate in the useful capabilities available through other routes. That does not mean every format contains the same detail, that every conversion is lossless, or that all actions happen automatically. Connections must respect access choices; publishing, changing external records, and other consequential actions retain their own authorization requirements.

A correction should improve the connected understanding rather than require correcting the same fact independently in every view. How that works across authoritative sources and independent applications remains a design question.

## The big Venn diagram

The owner connected the idea to a **big Venn diagram**: files, spending, maintenance, books, projects, and other parts of life overlap. One item can occupy several intersections at once.

The furnace receipt illustrates six overlapping contexts:

- Spending: what was paid, when, and to whom.
- Maintenance: what work was performed on which equipment.
- Warranty: evidence that may help with a claim or service requirement.
- Contractors: the relationship and history with the service provider.
- Taxes: a document that may be relevant to a later review.
- Home history: what happened to the property over time.

These are contexts for one source, not instructions to create six independent copies. They also need not become six separate modules or services.

### The Venn diagram is the top of the umbrella

**Visual concept proposed by the owner:** overlapping circles form the umbrella's canopy. The parts of your life overlap, and together they make the umbrella.

The mark could explain the product: many contexts, connected under one umbrella. Explore a readable silhouette with overlapping regions; six contexts are an illustrative starting point, not a required circle count or a mathematically complete six-set Venn diagram. The logo should not require people to understand the data model.

This is a concept to retain and explore, not an approved finished design. No logo asset was created in this discussion.

## Start with what the person can do

The conversation repeatedly expanded from a small practical need into architecture. The owner's correction was that architecture can crowd out what Umbrella actually does.

Lead with outcomes:

- Save a service receipt and find it again when the furnace needs attention.
- Write a project note and see its outstanding tasks together with other work.
- Keep a spreadsheet and understand meaningful changes without manually comparing whole files.
- Open a book where it already lives and continue reading.

Explain the supporting technology when it helps someone understand or assess those outcomes. A person should not need to learn metadata conventions or manage an ERP schema to benefit.

The earlier ERP origin remains relevant: a maintenance event can be the same meaningful record whether encountered through a document, a form, a table, or an imported system. The information and its meaning should survive a change of interface. This does not select one universal record format or claim that arbitrary documents can already be round-tripped through every application.

## Markdown is useful, not an entrance requirement

Markdown can hold readable notes, tasks, recipes, journals, project descriptions, and links to original documents. Small tools could provide search, reminders, timelines, and alternate views around that text. Metadata and ordinary Markdown conventions may be sufficient for many jobs; inventing syntax is not the product goal.

The broader goal is to make more complicated software optional where ordinary files and dependable tools can do the useful work. Choose formats that preserve the content: CSV can suit a simple table, while a workbook may need its formulas, multiple sheets, and original file. Markdown should not have to imitate a full spreadsheet.

The existing [office-file workflow](../../APPLICATIONS.md#google-workspace-local-files-first) and [source/representation methodology](../../DATA-AND-HISTORY.md#8-sources-representations-and-presentation) already distinguish preserved sources, useful text or structured extractions, and familiar editing interfaces. This discussion explains the benefit of connecting those representations across contexts. It does not replace those preservation requirements.

## Tool preferences belong to the person

The conversation started with EPUB and PDF reading. Calibre's managed library and application footprint felt heavier than the owner's desired experience in i3: something as simple as xpdf, opening an ordinary file directly.

A possible ebook capability should start with **open, read, resume**. Keep books where they are, avoid mandatory library import, and evaluate existing readers before building a rendering engine. Search, bookmarks, and comfortable reading controls can follow the useful scope. No reader or integration has been selected or implemented here.

That raised a larger question: how does Umbrella accommodate someone who prefers Nano when another person prefers Vim?

The owner's preferred framing was:

> Or hey I use…but you do whatever

Umbrella can recommend a tool and explain why. It should honor user preferences and existing file associations where practical, and allow tools to remain independently useful. A default must be replaceable. Supporting that choice does not require maintaining a deep integration with every application.

Umbrella retains its commitments to user control, portable information, simplicity, and a FOSS-first direction. Within those commitments, a person's taste in editors or readers should not determine whether they can participate.

For the owner, Google apps and Markdown are current everyday tools. Earlier discussion also established local spreadsheet exports and text extraction for history and analysis. Both belong in the picture: familiar tools for working, portable sources and representations for keeping information useful.

## Calendar discovery: from files to records

**Owner clarification — 2026-11-15; illustrative, not implemented.** Choose a calendar for how well it serves you. Umbrella should invest in reusable ways to understand its accessible information, rather than requiring a bespoke connection to each calendar application.

For a calendar storing ordinary calendar files, a scan or filesystem change can lead to recognizing calendar data and reading events with an existing parser. Umbrella can discover that information before knowing which application created it.

For a calendar using SQLite, the progression has another layer:

| Observation | Supported next step |
| --- | --- |
| A file appeared or changed | Inspect it through an authorized, consistent read. |
| It is a SQLite database | Use an existing reader to inspect its structure. |
| Tables and columns are available | Apply supported schema knowledge, if available. |
| Records are understood as appointments | Extract source identities and event information. |
| A comparison shows an appointment changed | Update Umbrella's observation and related understanding. |

Recognizing SQLite alone does not explain what its records mean. A file change does not reveal which appointment changed. Unsupported structures remain unknown until a suitable reader or mapping exists; a supported export or API may be simpler than reading private tables.

The appointment remains in its source calendar. Umbrella can connect it to a confirmation email, contractor, furnace, and eventual invoice without requiring another appointment entry for each context. Umbrella keeps the evidence and relationships it learns; editing an appointment remains a separate supported operation. Changing calendar interfaces may leave the source identity intact, while migrating records requires deliberate reconciliation to preserve those connections.

This example clarifies the [shared discovery priority](../../ARCHITECTURE.md#shared-discovery-and-reading-first), not a selected calendar, database schema, or integration protocol.

## Names and language explored

The conversation tried “Information Multiplicity,” “Information completion,” propagation, Tetris filling gaps, and finally the Venn diagram. No formal technological principle name was settled. Do not treat the assistant's earlier naming suggestions as adopted terminology.

The strongest shared explanation was concrete: information put in one way can fill useful gaps elsewhere, and one item can belong to several parts of life at once. The Venn canopy gives that explanation a visual form.

Related notes: [Vision](../../VISION.md), [applications](../../APPLICATIONS.md), and [sources, representations, and presentation](../../DATA-AND-HISTORY.md#8-sources-representations-and-presentation).
