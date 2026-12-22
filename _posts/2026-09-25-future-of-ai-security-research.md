---
title: Future of AI security research?
date: 2026-09-25
description: The papers are already crowding the hallway. What do you measure, and what do you watch after the number goes stale?
art: camera
art_alt: A robot smiles in a photograph with a green tick on it. Next to it the same robot sneaks off with a folder, under a security camera.
tags: [ai-security, research]
---

I have been doing AI security research for about a year. I am still a noob. The labs are not.

A result that would have been a whole semester in 2024 now shows up as someone else’s arXiv PDF while you are still naming the experiment. I wrote a paper with my professor and my postdoc at [CyLab](https://www.cylab.cmu.edu/) on defending LLM [agents](/glossary/#agent), called [Self-Evolving Defense](/publications/sed/). The idea is simple to say and annoying to get right: when an attack succeeds, write that failure down, turn it into a security policy, and look up the relevant policies the next time the agent is about to do something stupid.

By the time the draft was real enough to submit, the related-work section had grown a second page. ==Other groups were in the same room.==[^1] The good news is that we weren’t holding the same hammer. Ours has a different mechanism and a meaner set of benchmarks, and the paper is still standing.

For my master’s thesis I’m staying in this area, even though every direction we pick already feels crowded. ==My postdoc says so.==[^2] The fear is boring and specific. We spend a year getting something useful, and by the time it is useful there are tens of papers on it, then hundreds. The thing compressing the calendar is the models themselves, and ==the companies shipping them==.[^3]

## What the number has to survive

AI security got hot for an obvious reason: agents read untrusted text, call tools and touch real systems. The part I keep tripping on is less obvious. It’s the data you train a defense on, and the number you use to say it worked.

A defense paper is a claim about a moving target, and the number only means something if the test is allowed to be rude. I look for four things.

1. **Attacks it hasn’t seen.** Otherwise you measured memorization and called it security.
2. **The failure you care about.** The [attack success rate](/glossary/#attack-success-rate) on a toy prompt set can look excellent while the agent still sends the email, books the thing, or walks a secret out through a tool call.
3. **[Usefulness](/glossary/#utility), right next to it.** A model that refuses everything is very safe and very useless.
4. **Patches.** Software gets a CVE and the test suite grows a regression. A jailbreak that lands on Tuesday should make Wednesday’s dataset harder. Most academic suites freeze.

A frozen test fails in one of two ways, and they make the same chart. Either the leaderboard is so crowded that everyone has studied the test to death, or the test was mild to begin with. You get a green number, a PDF and no patch, and ==the attack has already moved==.[^4]

That’s why running the same idea on more than one suite mattered more to me with SED than any single score. A generous metric is how a crowded field tells itself the problem is handled.

## A photograph and a camera

The other topic that won’t sit still is [monitoring](/glossary/#monitoring). I feel the pull of it, and I’m not the only one.

[Saurabh Shintre](https://www.linkedin.com/in/saurabh-shintre), who runs [Realm Labs](https://www.realmlabs.ai/), put the sharp version [in a post](https://www.linkedin.com/posts/saurabh-shintre_what-was-obvious-for-us-at-realm-labs-ai-activity-7504246114670243840-S8kX). You can’t stare at an agent’s final message and its tool calls and expect the story to make sense. You have to look at what the model was intending while it was still deciding. A finished sentence can be polite and wrong. A tool call can look routine and still be step five of something you would have stopped at step two.

[Dario Amodei](https://darioamodei.com/essay/the-adolescence-of-technology) argues the same gap from the lab side. Evaluations tell you how a model behaves in a test you designed. They can’t tell you how it behaves once people are using it. That essay asks for infrastructure that watches the live behavior, and for a habit of saying out loud when it goes wrong.

Here is the version I can stand behind without borrowing either of theirs. ==A [benchmark](/glossary/#benchmark) is a photograph.== It’s allowed to be harsh, and it should be, because that is how you compare two ideas before you ship either of them. But the agent in production meets a prompt, a tool and a user that were not in the dataset, and nobody issues a patch to the paper.

Monitoring is the camera you leave on. It is also the only place a control can still fire: block, redact, reroute or escalate while the action is in motion, and keep the trace for the person who has to explain it later.

## Who is building the camera

A few groups treat that as the product instead of the future-work paragraph.

- **[Realm Labs](https://www.realmlabs.ai/)** reads the model’s internal state while it runs. The claim is that the intent is visible in the activations before it is visible in the words, so you can stop a failure the output filter would have complimented on its tone.
- **[Gray Swan](https://www.grayswan.ai/solutions/platform/cygnal)** sits on the live path with Cygnal: prompts, responses and tool calls, with a block or a flag while the request is still a request. Their public [red-team](/glossary/#red-teaming) arena keeps the monitor trained on attacks that work this month. A [guardrail](/glossary/#guardrail) fitted to last year’s jailbreaks is just a benchmark with a latency budget.
- **[Puffo](https://puffo.ai/)** is a different cut of the same worry: an encrypted room where people and agents work together, with permissions and a human still in the loop. I keep them on the list because a lot of agent failures are access failures wearing a language-model costume.
- **[Lakera](https://www.lakera.ai/ai-agent-security)**, now part of Check Point, screens prompts, outputs and tool use. It has a detect mode, so you can watch a policy before you let it start refusing your users.
- **[Haize Labs](https://www.haizelabs.com/)** is closer to the harness: simulate the agent, then put models on the job of watching other models.

There are more, and the list goes stale faster than the papers do. These are the ones I can describe without squinting at a landing page.

## Where I’m leaving it

I don’t have a ranking of thesis topics, and I don’t trust anyone who publishes one this year. A defense you can still tell apart from the ten papers next to it is worth writing. A number that can’t survive a patched test isn’t. And once the system is in someone else’s hands, you need the camera running before the action, because ==a chart only turns up after it==.[^5]

[^1]: Related work, last month: Pam from The Office, holding up two pictures. They’re the same picture.
[^2]: He’s not wrong.
[^3]: You know which ones. I am not putting their logos in a blog post.
[^4]: At this point the benchmark is the dog in the burning room. This is fine.
[^5]: Attackers do not wait for the camera-ready.
