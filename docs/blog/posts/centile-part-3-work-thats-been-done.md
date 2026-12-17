---
date: 2017-05-10
slug: centile-part-3-work-thats-been-done
description: "A curated, and as yet non-exhaustive list of centile software."
tags:
  - growth-charts
  - child-health
  - open-source
ohh_topic: 946
---

# Centile Part 3 - Work That's Been Done

It's about a year since my last article about child health and centile calculations/persistence.
{ .standfirst }

<!-- more -->

<aside class="source-note" markdown>

From the archive, May 2017. This is an excerpt about the projects and integrations available at the time. For the later work, see [RCPCH Digital Growth Charts](../../projects/index.md#rcpch-digital-growth-charts).

</aside>

## Let's solve this problem

In some ways the NHS' IT infrastructure is so fundamentally **broken** that banging on about centiles all the time has seemed almost pointless, given that perspective. I've been busy with various other things, but my attention has been brought back around to centiles because of a chance conversation with Rachel Pryke, another GP who has been working hard on exactly the same problem, who has put me in contact with a number of other clinicians trying to solve this problem. Knowing that there are others trying to fix this serious issue has given me the motivation to pick up where I left off.

## Sharing information

Fundamental to us solving the problem of delivering fit-for-purpose child health monitoring tools to all frontline clinicians involved in child health, is **open sharing of information** about the current status of our work. There's so much good work going on in health technology, that is hidden from others because of the default use of direct emails for all communication between, when this is not confidential we have a #publicduty to share the state of progress. It enables interested others to join in solving the problem, ensures openness, and enables scrutiny of statutory bodies who are not doing their public a good enough service.

## Centile software I'm aware of - a curated, and as yet non-exhaustive list

- [eRedBook](https://www.eredbook.org/) - this is being developed by SiteKit Ltd and is reportedly funded by the NHS.
- [King's College Hospital eGrowth Charts](https://github.com/eatyourpeas/Kings-College-Hospital-eGrowth-Charts) - developed by Dr Jack Barker and Dr Simon Chapman of KCL, this is a series of T-SQL database tables and methods, and is integrated with the clinical EPR at KCL. I'm not aware of any other implementations in the NHS, although the software is open source so there is potential for this to be done.
- Growth Charts UK - a free app developed for iOS and Android by Paediatrics.co.uk - it calculates centiles and uses the correct UK90 tables. It was developed by Chris Kelly of [Incubate](https://www.incubate.co.uk/), although I can't find any source code or any links to further information about the app apart from what's on Paediatrics.co.uk. The app was announced in [this long-running thread about centiles](https://groups.google.com/d/msg/nhshackday/-iPupgeV4iE/rcfCE2IBbawJ), on the NHS Hack Day Google group.
- [Ruby gem](https://github.com/pacharanero/child-health/blob/master/README.md) - this is a library of code for the [Ruby](https://www.ruby-lang.org/en/) programming language (in Ruby, libraries are somewhat cutely called 'gems'). I have been developing it in various forms for a few years, having extracted it from [previous versions](https://github.com/bawmedical/clinical-calculation-api/blob/master/app/calculators/centile/lib/centilecalculator.rb) of centile calculation code I've worked on. I've made it into a gem, which is published on [rubygems.org](https://rubygems.org/), in order to make it easier to deploy as a centile web service (coming soon).
- [Node.js module](https://github.com/eatyourpeas/growthmethods) - written and maintained by [@eatyourpeas](https://openhealthhub.org/u/eatyourpeas) (Dr Simon Chapman), this is an open source implementation of code which calculates Z-scores and centiles for height, weight, BMI and blood pressure.
- [Python centile code](https://github.com/open-health-hub/PyCentile/blob/master/README.md) - written by Paul Rubenstein and myself, this was a no-frills proof-of-concept implementation of centile calculation code, now a little old, but probably still working. Untested with recent Python versions though.
- [Clinical calculator](https://github.com/open-health-hub/clinical_calculator_api) & Obesity Data Prize 2015 - the clinical calculator API was a 5-day hack project created during Young Rewired State 2015, and was an attempt to generalise the problem of wrapping complex clinical parameter calculation in a service API, to make it easier for developers. We won the [Obesity Data Prize 2015](https://www.england.nhs.uk/2015/06/obesity-data-challenge/) for this work, but unfortunately there was no further interest from Public Health England or NHS England, and we were unable to pursue the idea further.
- SMART-on-FHIR centile calculation UIs - these are a collection of re-usable clinical User Interfaces (UIs) which have been designed to 'slot in' to a standard connector in an Electronic Patient Record (EPR) - the connector is called SMART and the interface technology is called FHIR (Fast Healthcare Interoperability Resource), hence SMART-on-FHIR. The quality and polish of the graphics is amazing, however in the UK there are no vendors of EPRs who are including a SMART interface, so it's not presently possible to utilise this great work.

There's also a huge amount of work that's been done, not in the 'coding' area of this problem, but in the political, clinical, and organisational areas - and I'll come to that in **Centile Part 4** - hopefully it won't take me another year to write it!

Marcus

## What happened next

<div class="timeline-sections" markdown>

### 11 May 2017

> But surely you need vendors to supply SMART on FHIR before there can **BE** demand?
>
> 'There's just no demand for it, sorry' is something they say in small shops, not a supposedly **innovative** industry. There was no actual 'demand' for the iPod, the motor car, Amazon Web Services, and lots of other new ideas - until they existed. Then there was *lots* of demand.

### 5 June 2017

> On a related, but separate note, I'm closely involved in the NHS Digital Healthy Child Events Programme work, which is building a pub/sub model for the various Child Health Events - the system works thus: a care-giver who, for example, measures a child's height/weight/BMI & centiles will 'publish' that Event. Other organisations with a care-giving relationship to that child will 'subscribe' to receive those events, which can then be displayed natively in the receiving system.
>
> How does the implementation of Healthy Child Events fit in with CareConnect?

</div>

[Part 1: What Are Centiles?](centile-part-1-what-are-centiles.md) · [Part 2: What's the Problem?](centile-part-2-whats-the-problem.md)

<aside class="source-note" markdown>

First posted on Open Health Hub on 10 May 2017. The full post and replies are in the original thread.

[Read the discussion](https://openhealthhub.org/t/centile-part-3-work-thats-been-done/946){ .md-button }

</aside>
