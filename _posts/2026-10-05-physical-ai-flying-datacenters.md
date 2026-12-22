---
title: Physical AI, and flying datacenters (floating actually)
date: 2026-10-05
description: AMD made an $8.2 billion offer for World Labs, and the power bill is trying to leave the planet.
art: orbit
art_alt: Two satellites built from server racks and solar panels pass a laser between them, high above the Earth
tags: [physical-ai, robotics]
---

In Trustworthy AI on September 28, [Ding Zhao](https://www.linkedin.com/in/ding-zhao-01130730/) said the quiet part in a way I haven’t been able to put down. Pure software AI is getting crowded. The edge is knowing a domain well enough to build the machine around the model: circuits, mechanics, chemistry, a body.

World Labs came up in the same breath. AMD had just agreed to buy [Fei-Fei Li](https://www.linkedin.com/in/fei-fei-li-4541247/)’s lab for about [$8.2 billion](https://newsroom.amd.com/news/amd-acquire-world-labs/) in stock. The lab builds a [world model](/glossary/#world-model), which is a long way from a chatbot with a plugin. ==So a chip company is buying the people who generate 3D worlds.==[^1]

I vouch for it. The robotics future looks crisp in a way the last five years of demo videos did not, because the model can finally be in the loop while the body is still moving. In the same class [Yaru Niu](https://www.linkedin.com/in/yaru-niu-2b847b169/), from Ding’s lab, walked us through quadrupeds and humanoids with tactile sensing, trained on human data and robot data. The split Yaru is fighting is the one I keep seeing. You can have a robot that plans a long delicate task, or ==a robot that does not fall over==.[^2] [Physical AI](/glossary/#physical-ai) is the attempt to stop choosing.

The famous version of the same bet has been public for a while. [Jensen Huang](https://www.linkedin.com/in/jenhsunhuang/) said it [in one line at Computex](https://blogs.nvidia.com/blog/computex-2024-jensen-huang/): the next wave of AI is physical AI, AI that understands the laws of physics and can work among us. Fei-Fei built [World Labs](https://www.worldlabs.ai/blog/amd-announcement) on the spatial half of that claim, with models that generate and simulate a 3D world instead of a paragraph. For $8.2 billion, AMD’s hardware roadmap gets someone in the room who knows what a robot will ask of a chip.

## The bill comes due on the ground

Then I look at where those chips have to live, and the crisp future grows a power plant.

Training and serving this stuff is already a land-use argument. A datacenter is electricity, water for the cooling loop, a substation someone nearby did not ask for, and a grid that is often still a fossil grid wearing a green slide. Global warming does not care that the workload was a world model.

Reusable rockets are the ridiculous answer that started working. A launch used to be a national event. Now a rideshare can carry a research satellite because the booster comes home. That is how ==Alphabet==[^3] put the first piece of a space datacenter upstairs. On October 1 a prototype from [Project Suncatcher](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-prototype/), built with [Planet](https://www.planet.com/), reached orbit on SpaceX’s Transporter-18. It carries four TPUs. The ones that follow are meant to run on ==sunlight that does not clock out==.[^4]

I said floating because they are really falling around the Earth and missing the ground, which is all floating is once you are going fast enough. Google’s claim is that a satellite in low orbit can see near-constant sun, on the order of eight times the solar power of a panel stuck on a roof. No local water fight. No new gas plant for the neighborhood.

The honest asterisk is that this one is a prototype, in an ordinary orbit and [still on batteries](https://www.gpb.org/news/2026/10/01/google-launches-project-suncatcher-step-towards-ai-data-centers-in-space). The chips run, the radiation and the heat get measured, and a two-satellite laser test is the plan for 2027. A campus in the sky is still a long way off, but this is the first time the power bill has had a plausible way off the planet.

## Where I’m leaving it

The pace is not asking permission. A world-model lab found a buyer on a Monday, and by Thursday there was a TPU in orbit. I still know which room I’m staying in, and it’s AI security. Muse and Dots can’t get through a day without a fresh [zero-day](/glossary/#zero-day). GrokBot remains the goat.

[^1]: What a transition.
[^2]: Pick one.
[^3]: They do insist on the longer name.
[^4]: DiCaprio can unclench. A little.
