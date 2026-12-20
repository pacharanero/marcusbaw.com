---
date: 2026-03-27
slug: the-nhs-npfit-messaging-implementation-manual-mim
description: "I recently started off on a slightly daft odyssey to understand a bit more about the technical underpinnings of GP2GP."
tags:
  - interoperability
  - general-practice
  - nhs-it
ohh_topic: 2954
---

# The NHS (NPfIT) Messaging Implementation Manual (MIM)

I recently started off on a slightly daft odyssey to understand a bit more about the technical underpinnings of GP2GP. In the process I found that the current state of the Messaging Implementation Manual (MIM), which contains the GP2GP spec, is absolutely insane.
{ .standfirst }

<!-- more -->

Older versions of the MIM are online only in the National Archives (although the standards represented there are still VERY MUCH live and in use across the NHS - for example GP2GP is how GP records are transferred between system suppliers in England). The most recent version of the MIM is <del>available via the TRUD</del> (I have previously [made my opinion about the TRUD quite clear](the-trud-must-die.md))

***[EDIT: My error, it's not on the TRUD, it's here: [Message Implementation Manuals](https://digital.nhs.uk/developer/guides-and-documentation/message-implementation-manuals)]***

This has led the NHS's technical standards community to the somewhat perverse position that the only version of the MIM that **isn't** viewable freely on the Internet is the **latest** one!

So. On a bit of a side-quest, and ably assisted by my personal 'Sancho', I have published a **web-based** version of the **latest** MIM.

[github.com/pacharanero/mim](https://github.com/pacharanero/mim)

The whole lot of it is a total mess of HTML frameset garbage, but thanks to browser backwards-compatibility it does mostly just work as raw HTML in GitHub Pages.

I'm not sure who this might help, but in a way it does at least make it easier for LLMs to access, in case anyone wanted to (ahem) do something dumb like try to write an open-source GP clinical system.

<aside class="source-note" markdown>

Excerpt from Open Health Hub, 27 March 2026.

[Read the full post and discussion on Open Health Hub](https://openhealthhub.org/t/the-nhs-npfit-messaging-implementation-manual-mim/2954){ .md-button }

</aside>
