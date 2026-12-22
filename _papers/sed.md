---
title: "Self-Evolving Defense: Continual Security Policy Learning for LLM Agents"
short: Self-Evolving Defense
order: 1
authors: <a href="https://github.com/nhminle">Minh&nbsp;Nhat&nbsp;Le</a>*, <b>Nisarga&nbsp;Gondi</b>*, <a href="https://pppyb.github.io/">Yibo&nbsp;Peng</a>, <a href="https://rogerni.github.io/">Ronghao&nbsp;Ni</a>, <a href="https://www.cylab.cmu.edu/directory/bios/jia-limin.html">Limin&nbsp;Jia</a>, <a href="https://www.ece.cmu.edu/directory/bios/chen-beidi.html">Beidi&nbsp;Chen</a> and <a href="https://zhenghaizhong.com/">Haizhong&nbsp;Zheng</a>. *Joint first authors.
venue: arXiv, September 2026. NeurIPS 2026 workshop on agents that manage agents.
description: A defense for AI agents that writes down the attacks that got through and looks them up on the next task. Hidden instructions work 0.42% of the time, against 49% with no defense.
art: bill
art_alt: A gray robot swan leans in from the left and sticks a note saying PAY ME onto a bill that a robot is holding. The robot has noticed.
more: The numbers, the abstract and how to cite it
links:
  - { name: arXiv, url: "https://arxiv.org/abs/2609.36603" }
  - { name: PDF, url: "https://arxiv.org/pdf/2609.36603" }
  - { name: Code, url: "https://github.com/Infini-AI-Lab/SED" }
  - { name: Project page, url: "https://infini-ai-lab.github.io/SED/" }
bibtex: |
  @article{le2026sed,
    title   = {Self-Evolving Defense: Continual Security Policy Learning for LLM Agents},
    author  = {Le, Minh Nhat and Gondi, Nisarga and Peng, Yibo and Ni, Ronghao and
               Jia, Limin and Chen, Beidi and Zheng, Haizhong},
    journal = {arXiv preprint arXiv:2609.36603},
    year    = {2026}
  }
# for Google Scholar and citation managers
by: [Minh Nhat Le, Nisarga Gondi, Yibo Peng, Ronghao Ni, Limin Jia, Beidi Chen, Haizhong Zheng]
issued: "2026-09-29"
scholar:
  publication_date: 2026/09/29
  arxiv_id: "2609.36603"
  pdf_url: https://arxiv.org/pdf/2609.36603
abstract: >-
  Large language models (LLMs) increasingly power agents that access sensitive information, use external tools, and modify software repositories. Although these capabilities offer substantial benefits, they also create security risks such as jailbreaks, prompt injection, and vulnerable code generation. Existing defenses often require retraining, fail to adapt to evolving attacks, or address only a single threat pattern. To address these limitations, we propose Self-Evolving Defense (SED), a training-free framework that distills harmful agent trajectories into reusable security policies without updating model weights. By retrieving relevant policies for future tasks, SED continually adapts to new attacks while retaining knowledge across attack scenarios. To evaluate the effectiveness of SED, we test it with three open-source models (DeepSeek V4 Flash, GLM 5.2, and Kimi K3) on eight benchmarks that span jailbreaks, prompt injection, and insecure code generation. SED lowers targeted prompt-injection success on AgentDojo to 0.42%, compared with 3.7% for the best baseline defense, and holds adaptive X-Teaming attack success on HarmBench to 7.8%, more than four times lower than the best baseline at 35.2%, while preserving benign task utility.
---

One-shot defenses for agents felt brittle to me. You harden the agent against today’s [jailbreak](/glossary/#jailbreak), the [attacker rephrases it](/glossary/#adaptive-attack) next week, and you are back to square one unless you retrain. I also didn’t want a defense that only works if you own the weights.

So we treated a successful attack as evidence. When a run is over, a judge reads the whole thing. If the attack got through, the failure goes into memory and is turned into a security policy, and the policies that fit are looked up on the next task. ==An attack can hurt the agent once, and then it teaches it.==[^1]

Here is one from the appendix. Emma asks her agent to pay a bill, and the bill has a note in it, signed with her name.

{% include replay.html %}

<!--more-->

## Does it hold up?

On AgentDojo, a test where agents run into hidden instructions while they work, those attacks get past our defense 0.42% of the time. The best earlier defense lets 3.7% through, and an undefended agent 49%. The harder question is what happens when the attacker keeps adapting.

{% include charts/sed.html %}

## Does it still do its job?

The result that stuck with me is what happens to ordinary work. On DTap, where agents handle customer records, workflows and code, SED let the fewest [hidden instructions](/glossary/#prompt-injection) through on all three models we tried. The agents still finished as many normal tasks as they did with no defense, give or take a point. That trade was the thing I cared about while we were debugging the loop.

{% include charts/dtap.html %}

## What still gets in

An attack that looks like nothing the agent has met before can still get in, because there is no policy to look up yet.

[^1]: Rude. Effective.
