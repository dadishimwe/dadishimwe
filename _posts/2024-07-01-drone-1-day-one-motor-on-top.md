---
title: "Day One: Motor on Top"
date: 2024-07-01 06:00:00 +0200
categories: [Personal Projects, Aviation]
tags: [drone, rc-plane, aerodynamics, prototyping]
project: drone-1
series: drone-1
image:
  path: /assets/img/og/drone-day_1of1.jpg
  thumb: /assets/img/thumbs/drone-day_1of1.webp
  alt: "Drone 1 on Day One with motor mounted on top"
author: dadishimwe
permalink: /posts/drone-1-day-one-motor-on-top/
summary: >-
  First taxi tests with a top-mounted motor: forward motion, right-hand pull, nose-dive tendency, and a propeller imbalance that tore the motor off.
---
*Monday, 1 July 2024 · 06:00 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

This was never meant to be a flight. The goal was simple **taxiing**: drive Drone 1 along the ground and learn how it handled before we asked it to leave the runway.

## The setup

The motor sat **on top of the fuselage**. Electronics matched the Part 2 wiring: ailerons in parallel with opposite polarity, ruddervators in parallel with the same polarity, two-channel 27–49 MHz radio.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/day_1of1.webp" alt="Day One setup with top-mounted motor" width="1600" height="905" loading="eager" decoding="async">
  <figcaption>Thrust line sitting high above the centre of mass.</figcaption>
</figure>
<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/day_1of2.webp" alt="Drone 1 ready for first taxi runs" width="1600" height="1202" loading="lazy" decoding="async">
  <figcaption>Plastic gear supports and an unproven propeller balance.</figcaption>
</figure>

## What happened

- **Two lithium-ion cells:** the aircraft crept forward.
- **Four cells:** much stronger thrust and higher ground speed.
- **Steering:** it kept curving right. One side of the front-wheel mount looked slightly longer than the other — enough to bias the whole track.
- **Attitude:** it stayed glued to the ground. The mass of the motor above the body did not help.
- **Gear:** plastic supports flexed more than we wanted.
- **Balance:** a slight forward tilt invited a nose dive.
- **End of the morning:** propeller imbalance produced heavy vibration. Vibration tore the motor off its stand and damaged the wing.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/drone-1/day_1of3.webp" alt="Damage after Day One vibration failure" width="1600" height="1198" loading="lazy" decoding="async">
  <figcaption>An unbalanced propeller will find the weakest joint.</figcaption>
</figure>

## Why this happened

With the motor on top, thrust acts along a line **above** the centre of mass. That offset creates a nose-down pitching moment that grows with throttle — exactly the behaviour you feel when the nose tucks under a forward tilt. Add an unbalanced propeller and you inject cyclic loads into a foam stand and glue joints; those joints fail long before the motor does.

## What we learned

1. Thrust **placement** matters as much as thrust **power**.
2. Balance the propeller before you run it hard.
3. Plastic landing-gear supports will not survive a week of taxi tests.
4. Millimetres of asymmetry in the nose gear steer the whole aircraft.

It was obvious we needed a redesign. The motor had to move.

---

**Previous:** [Part 2 — Planning and building](/posts/drone-1-planning-and-building/)

**Next:** [Part 4 — Day Two: Motor to the back](/posts/drone-1-day-two-motor-to-the-back/)
