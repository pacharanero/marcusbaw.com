---
title: RCPCH Digital Growth Charts
description: Marcus Baw’s work on child growth centiles from 2014 onwards, the clinical calculation API and the Royal College of Paediatrics and Child Health platform.
---

# RCPCH Digital Growth Charts

I started the Digital Growth Charts project at the Royal College of Paediatrics and Child Health in 2020. I develop the software and work as Clinical Safety Officer. The API lets different clinical systems use the same calculations to place a child’s measurements on a growth chart.

[API documentation](https://growth.rcpch.ac.uk/) · [Chart component and screenshots](https://growth.rcpch.ac.uk/products/react-component/) · [Server source code](https://github.com/rcpch/digital-growth-charts-server)

## The first calculations

In [May 2014](../blog/posts/child-health-centiles-doing-them-in-code-part-1.md) I wrote about calculating a centile from a measurement, then working backwards to draw a curve. My talk that year asked whether this was [a problem too small to bother with](../presentations/2014/nhsopensource-centiles.md).

[![Clinical Calculation API, NHS Innovation Expo 2015, on a background of centile curves](../presentations/2015/clinical-calculator-nhs-expo-2015.webp){ .deck-cover width="960" height="540" loading="lazy" }](../presentations/2015/clinical-calculator-nhs-expo-2015.md)

The [2015 clinical calculation API](../presentations/2015/clinical-calculator-nhs-expo-2015.md) explored sharing a calculation between systems. In 2016 and 2017 I documented [what centiles are](../blog/posts/centile-part-1-what-are-centiles.md), [where software struggled](../blog/posts/centile-part-2-whats-the-problem.md) and [what had already been built](../blog/posts/centile-part-3-work-thats-been-done.md).

## A shared service at the College

The [HTN Now talk](../presentations/2020/htn-now-digital-child-growth.md) describes the work in 2020. [Why we chose Python](../blog/posts/why-we-chose-python-for-the-rcpch-digital-growth-charts-project.md) explains a decision we made about who would be able to contribute to it.

I presented the work at [HETT in 2021](../presentations/2021/hett-dgc-rc3-ositowfm.md) and walked through [the API at the 2023 BCS conference](../presentations/2023/rcpch-dgc-bcs-phcsg-conference.md). Our [Incubator paper](../publications/index.md#journal-articles) describes how the College came to develop software with clinicians.

See also [growth charts and child health](../topics/child-health.md) and [clinical safety](../topics/clinical-safety.md).
