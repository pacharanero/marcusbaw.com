---
date: 2026-06-20
slug: build-your-own-ai-assisted-personal-health-record
description: "An experiment in organising medical letters and test results into a searchable personal record using Markdown and an LLM."
tags:
  - health-data
ohh_topic: 3006
---

# Build your own AI-assisted personal health record

A write-up of something I've been doing for a few months as a bit of an experiment.

> **The idea**: collect every scrap of your own medical record into one folder on your computer, then let an LLM read, organise, and find patterns in it.

<!-- more -->

<aside class="source-note" markdown>

**Privacy note:** This excerpt describes a June 2026 experiment. Claude Code can send file contents to a remote service even when the files are stored locally and model training is switched off. Try the workflow with fictional records first. Check any summary against the originals before relying on it.

</aside>

## The workflow

1. **Collect all your medical data**. Drag in PDFs of hospital letters, discharge summaries, clinic letters, blood results, scan reports, optician prescriptions, vaccination/COVID records, occupational-health and pre-employment serology certs. Screenshots and photos of paper letters are fine too.

2. **Ask Claude to organise it.** It will read the PDFs, extract the facts, and write plain Markdown files you can read in any editor forever. A first prompt of anything like this will work:

    ```txt
    Read every file in this folder.
    Transcribe each PDF letter into a structured Markdown file next to the original.
    Don't delete anything.
    Then build me a current problem list, medication list, and a chronological blood-results table
    ```

3. **You decide the rules!** You can go for a completely chronological record - or a Problem Oriented Record, or some hybrid approach. You can have any kinds of summary documents you want - medication lists

4. **Mine for insight.** Now the record is structured, ask questions across it: *"Plot my blood pressure trend"*, *"What immunity is actually documented vs inferred?"*, *"Which results have drifted over ten years?"*, *"What's missing that I should chase?"* This is where it stops being a filing cabinet and becomes a tool.

## Hints and tips

- **Keep originals.** The LLM writes a structured copy *alongside* each source PDF, never *instead* of it. Every derived fact stays traceable to its source.

- **Beware complex clinical calculators.** Simple scoring tools (eg BMI) will likely be accurate. However for more complex ones, (eg QRISK2-3) I would **not** trust that the LLM has the ability to calculate it accurately. Web-based calculators *might* be something it can use via the Browser Extension. (This highlights the need for a suite of fast, LLM-friendly command-line clinical calculators, which I am working on [[1]](https://github.com/gitehr/tools) [[2]](https://github.com/rcpch/clinical-calculators))

## Things to try

* Ask for a condensed list of the most important key medical facts about you - the 'In Case Of Emergency'  wallet summary - and see how well it does.
* Ask it to ask **you** questions to fill in any gaps or inconsistencies that it considers to be present.
* Ask it for recommendations for things that need to be addressed at your next few GP consultations!

I've been surprised by how easy it's been to accrue the basics of a comprehensive record, and actually what you start to realise is that even in this very rudimentary form, it's still **more comprehensive than anyone else's** medical record about you! Even your GP probably doesn't have as complete a record, and they absolutely *certainly* don't have it all at their fingertips, easy to browse, read, and search. AVTs? waste of a decent LLM.

## What happened next

<div class="timeline-sections" markdown>

### 25 June 2026

> Some really great ideas and yes, local models make this even better from a privacy POV.

</div>

<aside class="source-note" markdown>

First posted on Open Health Hub on 20 June 2026. The full post and replies are in the original thread.

[Read the discussion](https://openhealthhub.org/t/build-your-own-ai-assisted-personal-health-record/3006){ .md-button }

</aside>
