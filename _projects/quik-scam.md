---
title: Catching scam texts on the phone itself
short: Quik
order: 1
home: I’m prototyping a model that spots scam texts on the phone itself, so nobody has to send their messages to a server. The app is a fork of an open-source Android messenger.
description: I’m prototyping a model that spots scam texts on the phone itself, so nobody has to send their messages to a server. The app is a fork of Quik, an open-source Android messenger.
where: CyLab, Carnegie Mellon
when: November 2025 to now
built: Kotlin, Android and Python
joke: The fake delivery text always arrives when you are actually waiting for a package.
art: quik
art_alt: A phone with a flagged text message, and a parcel dangling from a fish hook beside it
links:
  - { name: My fork, url: "https://github.com/NisargaGondi/quik-sms-scam-ng" }
  - { name: The original Quik, url: "https://github.com/quik-sms/quik" }
---

The fake delivery text always arrives when you are actually waiting for a package. Cleverness is optional. It just has to show up on the day you ordered something, in the app you already trust, with a link that looks like the one you tapped last week.

At CyLab I work on catching those on the phone itself. If a model has to read your texts to help you, it had better live next to them. Shipping them to a server so a bigger model can squint at them solves a scam by creating a different problem. The offline model is still a prototype.

We forked [Quik](https://github.com/quik-sms/quik), an open-source Android messenger that people already use, instead of writing Yet Another Messenger Nobody Installs. The study code stays on our fork, because their users did not sign up to be my test subjects.

## The part that humbled me

Group chats. Quik can’t reply to one that runs on RCS, the newer kind of texting in Google Messages, so the app makes its own copy in plain SMS. We call it a [shadow thread](/glossary/#shadow-thread). On paper, you copy a chat. On Android, every phone maker has its own idea of where the copy should appear. ==Sometimes a third thread shows up that nobody asked for.==[^1]

The other phones in the group keep sending RCS until something tells them to stop. So when you switch to Quik, it sends one message to every shadow thread, and that moves everybody over to SMS.

![An inbox showing the same chat twice, both saying Hello at 23:03](/assets/photos/quik-shadow-thread.png "The same chat, twice. The second row is the shadow thread.")

On a OnePlus with 59,166 messages, the inbox is now usable in 7.7 seconds, down from about 11. The failure I still worry about is a correct warning that lands in a thread the user has never opened.

[^1]: Send help.
