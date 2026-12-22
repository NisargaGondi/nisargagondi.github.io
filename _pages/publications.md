---
layout: default
title: Research
permalink: /publications/
description: Papers by Nisarga Gondi on defending LLM agents, filling gaps in sensor data and spotting plant disease, with what I was thinking while we wrote them.
share: bill
---
{%- assign papers = site.papers | sort: "order" -%}
{%- capture body -%}
  <h1>Research</h1>
  <p class="lead">What I was thinking while we wrote these, and what they turned out to say.</p>
  {% for p in papers %}
  <article class="paper">
    <div class="prose">
      <header class="head">
        <div class="m facts"><p>{{ p.authors }}</p><p>{{ p.venue }}</p><p class="lk">{% for l in p.links %}<a href="{{ l.url }}">{{ l.name }}</a> {% endfor %}</p></div>
        <h2 id="{{ p.slug }}" data-short="{{ p.short }}"><a href="{{ p.url }}">{{ p.title }}</a></h2>
      </header>
      {{ p.excerpt | margin }}
      <p class="lk"><a href="{{ p.url }}">{{ p.more | default: "Abstract and citation" }}</a></p>
    </div>
  </article>
  {% endfor %}
{%- endcapture -%}
{%- assign parts = body | parts -%}
<div class="w text papers railed">
  {% include rail.html parts=parts title=page.title %}
  {{ body }}
</div>
