---
date: 2016-05-17
slug: centile-part-2-whats-the-problem
description: "Paper charts for growth are increasingly incompatible with modern digital workflows."
tags:
  - growth-charts
  - child-health
  - nhs-it
ohh_topic: 464
---

# Centile Part 2 - What's the Problem?

Paper charts for growth are increasingly incompatible with modern digital workflows. As a GP, with an electronic health record which at the time did not have growth charts in it, and who is also not usually provided with pre-printed growth chart cards, my workflow for using growth charts was this (in 10 minutes, while actually dealing with the patient's other healthcare problems):
{ .standfirst }

<!-- more -->

<aside class="source-note" markdown>

From the archive, May 2016. This describes clinical software and data access at the time, before the [RCPCH Digital Growth Charts project](../../projects/index.md#rcpch-digital-growth-charts).

</aside>

1. (1st visit) Find the correct chart from the confusing array of charts on the RCPCH website
1. Download PDF and print out chart
1. Measure the child
1. Mark on chart the child's height and weight and **manually** calculate centiles
1. Record height, weight and centiles electronically in the clinical record.
1. Send the chart to the secretaries to be scanned into the electronic record
1. (2nd visit) Find the scanned chart (usually poor resolution due to scanning)
1. Print it out again
1. Measure the child again
1. Mark on the chart and calculate centiles to see the trend.
1. Record height, weight and centiles electronically in the clinical record.
1. Send the chart to the secretaries to be scanned into the electronic record

Unsurprisingly, some people would not bother. It is made exceedingly difficult to do the job properly. But without proper clinical tools to diagnose growth that is outside of normal patterns, **clinicians cannot make these diagnoses properly**. A particular example is childhood obesity, which is said to be an 'impending epidemic' and a 'public health emergency'. **Body Mass Index centile** is the gold standard way to properly diagnose childhood obesity, but there is no universally available tool for calculating it.

Anyone who is diagnosing childhood obesity without being able to quantify it, is not doing the job right. Parents may sometimes consider the diagnosis of obesity, made in their child, as a *judgement of them as a parent*, and I for one feel safer having some clinical evidence to fall back on when I make that diagnosis, so it's clear the diagnosis is not just my opinion! Additionally, how do you **track the progress of lifestyle changes** if you haven't been able to quantify the degree of obesity?

## Existing clinical systems can calculate this… right?

Wrong. Despite the mathematics for calculating a centile being straightforward, **none** of the existing GP systems (EMIS Web, SystmOne, INPS Vision) can actually **calculate** a centile. All of them can **show an image of a growth chart** to the user, who then has to **manually read off the centile** from the chart. A clinician, *sitting in front of a computer that could do this calculation*, has to read off the centile from the chart. Madness.

The vast majority of hospital systems do not have centile calculation or visualisation functionality either. I'm only aware of one implementation, at King's College Hospital, where they have this, having developed a custom centile suite 'in-house'. After a short private correspondence, the originators were persuaded to [open source their efforts](https://github.com/eatyourpeas/Kings-College-Hospital-eGrowth-Charts), however their system is not easily replicable to other sites.

### eRedBook

The developers of the long-awaited 0-5 years electronic version of the Red Book, which is a proprietary platform, have told me *informally* that it can calculate a centile. But I have not seen a public demonstration of this.

## The Dataset Problem

The UK90 dataset which is used in the UK to calculate centiles from the age of 4 to 18 is **proprietary**. It's copyright of the Medical Research Council/Prof Tim Cooke, and although they have indicated that they will grant a licence to anyone who asks, the licence application process took 9 months in my case.

This data, for calculating child health parameters is a **national asset and should be open data**. When discussing this issue, I've encountered a degree of confusion among some fairly senior clinicians about who owns this data, with some asserting that the Royal College of Paediatrics and Child Health own the dataset.

Marcus

[Part 1: What Are Centiles?](centile-part-1-what-are-centiles.md) · Next: [Centile Part 3: Existing stuff that attempts to solve this problem](centile-part-3-work-thats-been-done.md)

<aside class="source-note" markdown>

First posted on Open Health Hub on 17 May 2016. The clinical screenshot and licence attachment have not been reproduced here.

[Read the discussion](https://openhealthhub.org/t/centile-part-2-whats-the-problem/464){ .md-button }

</aside>
