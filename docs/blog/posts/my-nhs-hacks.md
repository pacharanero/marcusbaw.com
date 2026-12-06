---
date: 2026-12-06
slug: my-nhs-hacks
description: Small tools I used as a GP around 2013 to save time in clinical systems, found in an old archive - a BNF search plugin, AutoHotkey scripts and a medical autocorrect.
tags:
  - general-practice
  - productivity
---

# My NHS hacks, from the archive

I found this page in the archive of an old version of my website while moving everything here. I wrote it around 2013, when I was a GP using Windows clinical systems all day, and it collects the small tools I used to save a few seconds, many times a day.

Most of it has no immediate relevance now. The BNF has moved, the clinical systems have changed, and I switched to Linux soon after writing it. But some of the ideas may still be useful. In today's agentic coding world, a clinician with an idea like these can build a far better and more polished version of it, quickly, for clinical use.

<!-- more -->

What follows is the original page, lightly tidied; its embedded calendar of UK digital health events has long gone. The code is as I published it then, apart from the BNF plugin, whose quotation marks had been turned into typographic ones and would not have worked. The links in it are historical.

## BNF search bar plugin

Once installed, you can enter search terms straight into the search box in your browser and you are taken straight to the results of your search, cutting out the BNF front page and saving (a little) time.

Installation was easy: the page carried an HTML tag that told your browser a search plugin was available, so you could pick "Add BNF Search" from the browser's search menu. Ideally this plugin would have been hosted on the BNF website itself.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<OpenSearchDescription xmlns="http://a9.com/-/spec/opensearch/1.1/" xmlns:moz="http://www.mozilla.org/2006/browser/search/">
<ShortName>BNF</ShortName>
<Description>British National Formulary Search</Description>
<Contact>info@bawmedical.co.uk</Contact>
<InputEncoding>UTF-8</InputEncoding>
<Image width="16" height="16" type="image/x-icon">http://www.bnf.org/bnf/favicon.ico</Image>
<Url type="application/x-suggestions+json" method="GET"
template="http://www.bnf.org/bnf/search.htm?q={searchTerms}" />
<Url type="text/html" method="GET" template="http://www.bnf.org/bnf/search.htm?">
<Param name="q" value="{searchTerms}*"/>
</Url>
<SearchForm>http://www.bnf.org/bnf/index.htm</SearchForm>
</OpenSearchDescription>
```

## AutoHotkey

[AutoHotkey](https://www.autohotkey.com/) is a free, open-source scripting language for Windows that is easy to start with but has rich functionality. It is mainly used to automate simple tasks, to save time when typing and to speed up repetitive work.

Most of these scripts I did not write myself. In most cases they came from code published on the AutoHotkey forums. I have tried to keep the attribution to the right authors; if I have missed anyone, please let me know and I will correct it.

### Caps Lock Tools

Caps Lock Tools disables the Caps Lock key, to avoid "cAPS lOCK fAIL", which I am a bit prone to. It is very annoying when you are already behind time, patients are waiting, and you have written three or four lines of consultation like this in SystmOne. When the Caps Lock key is pressed, a menu pops up and the selected text is replaced with the same text in the case you choose: sentence case, lower case and so on.

Most of the code came from contributors to a thread on the AutoHotkey forum; I amalgamated two versions of the script and made a few additions. The latest version is at [pacharanero/CapsLockTools](https://github.com/pacharanero/CapsLockTools).

### Numeric evaluator

A script to evaluate a selected numeric expression in place, replacing it with the result. It is useful for a little in-place maths rather than opening a calculator, and works anywhere: a word processor, a text editor, a command line. Most basic operators (`*`, `+`, `/`, `-`) work.

For example, type `254/7`, select it, hold the Windows key and tap `e`. The selection is replaced with `36.285714`. The first line, `#e::`, sets the key that runs the script; you can change it to anything you like. Thanks to Laszlo on the AutoHotkey forums for this one.

```autohotkey
;-----------------------------------------------------------------------------------------------------------
;EVALUATE THE SELECTION ARITHMETICALLY (simple arithmetic in selection will be evaluated & will replace selection)
;-----------------------------------------------------------------------------------------------------------
#e:: ; Evaluates dynamic expression, replace with
Send ^c
FileDelete $temp$.ahk ; Here will be the temp script written
FileAppend #NoTrayIcon`nClipBoard:=%ClipBoard%, $temp$.ahk
RunWait $temp$.ahk ; Run AHK to execute temp script
Send ^v ; Replace the expression with its result
Return
```

### Medical autocorrect and abbreviation expansion

"Best practice" in medical notes is not to use abbreviations, colloquialisms or acronyms unless they are universal. "MI" for myocardial infarction is probably fine; "no SI/MT" for "no suicidal ideation or morbid thoughts" is not widely understood. Typing everything out in full takes time, though, so I collected the abbreviations I used most and had AutoHotkey expand them to the full text as I typed. In full flow, this saved considerable time when documenting a consultation.

The same script corrected common medical misspellings. It worked with any Windows GP clinical system I tried (SystmOne, EMIS LV and Vision 3) and with ordinary applications such as Word and Notepad. It was based on the AutoHotkey script AutoCorrect, with the general word replacements removed and medical terms added; it is heavily slanted towards UK general practice, and specifically mine.

As the script itself says, no warranty is made about its fitness for purpose. Anyone using something like this is wholly responsible for reviewing it and deciding whether it is safe to use in their practice: an expansion that fires in the wrong place puts the wrong words in a clinical record.

```autohotkey
;-----------------------------------------------------------------------------------------------------------
; MEDICAL AUTOCORRECT - NOTES AND DISCLAIMER
;-----------------------------------------------------------------------------------------------------------
; * This is an AutoHotKey script that implements MedicalAutoCorrect against common medical mis-spellings
; * It also auto-expands abbreviations and acronyms.
; * It works with any Windows based GP clinical system, eg Systm1 (tested)
; * Also works with standard applications eg Word, Notepad etc
; * It is based on the AHK script 'AutoCorrect', I have just added some 'medical' terminology.
; I have removed the rest of the 'AutoCorrect' word replacements, if you require these it is a
; simple matter to run that script simultaneously
; * MedicalAutoCorrect is heavily slanted towards UK General Practice, and, specifically, mine.
; * NO WARRANTY IS MADE ABOUT ITS FITNESS FOR PURPOSE, YOU ARE WHOLLY RESPONSIBLE FOR REVIEWING THE CODE
; AND DECIDING IF IT IS SAFE TO USE IN YOUR PRACTICE. CONTRIBUTORS TO THIS SCRIPT CANNOT BE HELD LIABLE
; FOR DOCUMENTATION ERRORS AND/OR CLINICAL ERRORS RESULTING FROM ITS USE.
;-----------------------------------------------------------------------------------------------------------
; MEDICAL AUTOCORRECT - MIS-SPELLINGS
;-----------------------------------------------------------------------------------------------------------
::symtpoms::symptoms
::sytmpoms::symptoms
::ischeamic::ischaemic
::O?E::O/E:
::O.E::O/E:
::O>E::O/E:
::A?C::A/C:
::A7E::A&E
::baldder::bladder
::hypertenion::hypertension
::hernis::hernia
::shoudler::shoulder
::opthalmology::ophthalmology
::nitgh::night
::nigth::night
:C1:dr::Dr.
:C1:DR::Dr.
::migarine::migraine
::asymtpomatic::asymptomatic
:C1:PLNA::PLAN:
;-----------------------------------------------------------------------------------------------------------
; MEDICAL AUTOCORRECT - AUTO-CAPITALISATION
;-----------------------------------------------------------------------------------------------------------
:C1:perla::PERLA
:C1:bp::BP
:C1:med3::MED3
:C1:nad::NAD
;-----------------------------------------------------------------------------------------------------------
; MEDICAL AUTOCORRECT - AUTO-EXPAND ACRONYM
; note - ":C1:" syntax stops AHK from making the replacement text the same case as the hotstring
;-----------------------------------------------------------------------------------------------------------
:C1:SNT::soft & non-tender
:C1:AHT::anti-hypertensive
:C1:AHM::anti-histamine
:C1:CCF::congestive cardiac failure
:C1:AE::air entry
:C1:NCS::nerve conduction studies
:C1:SI/MT::suicidal ideation/morbid thoughts
:C1:URTI::Upper Respiratory Tract Infection
:C1:LRTI::Lower Respiratory Tract Infection
:C1:TMJ::Temporo-mandibular Joint
:C1:UPSI::unprotected sexual intercourse
:C1:OTC::over-the-counter
:C1:AO::ankle oedema
:C1:RIF::right iliac fossa
:C1:LIF::left iliac fossa
:C1:NBT::no bony tenderness
:C1:MCL::medial collateral ligament
:C1:LCL::lateral collateral ligament
:C1:ACL::anterior cruciate ligament
:C1:PCL::posterior cruciate ligament
:C1:NKDA::no known drug allergies
:C1:COCP::combined oral contraceptive pill
:C1:CI::contraindication
:C1:AE::air entry
:C1:CIBH::change in bowel habit
:C1:LLT::lipid lowering therapy
:C1:PN::practice nurse
:C1:HV::health visitor
:C1:MVC::motor vehicle collision
:C1:RTA::road traffic accident
:C1:MTX::methotrexate
:C1:BFZ::bendroflumethiazide
:C1:ABx::antibiotics
:C1:VV::varicose vein
:C1:H/H::hiatus hernia
:C1:NBR::non-blanching rash
:C1:MOI::mode of action
:C1:POV::point of view
:C1:TATT::tired all the time
:C1:ANTT::aseptic non-touch technique
:C1:VA::visual acuity
:C1:HTN::hypertension
:C1:SE::side effect
;-----------------------------------------------------------------------------------------------------------
; MEDICAL AUTOCORRECT - AUTO-EXPAND ABBREVIATION
;-----------------------------------------------------------------------------------------------------------
:C1:2ndry::secondary
:C1:A/C::anticoagulant
:C1:pt::patient
:C1:BrCa::breast cancer
:C1:2ndry::secondary
:C1:MCr::Manchester
:C1:distbn::distribution
:C1:sph::sphincter
:C1:distb::disturbance
:C1:adv::advised
:C1:palpn::palpation
;:C1:LoW::loss of weight commented out as it clashed with the common word "low"
:C1:OtExt::otitis externa
:C1:tfr::therefore
:C1:mfr::manufacturer
:C1:sph distb::sphincter disturbance
:C1:cipro::ciprofloxacin
:C1:erythro::erythromycin
:C1:pen V::penicillin V
:C1:amox::amoxicillin
:C1:trimeth::trimethoprim
:C1:clarith::clarithromycin
:C1:cital::citalopram
:C1:amt::amount
:C1:mirtaz::mirtazapine
:C1:Ix'd::investgated
:C1:Rx'd::prescribed
:C1:infxn::infection
:C1:PUing::passing urine
;-----------------------------------------------------------------------------------------------------------
; ***suffix-O-Fix***
;-----------------------------------------------------------------------------------------------------------
:?:itits::itis
```

---

If you build a modern version of a tool like these and want it used safely beyond your own practice, the [Open Health Technology Foundation](https://openhealthtechnology.org/) can help you operationalise it: open governance, clinical safety documentation and a long-term home, so it outlives the person who wrote it.
