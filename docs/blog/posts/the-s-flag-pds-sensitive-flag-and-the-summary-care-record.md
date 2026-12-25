---
date: 2026-11-27
slug: the-s-flag-pds-sensitive-flag-and-the-summary-care-record
description: "How the sensitive flag on the Personal Demographics Service affects the Summary Care Record, and how it differs from sealed envelopes."
tags:
  - health-data
  - general-practice
  - clinical-safety
ohh_topic: 3115
---

# The 'S flag' (PDS sensitive flag) and the Summary Care Record

The **"S flag"** (also "S-flagging", "sensitive flag", "sensitive status", and in newer APIs "restricted") is a marker on a patient's record in the **Personal Demographics Service (PDS)** on the NHS Spine. It hides a patient's **location and contact details** from NHS staff and systems, to protect people who could come to harm if they were found.

<!-- more -->

In GP-land it is often talked about as if it were a **Summary Care Record (SCR)** setting, because one of its most visible effects in practice is that **S-flagged patients do not get an SCR**. But it is not an SCR flag: it lives on PDS and affects every Spine service that needs to know where a patient is.

This page tries to untangle the S flag from the separate (and partly never-delivered) mechanisms that NPfIT designed for protecting *sensitive clinical information* in the SCR, such as "sealed envelopes".

## Quick summary

| Question | S flag |
|---|---|
| **What it is** | A flag on the PDS record, set to "sensitive" |
| **Where it lives** | PDS (Spine), not the GP system or the SCR |
| **What it protects** | Location: addresses, phone/email, registered GP practice, alternative contacts (e.g. next of kin) |
| **What stays visible** | NHS number, name, date of birth, gender (and date of death) |
| **Who sets it** | Only the PDS National Back Office (NBO), on request |
| **Who can ask** | The patient via their GP, or agencies such as police or social services |
| **Typical users** | Domestic abuse survivors, forced marriage, court witnesses, witness protection, some looked-after children, people pending a change of identity |
| **Side effects** | Patient usually can't use location-dependent Spine services: **SCR, EPS, GP2GP, e-RS**, and possibly NHS login services |
| **Modern name** | "Restricted" in the PDS FHIR API |

## What the flag does

When a PDS record is flagged as sensitive, the Spine does not send the following to local NHS systems:

* addresses (home, temporary and correspondence)
* telephone, fax and email details
* registered GP practice
* alternative contacts, such as next of kin

Only the NHS number, name, date of birth and gender are shown, and users cannot amend the PDS details. A clinician can still trace the patient's NHS number from name and date of birth, so the patient can still be identified and treated; what is hidden is *where they are*.

GP systems show this as a "sensitivity flag" during PDS synchronisation. Vision, for example, only shows name, sex, date of birth and death from PDS, needs specific RBAC rights to handle sensitive records, and does not push local changes back to PDS for them.

Developer guidance for the PDS FHIR API says software must not show the sensitive flag itself on screen, and must not share location details that were held *before* the patient became sensitive. The second point matters: a locally cached old address can defeat the whole purpose of the flag.

## Who it is for, and how it is set

The flag is applied only on explicit request, never routinely. NHS England guidance lists the kinds of people it protects: victims of domestic violence, people in forced marriages, witnesses in court cases, and people under short-term protection while waiting for a change of identity. Local authority children's services guidance also describes S-flagging for some looked-after children, while stressing that most looked-after children do not need it.

The current process, as published by NHS England:

1. The GP explains the safeguards already in place for PDS data, and the **clinical impact** of restricting the record.
2. The patient confirms they accept those implications and completes an **access restriction request form**.
3. The GP sends the form to the **NBO** and records the request in the medical record.
4. The NBO sets the flag as a priority, within 10 working days.

The GP does not make the final decision and cannot remove the flag. Removal goes back through the same form, again processed by the NBO.

Since 2019 there has also been a link to the national data opt-out: NHS England says patients who had a sensitive flag at the end of March 2019 already have a national data opt-out set, and patients can set or change their opt-out when the flag is added or removed.

## Why S-flagged patients don't have a Summary Care Record

NHS England lists the SCR among the services that are not available to sensitive patients, along with EPS, GP2GP and e-RS, because these depend on up-to-date contact and location information that the flag hides.

In practice this is enforced by the GP systems at upload time:

* **EMIS**: automatic GP summary upload requires that the PDS record is *not* flagged "Sensitive" or "Invalid".
* **Vision**: patients marked as a sensitive record are listed among the patients who are ineligible for SCR bulk upload.

So the S flag is really a *demographic* protection. The loss of the SCR is a side effect of it, not its purpose. This is a real clinical safety trade-off: an S-flagged patient who turns up unconscious in an A&E department far from home has no national summary of medicines and allergies, and may also lose electronic prescribing and GP2GP record transfer. That is why the guidance insists the GP talks through the clinical consequences before the request goes in.

Some national services can still use the hidden details when it is in the patient's interest, such as cancer screening, GP registration and payments, usually with the NBO involved.

## Other PDS flags

The S flag is one of several PDS flags. They are often confused with each other:

* **Sensitive**: as above.
* **Invalid**: the NHS number has been logically deleted or retired. No demographics are returned, just a "no trace" style response.
* **Business**: Vision's help describes this as meaning the NBO is investigating the record, for example a possible duplicate. NHS England now describes it as a legacy flag that is no longer maintained and may be removed.
* **Data quality (DQ) indicator**: full details shown, with a prompt to verify them with the patient.
* **FP69**: a separate flag set when correspondence is returned undelivered, which can lead to list removal if the address isn't confirmed.

Note also that gender reassignment is handled by issuing a **new NHS number**, not by S-flagging.

## History

### Origins on the Spine (2004 onwards)

PDS was one of the first parts of the NPfIT Spine. The first version of the Spine went live in **June 2004**, and PDS gradually replaced the older NHS Strategic Tracing Service (NSTS), with NSTS batch tracing being replaced by the new Demographics Batch Service from 2008.

By the late 2000s, NPfIT guidance listed "sensitive record controls" as one of the core safeguards on PDS. In October 2009 Dr Maureen Baker, Caldicott Guardian for NHS Connecting for Health, described S-flagging in an article on new PDS access guidance: records were flagged only on explicit request, usually through the GP, and police, parole boards and social services could also request it (with the patient's permission) for witness protection and safety reasons.

We have not yet found a primary source for exactly when the sensitive flag was first defined, or whether NSTS had an equivalent. See *Open questions* below.

### The SCR's own "sensitive" plans: sealed envelopes (2005 to 2008)

At the same time, NPfIT was designing a completely separate set of controls for *sensitive clinical content* in the SCR and the planned Detailed Care Record. These are the source of much of the confusion.

* **July 2005**: CfH GP clinical leads Dr Gillian Braunold and Professor Mike Pringle recommended leaving sexual health, infections and mental health diagnoses out of the initial national summary.
* **2005 to 2006**: the **NHS Care Record Guarantee** promised that patients could decide some entries were too sensitive to share freely, and that "sealed envelopes" would be introduced into the Care Records Service over the next few years.
* **September to December 2006**: a revised sealed envelopes design was agreed. Patients could have information **"sealed"** (others could see that something was hidden, and open it with the patient's permission) or **"sealed and locked"** (people outside the authoring team would not know it existed). The briefing gave **2008/9** as the likely date for the functionality.
* **6 December 2006**: the Ministerial Taskforce on the SCR, chaired by Harry Cayton, reported to ministers (published 18 December). It kept the implied consent (opt-out) model for creating SCRs, with more opportunities to opt out.
* **Late 2006**: responding to patients who had sent in the Guardian's opt-out coupon, the Department of Health admitted that sealed envelopes did not exist yet. As an interim measure it offered patients a full summary, a partial summary, or a summary flagged so that it **could not be accessed without their permission**. The DH described this as "equally secure though less flexible".
* **2007 to 2008**: in four early adopter sites, 614,052 patients were written to about the SCR. 0.76% opted out entirely, and **0.03% asked for restricted access**.
* **February 2008**: in a Westminster Hall debate it was confirmed that the sealed envelope technology was not yet available, and so had not been available during the Bolton trial.

Sealed envelopes were never delivered as a working SCR feature. People who remember "a sensitive flag on the SCR" may be remembering this interim "only with my permission" option, rather than the PDS S flag.

### What replaced the SCR sensitivity plans

Instead of sealed envelopes, the SCR ended up protecting sensitive clinical content through a mix of consent rules and exclusion lists:

* **Consent to view at the point of care (from 2008)**: after the first year of the independent UCL evaluation, clinicians had to ask for the patient's permission before opening their SCR, with an emergency override. This became the "implicit consent to upload, explicit consent to view" model.
* **Opt-out**: patients could choose no SCR at all, recorded with Read codes in the GP record.
* **Automatic exclusion dataset**: codes for sexually transmitted infections and HIV, fertility treatment and IVF, termination of pregnancy, and gender reassignment are automatically left out of SCR uploads, based on an RCGP-defined sensitive dataset. These can be included only if the patient asks.
* **SCR with Additional Information (SCRai)**: an enriched SCR, still with the same exclusion list. During COVID-19 it became the default for patients with no recorded preference, and this was kept after the COPI notice ended.
* **Clinician flagging of individual entries** as "not for inclusion", done differently in each GP system.

### The S flag today

The S flag itself was **never replaced**. It is still set and removed by the NBO in the same way. What has changed is the name and the technology around it:

* The Spine itself was rebuilt as **Spine 2** in **August 2014**, and the flag continued in use.
* In the **PDS FHIR API** the sensitive flag is called the **restricted** flag, and NHS England developer guidance now talks about "sensitive patients, sometimes called restricted patients".
* The SCR viewer moved from the **Summary Care Record application (SCRa)** to the **National Care Records Service (NCRS)**, which was rolled out from 2023. SCRa was fully switched off on 3 June 2024. The S flag rules still apply.

## Open questions and help wanted

This is exactly the sort of thing that only lived in NPfIT and supplier documents. If you have any of the following, please add it to this wiki or reply below:

* **When the sensitive flag was first defined**, and in which version of the Spine or PDS specifications. Did NSTS or the old NHS Central Register have an equivalent?
* **The original "business" flag**: what it was designed for, and when it fell out of use.
* **The interim "restricted access" SCR option (2006 to 2008)**: what it was called, how it was recorded (a Read code?), and what happened to patients who chose it once consent to view came in.
* **How the FHIR "restricted" status is coded**: which security label value PDS FHIR actually uses, and whether it has a "very restricted" level.
* **Numbers**: how many patients are S-flagged, now or historically.
* **Copies of old CfH documents**, such as the PDS guide for general practice, the sealed envelopes briefing papers, and the PDS sensitive records RBAC guidance.

## Sources

**Current guidance**

* [NHS England, *Personal Demographics Service (PDS)*, part of the GP good practice guidelines](<https://www.england.nhs.uk/long-read/personal-demographic-service-pds/>)
* [NHS England Digital, *Management of NHS Numbers and PDS Records* (National Back Office)](<https://digital.nhs.uk/services/national-back-office-for-the-personal-demographics-service/management-of-nhs-numbers-and-pds-records>)
* [NHS England Digital, *Restricting access to a patient's demographic record*](<https://digital.nhs.uk/services/personal-demographics-service/restricting-access-to-a-patients-demographic-record>)
* [NHS England Digital, *PDS FHIR API technical conformance: restricted access mode*](<https://digital.nhs.uk/developer/api-catalogue/personal-demographics-service-fhir/pds-fhir-technical-conformance---application-restricted-access-mode>)
* [NHS England Digital, *Immunisation API user guidance* (calls it the "restricted flag in PDS FHIR API")](<https://digital.nhs.uk/developer/guides-and-documentation/building-healthcare-software/vaccinations/api-user-guidance>)
* [NHS England, *Summary Care Records (SCR)*, GP good practice guidelines](<https://www.england.nhs.uk/long-read/summary-care-records-scr/>)
* [NHS England Digital, *Additional Information in SCR*](<https://digital.nhs.uk/services/summary-care-records-scr/additional-information-in-scr>)
* [NHS England Digital, *Spine* service page](<https://digital.nhs.uk/services/spine>)
* [Hillingdon children's services procedures, *S-Flagging on NHS Database of Looked After Children*](<https://hillingdoncs.trixonline.co.uk/chapter/s-flagging-on-nhs-database-of-looked-after-children>)

**GP system supplier documentation**

* [EMIS (Hero Health), *How does automatic GP summary upload work and what are the eligibility criteria?*](<https://www.herohealthsoftware.net/primary-care/emis-support/article/how-does-automatic-gp-summary-upload-work-and-what-are-the-eligibility-criteria>)
* [Vision, *SCR Ineligible Patients*](<https://help.visionhealth.co.uk/Vision_Front_Screen_Help_Centre/Content/Help_Topics/England/SCR/SCR_Ineligible_Patients.htm>)
* [Vision, *PDS Flagged Records*](<https://help.cegedim-healthcare.co.uk/Vision_Spine_Services_Help_Centre/Content/Spine_Services/Flagged_Records.htm>)
* [Vision, *SCR Withheld Data*](<https://help.visionhealth.co.uk/DLM920/Front_Screen_Help/Content/Help_Topics/England/SCR/SCR_Witheld_Data.htm>)

**History**

* [Digital Health (EHI), *National record content outlined by CfH*, July 2005](<https://www.digitalhealth.net/2005/07/national-record-content-outlined-by-cfh/>)
* [Digital Health (EHI), *Revised plan for 'sealed envelopes' published*, December 2006](<https://www.digitalhealth.net/2006/12/revised-plan-for-sealed-envelopes-published/>)
* ["Sealed Envelopes" briefing paper (mirrored on Cryptome)](<https://cryptome.org/nhs/nhs-sealedenvs1.doc>)
* [Society of Radiographers mirror of the CfH guidance on the Care Record Guarantee, December 2006 (gives the 6 December taskforce date)](<https://www.sor.org/getmedia/124a9526-bbbc-49b6-92be-be6410357f5a/guidancefornhs.pdf>)
* [Digital Health (EHI), *Opt-out consent model to be kept for SCR*, 18 December 2006](<https://www.digitalhealth.net/2006/12/opt-out-consent-model-to-be-kept-for-scr/>)
* [Department of Health reply to Guardian opt-out letters (archived by Ross Anderson)](<https://www.cl.cam.ac.uk/~rja14/Papers/cfh-guardian-letter.pdf>)
* [Digital Health (EHI), report on the DH letter](<https://www.digitalhealth.net/?p=29741>)
* [House of Commons Health Committee, *The Electronic Patient Record*, 2007](<https://publications.parliament.uk/pa/cm200607/cmselect/cmhealth/422/42206.htm>)
* [Hansard, Westminster Hall debate, 21 February 2008](<https://hansard.parliament.uk/html/Commons/2008-02-21/WestminsterHall>)
* [Article on the SCR early adopter evaluation, PubMed Central (opt-out and restricted access figures)](<https://pmc.ncbi.nlm.nih.gov/articles/PMC2376005>)
* [Greenhalgh et al., *The Devil's in the Detail*, final report of the independent evaluation of the SCR and HealthSpace, UCL, 2010](<https://discovery.ucl.ac.uk/10163199/1/scriefullreport.pdf>)
* [Dr Maureen Baker, *Access code*, Digital Health, October 2009](<https://www.digitalhealth.net/2009/10/access-code/>)
* [Digital Health (EHI), *CfH awards BT contract to replace NSTS*, August 2007](<https://www.digitalhealth.net/2007/08/cfh-awards-bt-contract-to-replace-nsts/>)
* [Digital Health (EHI), *Spine2 is alive*, August 2014](<https://www.digitalhealth.net/?p=38465>)
* [*Good Practice Guidelines for GP electronic patient records v4*, chapter 8e (SCR and ECS)](<https://pacharanero.github.io/the-good-practice-guidelines-for-gp-electronic-patient-records/ch-8e-scr-ecs>)
* [Pulse, *Summary care records application to switch off next week*, May 2024](<https://www.pulsetoday.co.uk/news/technology/summary-care-records-application-to-switch-off-next-week/>)
* [WhatDoTheyKnow FOI request, *Flagging a PDS record as "sensitive"* (around 2011)](<https://www.whatdotheyknow.com/request/flagging_a_pds_record_as_sensiti>)

<aside class="source-note" markdown>

First posted on Open Health Hub on 27 November 2026. This is a snapshot of the wiki. Follow the discussion for corrections or to contribute sources.

[Read the discussion](https://openhealthhub.org/t/the-s-flag-pds-sensitive-flag-and-the-summary-care-record/3115){ .md-button }

</aside>
