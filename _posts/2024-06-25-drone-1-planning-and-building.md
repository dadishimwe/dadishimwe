---
title: "Before the First Test: Planning and Building Drone 1"
date: 2024-06-25 09:00:00 +0200
categories: [Personal Projects, Aviation]
tags: [drone, rc-plane, aerodynamics, prototyping]
project: drone-1
series: drone-1
image:
  path: /assets/img/og/drone-build_1.jpg
  thumb: /assets/img/thumbs/drone-build_1.webp
  alt: "Drone 1 during the build phase"
author: dadishimwe
permalink: /posts/drone-1-planning-and-building/
summary: >-
  Fixed-wing RC drone from foam, wood, and scavenged motors: V-tail, dual-channel radio, and a thrust-line decision that would dominate our first test week.
---
The five test days in July look sudden if you only see the logs. They stood on weeks of planning and building. Emmanuel had already been working on the airframe for months before we lined up for the first taxi run.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_1.webp" alt="Early Drone 1 airframe on the bench" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>White foam wings and fuselage taking shape.</figcaption>
</figure>

## The goal

Build a fixed-wing remote-controlled aircraft from low-cost, easy-to-find materials. Learn how every subsystem works by assembling it ourselves. Get it into the air — or at least understand, with evidence, what was stopping it.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_2.webp" alt="Build progress on Drone 1" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Low-cost materials, high learning density.</figcaption>
</figure>

## Research and planning

Before cutting foam we had to settle the architecture:

| Decision | Choice | Why it mattered later |
|----------|--------|------------------------|
| Configuration | Fixed-wing with a **V-tail** (ruddervators) and **ailerons** | Pitch and roll without a conventional elevator/rudder split |
| Motor placement | Initially **on top of the fuselage** | Created a high thrust line and nose-down moment under power |
| Control link | Two-channel remote in the **27–49 MHz** range | Simple hardware; wiring had to encode differential aileron motion |
| Power | Lithium-ion packs, tested in sets of **two** and **four** | Thrust and weight changed dramatically with pack count |

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_3.webp" alt="Electronics and structure during assembly" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Receiver, wiring, and the first power switch in the line.</figcaption>
</figure>

## Materials and parts

From the build photos and the hardware we actually used:

- White foam for the wings and fuselage
- Small DC geared motors for the control surfaces, plus a larger motor and propeller for thrust
- A receiver and wiring harness, with a switch in the power line
- Metal-rod landing gear with small wheels, first supported by plastic parts
- Wooden strips for braces, plus glue and tape

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_4.webp" alt="Landing gear and fuselage details" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Plastic supports looked fine — until Day One proved otherwise.</figcaption>
</figure>

## How the control wiring works

With a simple two-channel radio we did not have fancy proportional mixes on the transmitter, so the **wiring did the thinking**:

1. **Ailerons** — motors wired in **parallel with opposite polarity**, so when current flows one aileron goes up while the other goes down. That differential deflection rolls the aircraft.
2. **Ruddervators** — motors wired in **parallel with the same polarity**, so both surfaces move together. On a V-tail, that combined motion is what we used to pitch the nose for liftoff attempts.

It is a crude mixer, but it is honest: every taxi run taught us whether the polarity and throw made sense in the real world.

## Building

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_5.webp" alt="Nearly complete Drone 1 before first tests" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>It looked ready. Behaviour was still an open question.</figcaption>
</figure>
<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/build_6.webp" alt="Finished build details before Monday testing" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Foam, wood, motors, and optimism.</figcaption>
</figure>

By the end we had an aircraft that looked ready. Whether it would behave was another matter — and we were about to find out at 06:00 on a Monday.

---

**Previous:** [Part 1 — Shoutout to Emmanuel](/posts/drone-1-shoutout-to-emmanuel/)

**Next:** [Part 3 — Day One: Motor on top](/posts/drone-1-day-one-motor-on-top/)
