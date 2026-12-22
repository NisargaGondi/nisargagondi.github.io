---
title: Finding planets in a spreadsheet
short: Exoplanet detection
order: 8
description: My first real machine learning project. I did not discover a planet, but I discovered a lot else.
where: BMS College of Engineering
when: April to May 2023
joke: No new planets were discovered. The ML engineer, however, was.
art: exoplanet
art_alt: A space telescope watching a small blue planet that has just crossed its star, with the dip in the star’s light drawn underneath
---

When a planet crosses its star, the star gets dimmer by a fraction of a percent. Find the dip and you have found the planet. ==From a spreadsheet, in Bangalore.==[^1]

This was the first time I tried machine learning on something that wasn’t a tutorial: NASA’s table of everything the Kepler telescope flagged as interesting. Textbook data is clean. This had more than 20% of its fields missing, and the false alarms outnumber the real planets by almost two to one.

{% include charts/kepler.html %}

My first model worked that out on its own and said no to everything. Technically correct, astronomically useless.

I stopped listening to accuracy and judged a nearest-neighbor model and a random forest on [recall](/glossary/#recall) instead. That made them 15% better at the planets themselves. No new planets were discovered. The ML engineer, however, was.

[^1]: Woah.
