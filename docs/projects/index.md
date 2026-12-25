---
title: Projects
description: Software, standards and communities that Marcus Baw has started or worked on, from open-source child health tools to NHS IT campaigns.
---

# Projects

Software, standards and communities I have started or worked on. Talks about a project are linked from it; the full list is under [Presentations](../presentations/index.md).

## Now

### Open Health Technology Foundation

Founder and director, 2026 to now · [openhealthtechnology.org](https://openhealthtechnology.org/)

A neutral, long-term home for open-source health technology. Its projects include Digital PEWS, the `nhs-number` Python package, `clincalc` and Open Clinical Terminology.

[Do we need an Open Health Technology Foundation?](../blog/posts/do-we-need-an-open-health-technology-foundation.md) (July 2026)

### Digital PEWS

Developer · [ohtf/digital-pews](https://github.com/ohtf/digital-pews)

An open-source paediatric early warning score chart that any clinical system can embed, so that every emergency department can use the same chart. An Open Health Technology Foundation project. Pre-alpha and not yet for clinical use.

Talk: [Open source is the only way you'll get digital PEWS charts everywhere](../presentations/2026/digital-pews-pcht2026.md) (2026)

### RCPCH Digital Growth Charts

Initiated in 2020; developer and Clinical Safety Officer · [growth.rcpch.ac.uk](https://growth.rcpch.ac.uk/)

An open-source API that returns accurate child growth centiles and related calculations, so clinical systems can plot children's growth without each supplier implementing the statistics separately.

Talks: [HTN Now](../presentations/2020/htn-now-digital-child-growth.md) (2020), [HETT](../presentations/2021/hett-dgc-rc3-ositowfm.md) (2021), [BCS PHCSG conference](../presentations/2023/rcpch-dgc-bcs-phcsg-conference.md) (2023). It grew out of earlier work: [Centiles: a problem too small to bother with](../presentations/2014/nhsopensource-centiles.md) (2014) and the [clinical calculation API](../presentations/2015/clinical-calculator-nhs-expo-2015.md) (2015).

Earlier writing on centiles:

<div class="timeline" markdown>

- <time datetime="2014-05-09">9 May 2014</time>
  [Child health centiles… doing them in code part 1](../blog/posts/child-health-centiles-doing-them-in-code-part-1.md)

- <time datetime="2016-05-17">17 May 2016</time>
  [Part 1: What Are Centiles?](../blog/posts/centile-part-1-what-are-centiles.md) and [Part 2: What's the Problem?](../blog/posts/centile-part-2-whats-the-problem.md)

- <time datetime="2017-05-10">10 May 2017</time>
  [Part 3: Work That's Been Done](../blog/posts/centile-part-3-work-thats-been-done.md)

</div>

### RCPCH Incubator

Software developer; helped pioneer the model

Clinical guidance and expertise delivered as reusable, openly developed software, built by clinicians and developers working together, instead of being implemented separately in every system. Described in [our 2025 paper](../publications/index.md) in *Archives of Disease in Childhood*.

Talks: [Royal Colleges 3.0](../presentations/2022/rewired-rc3-rcpchdgc.md) (Rewired, 2022), [RCPCH Incubator](../presentations/2025/rcpch-incubator-cht2025.md) (Child Health Tech, 2025), [Royal Colleges 3.0: best practice as code](../presentations/2025/digital-paediatrics-conf-rc3.md) (Digital Paediatrics, 2025)

### SAFETY.md

Author · [pacharanero/SAFETY.md](https://github.com/pacharanero/SAFETY.md)

A repository-native convention for clinical safety documentation: the safety case, hazard log and evidence kept in the code repository, under version control, alongside the software they describe. Used across RCPCH codebases and contributed to ArcKit. It supports DCB0129 and DCB0160 documentation; it does not replace the standards or professional safety judgement.

Talk: [Making clinical safety better](../presentations/2025/lets-talk-digital-clinical-safety.md) (2025)

### sct

Author · [documentation](https://pacharanero.github.io/sct/) · [pacharanero/sct](https://github.com/pacharanero/sct)

Fast, local SNOMED CT tooling: turns SNOMED CT releases into NDJSON, SQLite, Parquet, Markdown and code lists for querying and reuse, including UK medicines terminology and legacy CTV3 and Read v2 data.

[The original `sct` launch post](../blog/posts/sct-modern-fast-snomed-ct-tooling-for-the-agentic-age.md) (March 2026)

### greenbook

Author · [documentation](https://pacharanero.github.io/greenbook/) · [pacharanero/greenbook](https://github.com/pacharanero/greenbook)

A prototype that checks FHIR vaccination histories against computable, versioned UK immunisation schedules, including historical ones. Developed from clinical work on NHS England's MAVIS vaccinations platform. A proof of concept, not a replacement for national immunisation guidance.

### GitEHR

[gitehr.org](https://gitehr.org/)

A decentralised electronic health record built on Git: a patient's record is a folder of plain-text files, and every organisation caring for them holds a copy that synchronises the way Git repositories do. In developer preview.

### nhs-number

Maintainer · [ohtf/nhs-number-py](https://github.com/ohtf/nhs-number-py)

A Python package for validating, normalising and generating NHS numbers, used in the UK and internationally. Now an Open Health Technology Foundation project.

### Clinical Digital Manifesto

Founder · [clinicaldigitalmanifesto.org](https://clinicaldigitalmanifesto.org)

Principles for how NHS digital infrastructure should be built, with open source, clinician involvement and patient-centred design as requirements rather than options.

### awesome-missing-nhs-things

Author · [list](https://ohtf.github.io/awesome-missing-nhs-things/) · [ohtf/awesome-missing-nhs-things](https://github.com/ohtf/awesome-missing-nhs-things)

A curated list of the software, APIs, open data and infrastructure that NHS and UK health and care work needs but does not have. Started in 2018; now an Open Health Technology Foundation project.

### dsc

Developer, at Koloki · [documentation](https://dsc.koloki.co/) · [koloki-co/dsc](https://github.com/koloki-co/dsc)

A command-line tool for managing many Discourse forums at once, over SSH and the Discourse API.

## Earlier

### RCPCH Audit Engine and Epilepsy12 platform

2022 · [rcpch/rcpch-audit-engine](https://github.com/rcpch/rcpch-audit-engine)

A new platform for the national Epilepsy12 audit, replacing a proprietary one that had no API and a hard-to-use interface, with an API so hospital systems can submit audit data directly.

Talk: [The RCPCH Audit Engine and Epilepsy12 platform](../presentations/2022/about-the-rcpch-audit-engine-epilepsy12.md) (2022)

### RCGP COVID-19 forum

2020 · [forum.rcgp.org.uk](https://forum.rcgp.org.uk/)

A Discourse forum I set up as the RCGP's immediate response to the COVID-19 pandemic, so GPs could talk freely with each other and with the College. It later became the official RCGP member forum.

### NHSbuntu and NHoS

2016 to 2018 · [nhsbuntu.org](https://www.nhsbuntu.org/) · [github.com/NHSbuntu](https://github.com/NHSbuntu)

A volunteer project to build an open-source desktop operating system for the NHS, as an alternative to costly and hard-to-upgrade Windows desktops.

<div class="timeline" markdown>

- <time datetime="2017-04-25">25 April 2017</time>
  [Welcome to NHSbuntu!](https://openhealthhub.org/t/welcome-to-nhsbuntu/908) The team launched the project publicly after presenting it at the South West CIO Forum.

- <time datetime="2017-09-29">29 September 2017</time>
  [NHSbuntu name change](../blog/posts/nhsbuntu-name-change.md). The Department of Health told the team to stop using the NHSbuntu name. They proposed NHoS instead.

- <time datetime="2018-01-17">17 January 2018</time>
  [NHoS closedown - the final straw](../blog/posts/nhos-closedown-the-final-straw.md). After a second letter, the volunteers shelved the project rather than rebrand again.

</div>

Talks: [Red Hat, Bristol](../presentations/2017/nhsbuntu-redhat-bristol.md), [Summer School](../presentations/2017/nhsbuntu-summer-school.md) and [Red Hat, Leeds](../presentations/2017/nhos-redhat-leeds.md) (all 2017)

### Clinical Software Usability Survey

2015 to 2016, with Digital Health Intelligence and the CCIO Network

A national survey in which NHS clinicians rated the usability of the clinical systems they use, using the System Usability Scale plus five questions written for clinical software.

Talks: [CCIO Summer School](../presentations/2015/ccio-summer-school.md) (2015), [EHI Live](../presentations/2015/csus-ehi-live-2015.md) (2015), [results webinar](../presentations/2016/csus-results-webinar.md) (2016), [Introduction to clinical usability](../presentations/2016/ehilive-clinical-usability.md) (2016)

### NHS staff WiFi survey

2013 to 2015

National surveys of WiFi access for NHS staff, which showed how patchy access was: where WiFi was present, clinicians assumed everyone had it, and where it was absent, they assumed nobody did.

Talks: [#nhswifi2014](../presentations/2014/ehilive-nhswifi.md) (EHI Live, 2014), [#nhswifi2015](../presentations/2015/nhswifi2015.md) (2015)

### NHS Hack Day Manchester

Organiser, 2015 and 2017 · [NHS Hack Day Manchester 2015](https://nhshackday.com/events/2015/09/manchester)

The first NHS Hack Day in Manchester, at Ziferblat in September 2015, and NHS Hack Day 15 at Federation, Manchester, in 2017: weekends where clinicians, patients and developers build working prototypes for problems in the NHS.

### Digital Health Summer Schools Hack Days

Organiser, with Digital Health

Two-day hack days held as a fringe event of the Digital Health Summer Schools, ending with the teams presenting their projects to the Summer School audience. The 2019 event was at the University of Leeds, on 17 and 18 July.

Talk: [NHS Hack Day briefing and introduction](../presentations/2017/summer-schools-nhs-hack-day-briefing.md) (2017)

### Leigh Hackspace

Founder · [leighhack.org](https://leighhack.org/)

A community makerspace in Leigh, Greater Manchester, for making things with shared tools and teaching each other skills. It is still running and has grown since.

Talks: [A micro-industrial future for Leigh](../presentations/2015/leigh-hackspace-leigh-rotary.md) (2015), [Hack your productivity](../presentations/2016/hackyourproductivity.md), [Creative business launcher workshop](../presentations/2016/creative-business-launcher-workshop.md) and [3D design and printing](../presentations/2016/3d-printing-make-shift-do.md) (2016)

### Open Health Hub

Founder · [openhealthhub.org](https://openhealthhub.org/)

A community forum for people working on open-source health technology.

### Digital Health Networks forums

Developer and administrator · [discourse.digitalhealth.net](https://discourse.digitalhealth.net/)

The Discourse communities for the Digital Health Networks of NHS clinical and technology leaders. Louise Wilson and I wrote about what they taught us in a [2023 book chapter](../publications/index.md).

### Google Groups to Discourse importer

Author · [pacharanero/google_group.to_discourse](https://github.com/pacharanero/google_group.to_discourse)

A script that moves a private Google Group's history into a Discourse forum, used for migrations by several communities and non-profits.

### Clinical calculation API

2015

An API for growth and BMI centiles and other clinical scores, built with a team at Leigh Hackspace for Young Rewired State's Festival of Code and shown at NHS Innovation Expo 2015, where it won first prize in the NHS England and Rewired State Obesity Data Challenge.

It grew from centile.org, a simple web centile calculator I wrote after my wife, a school nurse, asked in 2013 whether there was an app for growth centiles. There was not, and the UK90 data tables behind the charts turned out to need a licence from the Medical Research Council, which took nine months to arrive. The team built on that licence.

Talk: [Clinical calculation API](../presentations/2015/clinical-calculator-nhs-expo-2015.md) (2015)

### SNOMED CT in general practice

2013

Member of the Joint GP IT Committee's SNOMED CT expert group for the RCGP Health Informatics Group, helping the HSCIC plan the safe migration of GP records from Read codes to SNOMED CT, and clinical assurance of the CTV3 to SNOMED CT mapping tables.

### openGPSoC

2012

A community interest company proposing an open-source, foundation-governed alternative in the GP IT market, then dominated by a handful of suppliers.

Talk: [openGPSoC: fixing a broken market](../presentations/2012/opengpsoc.md) (2012)

[The 2013 manifesto](../blog/posts/opengpsocs-2013-manifesto.md), with Ewan Davis and Rob Dyke
