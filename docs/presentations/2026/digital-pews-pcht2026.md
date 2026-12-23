---
title: Open source is the only way you'll get digital PEWS charts everywhere
description: Why open source is the only practical way to get standard digital PEWS charts into every NHS system. PCHT 2026, Sheffield.
date: 2026-12-03
when: "3 December 2026"
event: "RCPCH Paediatric Clinical Health Technology conference (PCHT 2026)"
location: "Sheffield"
nav_title: "Digital PEWS everywhere (PCHT 2026)"
slides: https://slides.marcusbaw.com/2026-digital-pews-pcht2026/
short_url: pews
recording: https://www.youtube.com/watch?v=OxCY8Hgc3GQ
tags:
  - child-health
  - open-source
  - clinical-safety
---

# Open source is the only way you'll get digital PEWS charts everywhere

**3 December 2026**, RCPCH Paediatric Clinical Health Technology conference (PCHT 2026), Sheffield.

On 2 November 2026 NHS England [announced a national paediatric early warning system (PEWS) for emergency departments](https://www.england.nhs.uk/long-read/national-paediatric-early-warning-system-pews-for-emergency-departments/), with local plans due by April 2027 and implementation complete by April 2028. This talk gives three reasons why buying a PEWS chart separately from each clinical system supplier will not get there: there is not enough time, the NHS would pay for the same work many times over, and every chart would end up different. The alternative is one shared, open-source PEWS component that any system can embed. The talk shows how [Digital PEWS](https://github.com/ohtf/digital-pews), an Open Health Technology Foundation project, was built, including its riskiest part, escalation.

[Open slides](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/){ .md-button .md-button--primary } Short URL: `marcusbaw.com/pews`

<div class="deck-embed" markdown>
<iframe src="https://slides.marcusbaw.com/2026-digital-pews-pcht2026/" title="Slides: Open source is the only way you'll get digital PEWS charts everywhere" allow="fullscreen; screen-wake-lock" loading="lazy"></iframe>
</div>

The Digital PEWS chart shown is pre-alpha and not for clinical use. Patient data in the screenshots is synthetic, and procurement durations and invoice figures are illustrative.

- Recording: [How to get Digital PEWS charts everywhere without the pain](https://www.youtube.com/watch?v=OxCY8Hgc3GQ), on Everything Digital Health
- Slides source: [pacharanero/presentations](https://github.com/pacharanero/presentations/tree/live/2026-digital-pews-pcht2026), imported from [ohtf/pcht2026](https://github.com/ohtf/pcht2026)
- Project: [ohtf/digital-pews](https://github.com/ohtf/digital-pews)

## Slide text

Selected extracts. Links open the corresponding slide.

- [Slide 5](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#5): Who thinks we should have one standardised Digital PEWS Chart across the NHS?
- [Slide 7](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#7): Clinical safety checks on complex and clinically risky functionality (escalations?!)
- [Slide 13](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#13): One specification, thirty different Santas
- [Slide 14](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#14): Designed to be embeddable in multiple EPRs
- [Slide 20](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#20): Collate NHS PDF charts + all available SPOT specifications
- [Slide 21](https://slides.marcusbaw.com/2026-digital-pews-pcht2026/#21): The riskiest part: escalation
