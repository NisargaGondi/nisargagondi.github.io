---
layout: default
title: Résumé
permalink: /cv/
description: AI security research at CyLab, internships at Ericsson and Samsung PRISM, and a master’s at Carnegie Mellon. Looking for full-time roles from May 2027.
share: home
---
<div class="w cv">
  <div class="g">
    <div>
      <h1>Résumé</h1>
      <p class="lead">I’m looking for full-time roles in AI security and applied ML from May 2027.</p>
      <p class="lk pdfs"><a href="{{ site.resume }}">AI security résumé, PDF</a> <a href="{{ site.resume_ml }}">Machine learning résumé, PDF</a></p>
    </div>
  </div>

  <h2>Experience</h2>
  {% for j in site.data.jobs %}
  <div class="g job">
    <div><h3>{{ j.name }}</h3><p>{{ j.role }}</p><ul>{% for d in j.did %}<li>{{ d | markdownify | remove: "<p>" | remove: "</p>" | strip }}</li>{% endfor %}</ul></div>
    <div class="m"><p>{{ j.when }}</p></div>
  </div>
  {% endfor %}

  <h2>Education</h2>
  <div class="g job"><div><h3>Carnegie Mellon University</h3><p>Master of Science in Artificial Intelligence Engineering, Information Security, at the Information Networking Institute. Courses so far include ML with Adversaries in Mind, Introduction to Deep Learning, Usable Privacy and Security, and Ethical Penetration Testing.</p></div><div class="m"><p>August 2025 to May 2027</p></div></div>
  <div class="g job"><div><h3>BMS College of Engineering, Bangalore</h3><p>Bachelor of Engineering in Computer Science, Visvesvaraya Technological University.</p></div><div class="m"><p>December 2021 to June 2025</p></div></div>

  <h2>Papers</h2>
  {% assign papers = site.papers | sort: "order" %}
  {% for p in papers %}
  <div class="g job"><div><h3><a href="{{ p.url }}">{{ p.title }}</a></h3><p>{{ p.authors }}</p></div><div class="m"><p>{{ p.venue }}</p></div></div>
  {% endfor %}

  <h2>What I work with</h2>
  <div class="g job"><div><h3>Security</h3><p>Agent defenses, prompt-injection evals, adversarial ML, LLM judges, Z3</p></div></div>
  <div class="g job"><div><h3>Machine learning</h3><p>PyTorch, TensorFlow, scikit-learn, ONNX, JAX</p></div></div>
  <div class="g job"><div><h3>Code</h3><p>Python, Kotlin and Android, LangGraph, FastAPI, Go, Java, C++, SQL</p></div></div>
  <div class="g job"><div><h3>Running it</h3><p>Docker, Kubernetes, PostgreSQL, Kafka, AWS, Google Cloud, Linux</p></div></div>

  <h2>Also</h2>
  <div class="g job"><div><h3>Singularity, the astronomy society at BMSCE</h3><p>Coordinator for two years, with more than 500 members. We got the college its first radio telescope, together with the Jawaharlal Nehru Planetarium.</p></div><div class="m"><p>April 2022 to April 2024</p></div></div>
</div>
