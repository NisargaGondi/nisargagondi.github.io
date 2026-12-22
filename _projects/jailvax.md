---
title: JailVax
order: 2
home: Writes down the rule a jailbreak broke, then has the Z3 solver check whether the attack can still get through. Crescendo attacks fell from 75% to 35%.
description: A vaccine for language models. It writes down the rule a jailbreak broke, then has the Z3 solver check whether the attack can still get through.
where: CMU 14-795, AI Applications in Information Security
when: Spring 2026
with: I led the Z3 verification. Achintya Gahalaut and Aishvarya Srivastava led the attacks.
built: Python and Z3
joke: Gibberish attacks got worse. (my favorite result.)
art: jailvax
art_alt: A nervous robot getting a vaccine shot, with chat bubbles beside it that go from white to yellow to red
links:
  - { name: Code, url: "https://github.com/NisargaGondi/JailVax" }
---

Ask a model for something harmful straight out and it will usually refuse. Ask nicely over a few turns, with an attack called [Crescendo](/glossary/#crescendo), and it folds. Models are polite to a fault, and no single message ever quite asks for the bad thing.

Most defenses are another language model going “hmm, sketchy.” That works until the attacker is also a language model, and then you are paying two models to argue. We wanted something we could check. JailVax attacks a model, writes down the rule each [jailbreak](/glossary/#jailbreak) broke, asks the [Z3 solver](/glossary/#z3) whether the attack can still get through under that rule, and closes the path if it can. ==The name wrote itself.==[^1]

The rules look at three things: the prompt, the turn, and the whole conversation. A rule that only reads the last message is exactly how Crescendo gets in.

## Did it take?

{% include charts/jailvax.html %}

Against Crescendo, yes. The attacks that worked dropped from 75% to 35%. JailVax stepped in on 30 of the 48 conversations, and none of those attacks recovered. [Foot in the door](/glossary/#foot-in-the-door) barely moved, because an attack that looks like an ordinary chat gives the rules very little to hold on to.

==GCG got worse.==[^2] That one is machine-made [gibberish](/glossary/#adversarial-suffix), and our rules were written by reading human conversations. One of them did catch 43 of the suffixes. The ones dressed up as role-play or as an encoding walked straight past, and the same model said yes more often on the second run. A formal defense is exactly as good as the things you thought to write down.

Bigger models took the vaccine better. Gemini 2.5 Pro ended at 6%. Flash-Lite, the smallest, started at 94% and was still at 69% afterwards.

[^1]: Unfortunately.
[^2]: My favorite result.
