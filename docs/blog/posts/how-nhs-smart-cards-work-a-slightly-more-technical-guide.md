---
date: 2017-06-26
slug: how-nhs-smart-cards-work-a-slightly-more-technical-guide
description: "A 2017 account of smart card readers, the NHSbuntu Identity Agent prototype and the role of the Spine security broker."
tags:
  - nhs-it
  - open-source
  - interoperability
ohh_topic: 1046
---

# How NHS Smart Cards Work - a Slightly More Technical Guide

If you're thinking 'What is an NHS Smart Card and what are they for?' then you'd definitely want to read [this more general guide](how-nhs-smart-cards-work-a-beginners-guide.md) first. Otherwise, let's plough on!

<!-- more -->

> This article was written during the NHS Digital Hack Week 26th - 30th June, which the NHSbuntu team attended in order to support NHS Digital team members who had chosen to work on a Linux version of the Identity Agent during Hack Week.

## How NHS Smart Cards work

* At a low level in the operating system, USB smart card reader drivers allow the computer's kernel to communicate with the card. These drivers are readily available on most platforms. (To simplify installation, and to make it easier for us to include this work directly in the default NHSbuntu install, we have packaged up some common drivers for Ubuntu in a Packagecloud PPA here: <https://packagecloud.io/nhsbuntu/nhs-smartcards>)

* A smart card client (called the Identity Agent) is running on the machine we're going to use to connect to Spine services. Our **proof-of-concept** 'alpha' NHSbuntu Identity Agent (written from the ground up in Python in a week at the NHS Digital Hack Week June 2017) is here: <https://github.com/NHSbuntu/NHSbuntu-identity-agent>

* When a card is inserted, the Identity Agent desktop client prompts the user to enter their PIN.

* The PIN entered is sent to the smartcard, which is only unlocked by the correct PIN.

* Security Broker - communicates with an LDAP server at the [Care Identity Service (CIS)](https://digital.nhs.uk/Registration-Authorities-and-Smartcards/care-identity-service-forms) on the NHS Spine to obtain an XML response with a list of clinical roles that the user is authorised for.

* Identity Agent - talks to security broker & middleware to produce a 'ticket'
* On Windows, a [named pipe](https://msdn.microsoft.com/en-us/library/windows/desktop/aa365590(v=vs.85).aspx) is used to communicate between the Identity Agent and the browser, through a number of other intermediaries: TicketAPI (a DLL in C), GATicket.jar, and finally a Java applet in the browser.

<aside class="source-note" markdown>

First posted on Open Health Hub on 26 June 2017. These extracts cover the 2017 prototype. The original wiki includes the illustrations and unfinished protocol notes.

[Read the discussion](https://openhealthhub.org/t/how-nhs-smart-cards-work-a-slightly-more-technical-guide/1046){ .md-button }

</aside>
