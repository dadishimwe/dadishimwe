---
title: "The MG996R mistake: when ‘positional’ keeps spinning"
date: 2026-12-12 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, servos, pca9685, raspberry-pi]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-rcarm-setup-side.jpg
  thumb: /assets/img/thumbs/robotic-arm-rcarm-setup-side.webp
  alt: "Side view of the smaller three-joint bench build"
author: dadishimwe
permalink: /posts/robotic-arm-continuous-vs-positional-mistake/
summary: >-
  A fun side detour — my MG996Rs acted like continuous rotation, so I stopped fighting five joints and pivoted.
---

The [five-servo arm project](/projects/robotic-arm/) was supposed to be positional joints: command an angle, hold it, repeat. After [When the motor doesn’t behave](/posts/robotic-arm-servo-behaviour/), I still did not have a clean answer. Some units would **keep turning** under a fixed pulse instead of moving and stopping.

That is not how a standard positional MG996R is supposed to work.

## Side project, not a rewrite

This was a **side detour**, not me abandoning the original arm story. I shrank the problem: a three-joint bench rig (continuous-rotation base, positional shoulder and elbow) and a web HUD I could drive from the couch. The repo still lives at [robotic-arm on GitHub](https://github.com/dadishimwe/robotic-arm), but the **vision-guided teleop build** is documented as its own project: [Vision-guided teleop arm](/projects/vision-guided-teleop-arm/).

The mistake on the big arm was simpler than I wanted it to be: I had bought or received servos that behaved like **continuous rotation (CR)** while the whole plan assumed **positional** horns.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-setup-side.webp" alt="Side view of Pi, PCA9685, and servos on the bench" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>The smaller rig — same Pi and PCA9685, fewer joints to debug at once</figcaption>
</figure>

## What I expected vs what happened

| Mental model | Pulse held | Horn should… |
|--------------|------------|--------------|
| Positional | ~1500 µs “stop” / angle pulse | Move toward a angle, then **hold** |
| Continuous rotation | Offset from center pulse | **Spin** at speed while pulse stays |

When I held ~1600 µs and watched repeated full turns, my brain filed that under CR behaviour — even when the bag still said MG996R.

```mermaid
flowchart LR
  buy[Buy MG996R for angles] --> wire[Wire five joints]
  wire --> test[Fixed pulse test]
  test --> spin[Keeps spinning]
  spin --> pivot[Pivot: use CR on base only]
  pivot --> teleop[Separate teleop HUD project]
```

## Why I stopped calibrating blindly

Calibrating “min_us / max_us” for five mystery spinners would have burned days and told me nothing about the **gripper/wrist** I still care about on the full arm. The side build let me:

1. Treat one MG996R as an intentional **pan motor** (correct for CR).  
2. Put a known **MG90S** on the shoulder with real angle steps.  
3. Ship software I could use while the five-joint hardware waits for proper servos or tests.

**Next:** a short buyer’s guide so you do not repeat my listing mistake — [Buying MG996R and friends](/posts/robotic-arm-buying-servos-guide/).

---

**Previous:** [Raspberry Pi or ESP32 for a robotic arm, and a better servo test](/posts/robotic-arm-controller-choice/)

**Next:** [Buying servos: continuous rotation vs positional](/posts/robotic-arm-buying-servos-guide/)