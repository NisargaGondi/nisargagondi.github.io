---
title: OpenRole
order: 3
home: Agents that find roles, map the team behind them and draft the notes, all at once. A role that took up to forty minutes now takes two to four. Pressing send is still me.
description: I built a multi-agent job search tool to avoid doing my job search. It worked too well, so I built it again, faster.
where: CMU 14-789
when: Spring 2026, rebuilt in December
built: Python, LangGraph, FastAPI and Next.js
joke: It still cannot do the interviews. I checked.
art: openrole
art_alt: Three robots at a desk holding a magnifying glass, a letter and a finished résumé, looking at a person with a coffee whose hand is over a red button marked Send
links:
  - { name: Code, url: "https://github.com/NisargaGondi/openrole" }
---

Job searching in 2026 is forty tabs and a spreadsheet you stop opening. I did that for two weeks. Then I did the most engineer thing possible, which was to ==stop applying and start building==.[^1]

The spreadsheet was the honest version of the process: a role, a person, a sentence I might send, a date I did not. I wanted the boring parts done and the sending left to me. A bot that emails researchers with my name on it is a liability.

{% include screen.html name="openrole" w="1280" h="846" pw="390" ph="640" alt="The OpenRole home screen for a role at Pierogi Robotics: five of seven steps done, six people on a map with drafted notes for each, and a button that says Open Apply" film="Sped up: a real run takes two to four minutes." caption="One role, from a posting to ready to apply. The company and everyone on the map are made up, because other people’s names do not belong on this website." %}

## One role, a few minutes

I hand it a posting. It checks that the job is still there, scores the fit out of five, and stops if something rules it out. Then three things happen at once. One branch finds the people, reads up on them and drafts a note to each. One tailors my résumé. One reads the application form and drafts the answers. The first version did everything in a line, and a full run took fifteen to forty minutes. ==Now it takes two to four.==[^2] I wrote up [where the time went](/blog/2026/my-agents-were-overthinking/).

Every note has to survive a check for the things that make people delete email: a template opener, a claim with no source, the same sentence sent to two colleagues. The résumé has a fact checker of its own, and it blocks any employer, title or skill I can’t back up.

A job posting is also text written by a stranger, so the agents read it as data and never as instructions. Breaking agents is my day job. I was not going to build one that falls for a job ad.

Then it stops. Pressing send is still me.

## The pile

Scout reads job boards and company career pages every morning. One Saturday in December I took the limits off, and it read ==43,359 postings in a little over two hours==.[^3]

{% include charts/pile.html %}

Most of them are wrong for me, and that’s fine. Its job is to throw most of the pile away, and mine is to be picky about the rest.

## Under the hood

The loop is LangGraph on FastAPI, with a Next.js front end. A database keeps every step, so I can see what the agents decided instead of trusting a chat window. It can switch between model providers, because putting a whole job search on one model’s mood is how you wake up to a very creative misunderstanding. There are more than 700 tests, because an agent that breaks silently is worse than no agent.

It still cannot do the interviews. I checked.

[^1]: Classic.
[^2]: I had plans for those forty minutes.
[^3]: I was not emotionally prepared.
