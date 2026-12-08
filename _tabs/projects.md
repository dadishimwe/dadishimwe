---
layout: page
title: Projects
icon: fas fa-code
order: 2
---

<p class="projects-intro">
  Platforms, network infrastructure, open source, and learning builds.
  Filter by status, then open a project for architecture notes and linked posts.
</p>

<div class="project-filters" id="project-filters" role="group" aria-label="Filter projects">
  <button type="button" class="project-filters__chip is-active" data-filter="all">All</button>
  <button type="button" class="project-filters__chip" data-filter="active">Active</button>
  <button type="button" class="project-filters__chip" data-filter="shipped">Shipped</button>
  <button type="button" class="project-filters__chip" data-filter="paused">Paused</button>
  <button type="button" class="project-filters__chip" data-filter="Personal Projects">Personal Projects</button>
  <button type="button" class="project-filters__chip" data-filter="Current Career">Current Career</button>
  <button type="button" class="project-filters__chip" data-filter="Learning">Learning</button>
  <button type="button" class="project-filters__chip" data-filter="Open Source">Open Source</button>
</div>

<div class="project-grid" id="project-grid">
  {% assign projects = site.projects | sort: "year" | reverse %}
  {% for project in projects %}
  <div
    class="project-grid__item"
    data-status="{{ project.status }}"
    data-category="{{ project.category }}"
  >
    {% include project-card.html project=project %}
  </div>
  {% endfor %}
</div>

<script src="{{ '/assets/js/project-filters.js' | relative_url }}" defer></script>
