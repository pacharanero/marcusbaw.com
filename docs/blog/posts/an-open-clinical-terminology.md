---
date: 2019-03-08
slug: an-open-clinical-terminology
description: "SNOMED CT is proprietary and hard for clinicians to use. Could modern tooling build a free, open clinical terminology instead? The 2019 essay that led to oct."
tags:
  - interoperability
  - open-source
ohh_topic: 2012
---

# An Open Clinical Terminology?

As far as I understand it, SNOMED CT is the "only terminological game in town". Yet it is proprietary and only available under licence, which I think is against the most fundamental principles of medicine. We need something open, permissively licensed and, crucially, *simple*, so that clinicians can use and understand it.
{ .standfirst }

<!-- more -->

I explain what I mean, at greater length and more rantily, in [Open Source Is The Only Way For Medicine](open-source-is-the-only-way-for-medicine.md). What I want is an open clinical terminology that can "guide and teach" as you use it, to paraphrase the inestimable [Larry Weed](https://www.youtube.com/watch?v=qMsPXSMTpFI).

So I started a discussion on Open Health Hub about how you could use modern tooling and development practice to build a completely free, open clinical terminology. First, what do we understand by a clinical terminology? And then, how would you design a new one to avoid the problems that existing terminologies end up with?

<figure class="term-contrast">
  <div class="term-contrast__pair">
    <p class="term-contrast__code"><span class="term-contrast__label">Stored as</span> <code>22298006</code></p>
    <p class="term-contrast__words"><span class="term-contrast__label">Means</span> myocardial infarction</p>
  </div>
  <figcaption>One SNOMED CT concept. Storage is no longer scarce, so why keep the number and not the words?</figcaption>
</figure>

## Problems to design out

<div class="point-list" markdown>

- **Clinician-unfriendliness.** As a terminology matures it seems to become steadily more terminologically perfect, yet steadily *less usable for its primary purpose* by everyday clinicians. This is the main issue to address. Most general clinicians don't understand the differences between similar-sounding concepts from different parts of SNOMED's hierarchy. Older, simpler coding systems such as Read were smaller and less expressive, but much easier for clinicians to understand. Education alone cannot fix this: the terminology itself needs to be fit for its primary purpose.

- **Codes nobody can read.** Data storage has made it unnecessary to save bytes by replacing text with a short code. So why use labels such as SNOMED CT `22298006` for something that could be written as `myocardial infarction`?

- **Changes break queries.** Retiring or redefining codes, and the relationships between them, makes historical queries inconsistent; the only remedy is a "transitive closure table". Can that be designed out?

- **Is it a namespace?** Most clinical terminologies have concepts that act as a namespace. A Read code such as `|Xa18W|Tympanic membrane structure|` creates a unique point of reference that represents that clinical concept in the abstract, just as all language does. Is it enough *just* to define the namespace? That is what clinicians want and need, after all.

- **Is it a hierarchy?** Concepts can relate to each other in several directions (parent and child, association, "feature of" and more). But does that layer need to be *part* of the terminology, or does it just complicate the simplicity of a flat namespace?

- **Is it a language?** Parts of SNOMED CT, such as post-coordination and the way pre-coordinated codes are built, let you compose complex concepts from simpler ones. But it is clumsy, and every implementation is bespoke to the terminology. Could we learn from programming languages how to do composition better? Or should it be ditched as utter madness?

- **Distribution.** Terminology distribution falls far short of how the rest of the tech industry manages dependencies such as software libraries. Instead of downloading enormous TSV files and munging them by hand, I want to manage versions, dependencies and updates with the tools developers already use.

- **Use existing tools, not new jargon.** The tech world already has excellent tools. JSON is the lingua franca of information exchange on the web, so a terminology natively expressed and distributed in JSON would be far easier for developers to get to grips with.

</div>

<figure class="pull-quote">
  <blockquote><p>We need terminologies that don't require 25 years of experience to use.</p></blockquote>
  <figcaption>From my reply to the question of whether this is really a priority</figcaption>
</figure>

## And myriad other questions

- How are other big reference ontologies handled elsewhere in the tech world?
- Is there any way to prevent the inevitable mention of RDF triples and OWL? ;-)
- Could you manage a project like this on GitHub, using open discussion, issues and pull requests for change management?

## What happened next

The thread drew in clinicians, terminologists and developers, including staff from SNOMED International. It also turned out to be the start of a project.

<div class="timeline" markdown>

- <time datetime="2019-04">April 2019</time>
  **A side thread on autocomplete.** A question about coding as you type grew into its own post: [Clinical Autocomplete / Autosuggest - how not to do it](clinical-autocomplete-how-not-to-do-it.md).

- <time datetime="2019-04">April 2019</time>
  **Separate the names from the knowledge.** I suggested splitting a terminology in two. First, a namespace: "a single immutable label that refers to a single immutable concept for ever", like a character set, where the code simply means the concept. Then everything else (hierarchies, ontologies, combinatorial logic) as layers on top, which different groups can build for different uses.

- <time datetime="2025-10">October 2025</time>
  **Back to it.** Six years on, I found the thread again, and with it [a paper](https://pubmed.ncbi.nlm.nih.gov/31397314/) concluding that you probably could bootstrap an open terminology from Wikipedia, though nobody then did. I decided it needs to be done, and started a repository.

- <time datetime="2025-10">October 2025</time>
  **First design decisions.** Identifiers are six characters of Crockford Base32: meaningless, unmistakable for a SNOMED or Read code, and easy to read out over the phone. And it is a clean-room build, with nothing taken from SNOMED.

- <time datetime="2025-12">December 2025</time>
  **A head start.** Clinical Terms Version 3, the successor to the Read codes, is published under the Open Government Licence, so its content can seed the new terminology. Medicine doesn't actually move *that* fast.

- <time datetime="2026-11">November 2026</time>
  **A home.** `oct`, the open clinical terminology, became the first project adopted by the [Open Health Technology Foundation](https://openhealthtechnology.org/). It is at [openterminology.org](https://openterminology.org/), with its code on [GitHub](https://github.com/ohtf/oct).

</div>

<aside class="source-note" markdown>

First posted on Open Health Hub on 8 March 2019. The discussion there runs to 60 posts from 14 people.

[Read the discussion](https://openhealthhub.org/t/an-open-clinical-terminology/2012){ .md-button }

</aside>
