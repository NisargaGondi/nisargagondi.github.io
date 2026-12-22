---
layout: default
title: Blog
permalink: /blog/
description: What I think about AI security, and whatever else I can’t put down.
share: camera
---
<div class="w">
  <h1>Blog</h1>
  <p class="lead">What I think about AI security, and whatever else I can’t put down.</p>
  <div class="list">
  {%- assign pinned = site.pages | where: "pinned", true %}
  {%- assign all = pinned | concat: site.posts %}
  {% for p in all %}
    <article class="row pair">
      <a class="shot" href="{{ p.url }}" tabindex="-1" aria-hidden="true">{% include art.html name=p.art alt="" %}</a>
      <div>
        <h2><a href="{{ p.url }}">{{ p.title }}</a></h2>
        <p>{{ p.description }}</p>
        <p class="meta">{% if p.draft %}<b>Draft</b>, only on this computer{% else %}<time datetime="{{ p.date | date_to_xmlschema }}">{{ p.date | date: "%B %-d, %Y" }}</time>{% endif %}<br>{% if p.pinned %}{{ p.minutes }}{% else %}{{ p.content | minutes }}{% endif %} minute read</p>
      </div>
    </article>
  {% endfor %}
  </div>
</div>
