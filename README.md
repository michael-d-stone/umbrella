# Umbrella

**Your whole life, under one umbrella.**

Umbrella is a place for everything that makes up your life: SlutOS, SlutTV, files, documents, spreadsheets, receipts, databases, and whatever else you want to keep. You should be able to find your stuff, see how it connects, and get useful help from it without having to keep all those connections in your head.

AI should help it notice things automatically. A repeated purchase might reveal a small saving. A familiar editing task might have a faster way to do it. Something in your media library might fit a preference you have described.

The goal is to make daily life easier and help you improve in ways that matter to you. Keep the original information, give Umbrella and AI consistent representations to work with, and show people useful results through familiar interfaces.

## The starting point

A simple browser view of ordinary files and folders, like a plain download-mirror directory listing, using **JetBrains Mono**. Keep the footprint low and the connection to the filesystem direct. Files can stay on local disks, NFS/SMB shares, or supported connected services; Umbrella keeps its metadata in its own storage instead of scattering .Umbrella folders through yours. Add upload, editing, history, and restore in small steps. Indexing and AI can help make sense of fifteen years of material scattered across different places.

Open one private address over a VPN. Git can provide history behind ordinary actions such as Save and Restore. A [loopback preview](poc/README.md#read-only-file-browser) supports browsing and downloads from selected roots. See [the interface and hosting plan](UI-AND-DEPLOYMENT.md) for the private HTTPS deployment.

## What using it should feel like

“I want my life to feel contained.”

A screen opposite you that holds whatever you want it to hold: something you are working on, something you want to remember, or something you want help with. It should be a place to return to that offers a sense of support and co-regulation as you go about your day.

You decide what belongs there and what it can do with your information.

## Keep your information when your tools change

The original seed was a JDE-to-SAP migration that still left people dependent on JDE. Information and its history should outlive the software that created them. Umbrella applies that idea to running your own life; the [vision](VISION.md) connects that origin to the wider ambition.

## Simple to live with, simple to run

**We simplify. We get things done.** Use dependable software at the lowest practical level and add only what makes the job easier. Linux makes an NFS share available as files; Umbrella can use those files without knowing the network protocol. Git keeps history. Markdown keeps suitable documents editable and portable. JetBrains Mono, sized for the viewing distance, keeps the interface readable from the couch.

Use familiar tools, including a terminal, wherever they already work well. For Google office documents, prefer explicit downloads, local work and history, and occasional reviewed uploads over an always-running two-way integration. Preserve each file in a format suited to its content; spreadsheets need more than Markdown.

The direction is self-hosted and FOSS-first, with open standards, replaceable parts, and upgrades under your control. People should benefit from these components without needing to learn or manage each one. Every addition must justify the work it saves.

## How the apps fit

SlutTV and SlutOS are key applications to connect: SlutTV provides the media experience, while SlutOS collects and analyzes data. Files, Google Docs and Sheets or FOSS equivalents, receipts, databases, and other tools belong in the wider vision too. Applications can keep their own storage and work on their own while contributing to one connected experience. A small shared technical core supports that experience.

## What exists today

This repository contains design documents, a read-only file preview, and an experiment that finds application declarations. Roundtrip hosts the PostgreSQL evidence pilot. See the [roadmap](ROADMAP.md) for release status and remaining acceptance checks.

To try the experiment, see [the discovery README](poc/README.md). No third-party packages or database are needed.

## Read more

- [Engineering philosophy](UMBRELLA.md) records Umbrella's governing principles and definition of done.
- [Operations checkpoint](OPERATIONS.md) summarizes the inventory, verification, and recovery work.
- [Vision](VISION.md): what Umbrella is for and the experience it should create.
- [One thing, many contexts](docs/specifications/one-thing-many-contexts.md): enter information once, use it across your life; the Venn canopy concept.
- [Applications](APPLICATIONS.md): SlutTV, SlutOS, and the things to connect.
- [UI and deployment](UI-AND-DEPLOYMENT.md): the screen and how to run it.
- [Architecture](ARCHITECTURE.md) and [data and history](DATA-AND-HISTORY.md): how the foundation could support it.
- [Roadmap](ROADMAP.md): practical next steps, including encrypted ZFS backups to B2.
- [Decisions](DECISIONS.md) and [open questions](OPEN-QUESTIONS.md): what is settled and what still needs work.
- [Contributing](CONTRIBUTING.md): development checks and license policy.

License selection is pending; all rights are reserved until a license is selected. FOSS-first describes the intended direction.
