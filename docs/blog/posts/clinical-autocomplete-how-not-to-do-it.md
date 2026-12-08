---
date: 2019-04-10
slug: clinical-autocomplete-how-not-to-do-it
description: "Clinical autosuggest done badly is annoying and creates clinical risk. Five screenshots of SystmOne suggesting Read codes nobody asked for, and why it goes wrong."
tags:
  - clinical-safety
  - usability
  - general-practice
ohh_topic: 2049
---

# Clinical Autocomplete / Autosuggest - How Not To Do It

If clinical autosuggest could be implemented well, it would be very useful. But it is also possible to implement it so badly that it is annoying and *creates clinical risk*.
{ .standfirst }

<!-- more -->

In the discussion about [an open clinical terminology](an-open-clinical-terminology.md), someone asked whether any hospital systems code as you type: you write "patient has asthma" and it prompts you to pick a code for asthma. I've not seen it in secondary care, although my hospital career was largely on paper (2000 to 2012), and then on Allscripts as a locum in emergency departments until 2018. Perhaps some newer systems do it.

General practice is a different story.

## Case study: TPP SystmOne

SystmOne tries to autosuggest Read codes as you type. The feature can be switched off, and I switch it off, because the suggestions are frankly terrible. They seem to be triggered by short strings of words, with no sense of context. Here is my moderate collection of the worst. Most are phone photos of the screen, because I don't always have permission to install screenshot software; apologies for the moiré.

<figure class="autosuggest" markdown>
[![SystmOne free text reading "allopurinal 100mg one tablet", followed by an inserted Read code in green: "Daily variation in respiratory disorder (YA291)". The rest of the medication list is blurred.](clinical-autocomplete-how-not-to-do-it/systmone-daily.webp){ width="622" height="89" }](clinical-autocomplete-how-not-to-do-it/systmone-daily.webp)
<figcaption><span class="autosuggest__typed"><span class="autosuggest__label">Typed</span> <kbd>daily</kbd></span><span class="autosuggest__suggested"><span class="autosuggest__label">Coded</span> <code>YA291</code> Daily variation in respiratory disorder</span></figcaption>
</figure>

The user typed "daily" and, presumably without meaning to, accepted the suggestion. Most GPs are not touch typists: they type looking at the keyboard, not the screen. That makes this behaviour clinically risky. I have also seen "PRN" (*pro re nata*, "take as required") replaced with prune belly syndrome, though I don't have that screenshot.

<figure class="autosuggest" markdown>
[![A sentence ending in the word "but", with a suggestion box below it offering "Tear film break-up time X77Mq".](clinical-autocomplete-how-not-to-do-it/systmone-but.webp){ width="606" height="173" loading="lazy" }](clinical-autocomplete-how-not-to-do-it/systmone-but.webp)
<figcaption><span class="autosuggest__typed"><span class="autosuggest__label">Typed</span> <kbd>but</kbd></span><span class="autosuggest__suggested"><span class="autosuggest__label">Suggested</span> <code>X77Mq</code> Tear film break-up time</span></figcaption>
</figure>

"But" is one of the commonest words in a sentence. SystmOne suggests a rare test used in ophthalmology. Clever.

<figure class="autosuggest" markdown>
[![The words "ear wax" with two suggestions below: "Ear wax removal preparation allergy Xa5pK" and "Ear wax removal preparation adverse reaction".](clinical-autocomplete-how-not-to-do-it/systmone-ear-wax.webp){ width="617" height="105" loading="lazy" }](clinical-autocomplete-how-not-to-do-it/systmone-ear-wax.webp)
<figcaption><span class="autosuggest__typed"><span class="autosuggest__label">Typed</span> <kbd>ear wax</kbd></span><span class="autosuggest__suggested"><span class="autosuggest__label">Suggested</span> <code>Xa5pK</code> Ear wax removal preparation allergy</span></figcaption>
</figure>

Two very unusual Read codes related to ear wax, and nothing actually useful.

<figure class="autosuggest" markdown>
[![The words "working days (works as" with a suggestion box offering "Works as prostitute X7676".](clinical-autocomplete-how-not-to-do-it/systmone-works-as.webp){ width="1000" height="202" loading="lazy" }](clinical-autocomplete-how-not-to-do-it/systmone-works-as.webp)
<figcaption><span class="autosuggest__typed"><span class="autosuggest__label">Typed</span> <kbd>works as</kbd></span><span class="autosuggest__suggested"><span class="autosuggest__label">Suggested</span> <code>X7676</code> Works as prostitute</span></figcaption>
</figure>

Most patients for whom I type "works as..." do not work as prostitutes. I'm not sure why SystmOne considers it so likely.

<figure class="autosuggest" markdown>
[![The words "med rev with pt." with three suggestions, each beginning "Pt." and each about sex abroad with a non-regular sex partner.](clinical-autocomplete-how-not-to-do-it/systmone-pt.webp){ width="1000" height="317" loading="lazy" }](clinical-autocomplete-how-not-to-do-it/systmone-pt.webp)
<figcaption><span class="autosuggest__typed"><span class="autosuggest__label">Typed</span> <kbd>pt.</kbd></span><span class="autosuggest__suggested"><span class="autosuggest__label">Suggested</span> Three codes about sex abroad with a non-regular partner</span></figcaption>
</figure>

The *pièce de résistance*. We often write "pt" for "the patient", where no suggestion is needed at all. SystmOne offers a range of codes that happen to contain the text "pt.", all about unusual sexual arrangements and, I guess, the risk of sexually transmitted infection. Add one of these to a record by accident and it is not at all funny.

## Why it is so bad

<div class="reason-list" markdown>

1. **Nobody has curated the suggestions.** There is no attempt to put more common codes first. My patients mostly work as something other than prostitutes, but there are no Read codes for those other jobs, so they are never suggested. Tying the feature brainlessly to a clinical terminology is dumb.

2. **It is too easy to accept a suggestion by accident.** Adding a code to the record needs an unmistakably positive selection step by the user.

3. **It ignores context.** Nothing else you have typed counts. Context awareness is a much bigger computing challenge, admittedly: it needs real-time natural language processing of the text, and suggestions from machine learning (I can't bring myself to say "AI").

4. **It ignores everything else it could use.** Suggestions could be ranked by:
    - the codes an individual clinician uses often or recently
    - the codes used often in the practice
    - the codes used often nationally (don't tell me TPP doesn't know this)
    - the codes recommended as good practice, for example those used in QOF or named in national guidance
    - preferred terms rather than synonyms

    And the more hilarious, salacious or extraordinary codes could simply be suppressed, to avoid all of the above.

</div>

<aside class="source-note" markdown>

First posted on Open Health Hub on 10 April 2019, as a spin-off from the discussion of [an open clinical terminology](an-open-clinical-terminology.md).

[Read it on Open Health Hub](https://openhealthhub.org/t/clinical-autocomplete-autosuggest-how-not-to-do-it/2049){ .md-button }

</aside>
