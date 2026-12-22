---
layout: default
title: Projects
permalink: /projects/
description: Things I built, from a messenger that spots scam texts to a drone that flies without GPS.
share: quik
---
<div class="w">
  <h1>Projects</h1>
  <p class="lead">Things I built, and what went wrong with most of them.</p>
  <div class="list">
  {% assign projects = site.projects | sort: "order" %}
  {% for p in projects %}
    <article class="row pair">
      <a class="shot" href="{{ p.url }}" tabindex="-1" aria-hidden="true">{% include art.html name=p.art alt="" %}</a>
      <div>
        <h2><a href="{{ p.url }}">{{ p.title }}</a></h2>
        <p>{{ p.description }}</p>
        <p class="meta">{{ p.where }}, {{ p.when }}{% if p.built %}<br>Built with {{ p.built }}{% endif %}</p>
      </div>
    </article>
  {% endfor %}
  </div>
</div>
