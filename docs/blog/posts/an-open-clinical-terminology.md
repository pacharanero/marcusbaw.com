---
date: 2019-03-08
slug: an-open-clinical-terminology
description: "SNOMED-CT is proprietary and only available under license, which I think is against the most fundamental principles of medicine. We need something open, permissively-licensed, and - crucially - SIMPLE."
tags:
  - interoperability
  - open-source
ohh_topic: 2012
---

# An Open Clinical Terminology?

As far as I am given to understand right now, SNOMED-CT is the 'only terminological game in town'. Yet it's proprietary and only available under license, which I think is against the most fundamental principles of medicine. (See my blog post [Open Source Is The Only Way For Medicine](open-source-is-the-only-way-for-medicine.md) for a more detailed and ranty explanation of what I mean.) We need something open, permissively-licensed, and - crucially - SIMPLE so that clinicians can use and understand it.
{ .standfirst }

<!-- more -->

An open clinical terminology that can 'guide and teach' as you use it (to paraphrase the inestimable [Larry Weed](https://www.youtube.com/watch?v=qMsPXSMTpFI)).

I started this thread on Open Health Hub to explore in more detail how you could use modern tooling and development paradigms to develop a completely free, open clinical terminology.

<figure class="term-contrast">
  <div class="term-contrast__pair">
    <p class="term-contrast__code"><span class="term-contrast__label">SCT code</span> <code>22298006</code></p>
    <p class="term-contrast__words"><span class="term-contrast__label">Could be written as</span> myocardial infarction</p>
  </div>
</figure>

Initially I kind of want to start a discussion here of what we understand by a clinical terminology. But I'd also like to understand how you might design a new terminology to avoid some of the problems that existing terminologies end up with:

<div class="point-list" markdown>

- **General clinician-unfriendliness of terminology** - as a terminology matures, it seems to become steadily more 'terminologically perfect', yet steadily more **unusable for its primary purpose** by everyday clinicians. This is the main issue we need to address. Most general clinicians don't understand the differences between similar-sounding concepts from different parts of SNOMED's hierarchy, for example. Older, simpler clinical coding systems like Read were smaller and less expressive, but much more understandable by clinicians. Education alone cannot fix this, the actual terminology needs to be fit for its primary purpose.

- **Lack of ready readability/comprehensibility of the 'code'** - now that data storage technology has rendered obsolete the need to reduce the number of bytes being stored by replacing the text with a 4- or 5-byte code, why do we need to use non-human-comprehensible labels such as SCT `22298006` to mean something that could be written as `myocardial infarction`?

- **Changes break queries** - retiring or redefining codes and the relationships between codes over time results in historical queries which are inconsistent, and can only be done using a 'transitive closure table' - can that be designed out?

- **Is it a namespace?** - most clinical terminologies have 'Concepts' and these function as a kind of namespace - for example a Read Code `|Xa18W|Tympanic membrane structure|` creates a unique point of reference that 'means' that atomic clinical concept, and can be used to *represent that clinical concept in the abstract*, just as *all* language is a namespace in this regard. Is it enough **just** to define the namespace? This is what clinicians want and need after all.

- **Is it a hierarchy?** - Concepts may have hierarchical relationships in multiple directions (parent/child, and association/feature_of, and more) but does this layer need necessarily to be **part** of the terminology? Does this layer just complicate the simplicity of a flat namespace?

- **Is it a 'language'?** - elements of terminologies such as SNOMED-CT such as post-coordination and even the way pre-coordinated codes are created allow for 'composition' or complex concepts from more basic ones. But it's clumsy and implementation is very bespoke to the terminology. Could we learn from regular programming languages how to do this compositional work better? Alternatively, should it just be ditched as utter madness?

- **Distribution** - from what I've seen in the world of terminologies, the distribution mechanisms fall way short of what the rest of the tech industry uses to distribute and manage dependencies in other knowledge artefacts such as software libraries. Instead of downloading enormous TSV text files and munging them manually, I want to be able to do something that would make sense in a programming context and enable me to use existing tools to manage versions, dependencies, and updates.

- **Use existing stuff, don't invent weird new jargon** - the tech world has many excellent tools to serve us in our mission - eg JSON is the lingua franca of information exchange across the web, and so a terminology that is **natively expressed** and **distributed in** JSON would be easier to get to grips with for developers.

</div>

<figure class="pull-quote">
  <blockquote><p>We need terminologies that don't require 25 years of experience to use.</p></blockquote>
  <figcaption>From my reply further down the thread, March 2019</figcaption>
</figure>

## And myriad other questions

- How are other similar big reference ontologies **elsewhere in the tech world** handled?
- Is there any way to prevent the inevitable mention of RDF triples and OWL in this thread? ;-)
- Can you manage a project like this on GitHub or similar, using open discussion, Issues, and Pull Requests for change management?

## What happened next

Some of my later replies in the thread.

<div class="timeline" markdown>

- <time datetime="2019-04-10">10 April 2019</time>
  I've got so much to say on this I've started a new thread so as not to hijack this one: [Clinical Autocomplete / Autosuggest - How Not To Do It](clinical-autocomplete-how-not-to-do-it.md).

- <time datetime="2019-04-30">30 April 2019</time>
  Having thought about this a bit more, I think we need to separate the two parts:

  1) **Namespace** - a single immutable label that refers to a single immutable concept for ever. This should be like a character set eg ASCII or UTF-8. The code means the character. That's all.

  2) **Everything else** - the hierarchy, ontology, combinatorial logic etc is added as a further layer or set of layers on top of 1). Doesn't have to be managed by the same people who manage the namespace.

- <time datetime="2025-10-25">25 October 2025</time>
  For various reasons I have been discussing the idea of an open clinical terminology again, and actually found this thread by Kagi-searching 'open clinical terminology' - I had completely forgotten about this thread. I also found [an academic article](https://pubmed.ncbi.nlm.nih.gov/31397314/) which considers the possibility of bootstrapping an open clinical terminology using Wikipedia content. As far as I can see they concluded yes you probably could do it, but then... didn't.

- <time datetime="2025-10-26">26 October 2025</time>
  I think it needs to be done. I'm up for doing it and joining forces with anyone else that wants to do it. I have started a [GitHub repository](https://github.com/ohtf/oct) to put initial work in.

- <time datetime="2025-10-29">29 October 2025</time>
  **Everything from scratch**. We cannot use or even *mention* SNOMED in relation to this project. There has to be an intellectual firewall separating this project from any copyrighted works.

- <time datetime="2025-12-03">3 December 2025</time>
  Just found out that CTV3 is on the Open Government License, which is very permissive. Looks like we can very likely pull the entirety of CTV3 into `oct`, which is a great advantage, even if some of CTV3 is out of date. Medicine doesn't actually move ***that*** fast.

- <time datetime="2026-11-03">3 November 2026</time>
  `oct` is the first of my projects to be adopted by the new [Open Health Technology Foundation](https://openhealthtechnology.org/).

</div>

`oct` is at [openterminology.org](https://openterminology.org/).

<aside class="source-note" markdown>

First posted on Open Health Hub on 8 March 2019. The discussion there runs to 60 posts from 14 people.

[Read the discussion](https://openhealthhub.org/t/an-open-clinical-terminology/2012){ .md-button }

</aside>
