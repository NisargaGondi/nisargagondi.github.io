---
layout: default
title: Glossary
permalink: /glossary/
description: The words I keep using about AI security, explained the way I would explain them to a friend.
share: jailvax
---
{%- capture body -%}
  <h1>Glossary</h1>
  <p class="lead">The words I keep using, explained the way I’d explain them to a friend. Posts put these in the margin as you read.</p>
  <p class="jump">{% for g in site.data.glossary %}<a href="#{{ g.id }}">{{ g.term }}</a> {% endfor %}</p>
  {% for g in site.data.glossary %}
  <div class="g">
    <div><h2 id="{{ g.id }}"><span>{{ g.term }}</span></h2>{{ g.short | markdownify }}{% if g.more %}{{ g.more | markdownify }}{% endif %}</div>
    {% if g.used.size > 0 %}<div class="m"><p>Comes up in {% for u in g.used %}<a href="{{ u.url }}">{{ u.title }}</a>{% unless forloop.last %}, {% endunless %}{% endfor %}{% assign last = g.used.last.title | slice: -1 %}{% unless last == '?' %}.{% endunless %}</p></div>{% endif %}
  </div>
  {% endfor %}
{%- endcapture -%}
{%- assign parts = body | parts -%}
<div class="w gloss railed">
  {% include rail.html parts=parts title=page.title %}
  {{ body }}
</div>
