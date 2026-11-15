# Vision

**Make life palatable. Take the power back.**

## Information should outlive the software

The original seed was a workplace migration from JDE to SAP that left people using JDE for things after the move. The owner wanted records and their full history to remain understandable and useful so the old application could actually be retired. Preserving meaning and behavior across systems takes more than copying database rows; a universal record format or translation protocol has not been selected.

That led to a question: if you ran your whole life through an ERP-like system, how would you want it to work? It should adapt when a function is missing, connect everyday information, and let you change tools without losing your history. ERP describes a way of thinking about the personal system, not a commitment to build a commercial ERP product.

## A place for your whole life

Umbrella should bring the things in your life into one place you can understand and use: SlutOS, SlutTV, files, Google Docs and Sheets or FOSS equivalents, receipts, databases, and anything else you want it to hold.

The scope is your whole life. SlutTV and SlutOS are starting points, not the limit of what belongs here. Individual apps can keep their own storage, development, releases, and standalone use while working together through Umbrella.

“I want my life to feel contained.” That is the feeling the project is meant to create.

## One thing can belong in many parts of your life

You should not have to choose which part of your life a piece of information belongs to. A furnace service receipt can help with spending, maintenance, warranty evidence, contractor history, a tax review, and the history of your house. Put it in once; Umbrella helps make those overlapping contexts useful, wherever the evidence supports them.

The information might arrive as a note, a spreadsheet, a scanned PDF, or an existing application record. You should not have to enter it again for each useful view or convert it to Markdown first. Familiar tools remain your choice.

The owner pictured a big Venn diagram, then proposed that its overlapping circles form the umbrella's canopy: the parts of your life connect to make the umbrella. See [one thing, many contexts](docs/specifications/one-thing-many-contexts.md) for the product explanation, examples, tool-choice principle, and visual concept. These are intended capabilities and a design concept, not implemented features.

## Notice connections and make life easier

As information arrives from connected sources, AI should help scan it, identify relationships, and offer useful observations without requiring you to track everything manually. It should help you improve in ways that matter to you.

Examples of the kind of help the owner wants:

- Notice a repeated Photocraft workflow and offer a faster way to do it, perhaps using ImageMagick.
- Recognize recurring cat-litter purchases and suggest a way to save fifty cents.
- Find videos in the media library with substantial eye contact because that is something the owner wants.

These examples describe the intended experience; they do not select integrations, models, or an implementation schedule. AI assistance is central to that experience. Basic access to your information and control over your tools must also remain possible without AI, including headless operation.

## A screen that holds things for you

The owner describes a screen opposite them that provides co-regulation and holds whatever they want it to hold. It should give them somewhere to put their attention, return to what matters, and feel supported while doing things.

This is a purpose for the interface, alongside being readable on a phone, at a desk, or from a couch. The user chooses what the screen holds. The exact interface is still to be designed.

## Useful tools should be allowed to stay useful

The owner's small audio-CD burner produces discs that play well in their E46. It solves a specific job simply and freely, and may need little further change. Umbrella should let people accumulate dependable capabilities like this, connect them where useful, and maintain them without repeatedly replacing whole systems.

A simple filesystem browser is the current starting direction: ordinary files, plain HTML, JetBrains Mono, and small additions for useful actions and history. A large workspace suite is not a prerequisite. Other people should gain a coherent, maintainable environment with meaningful connections between tools, rather than having to assemble and manage each connection themselves.

## Settle into running your own software

Running Umbrella should feel contained too. The owner wants a simple, standardized way to run their tools without cycling through Docker, Rancher, Proxmox, Kubernetes, or another infrastructure project whenever the current approach becomes difficult.

Prefer an understandable, consistent setup with reproducible procedures, supported versions, and upgrades under user control. The owner already works from the couch through a Bash terminal; successful work does not require building a new interface around every tool.

**“We don't complicate with Umbrella. We simplify. We get shit done.”**

Use existing software at the lowest practical level: ordinary Linux file access, Git history, portable documents, and legible typography. Let those components do their jobs quietly. Evaluate additions by the useful work they enable and the ongoing burden they remove. This principle is meant to make Umbrella useful to other people too, without requiring them to become maintainers of every component.

## Keep control of what you bring together

People control their information and what is connected. They should understand what an application exposes, choose what to share and with whom, and be able to keep applications separate. Connecting an application should not require central approval or surrendering its own storage.

Disconnecting should stop future access and preserve standalone use. Already shared copies and historical records still need explicit retention and revocation policies. Observations and AI interpretations must stay distinguishable, so a suggestion does not silently become a fact about the user.

Meaningful saved actions should retain understandable history, including revisions, deletion records, and restoration. Recovery should be understandable and testable. Open standards and replaceable FOSS-first components support long-term control.

## Where this stands

This vision was clarified by the owner on 2026-11-01, including its portability origins and the filesystem-first starting direction. The current repository contains design documents and a local discovery experiment; it does not yet implement these experiences. The [architecture](ARCHITECTURE.md) describes the supporting foundation, and the [open questions](OPEN-QUESTIONS.md) track what still needs to be worked out.
