---
title: "Raspberry Pi or ESP32 for a robotic arm, and a better servo test"
date: 2026-12-10 18:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, esp32, pca9685, servos, python, testing]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-pd_5f_and_smps_buck.jpg
  thumb: /assets/img/thumbs/robotic-arm-pd_5f_and_smps_buck.webp
  alt: "Power setup with ESP32 on the bench"
author: dadishimwe
permalink: /posts/robotic-arm-controller-choice/
redirect_from:
  - /posts/robotic-arm-better-test/
summary: >-
  Why I kept the Pi 4 over an ESP32, and the one-servo positional test that comes before any software redesign.
---

Many tutorials online drive arms from Arduino or ESP32 and look “simple.” With positional control still murky, I asked whether I should abandon the Pi.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/pd_5f_and_smps_buck.webp" alt="Power distribution bench with ESP32 board visible" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>ESP32 showed up on the power bench as a possible side path — not because the Pi failed I²C</figcaption>
</figure>

## Why the Pi still makes sense

The PCA9685 generates the servo pulses after I²C configuration. The Pi does **not** need cycle-accurate bit-banging of every edge. We already proved detection at `0x40`. Swapping MCUs would not automatically fix a continuous-rotation mystery or a CR-shaped software model.

```mermaid
flowchart LR
  temptation[ESP32 or Arduino examples] --> ask{Does it fix the real bug?}
  ask -->|PWM timing on Pi| no[No — PCA9685 owns pulses]
  ask -->|positional semantics| soft[Software redesign]
  ask -->|bad servo hardware| hw[Per-servo tests]
```

**Decision:** keep the Raspberry Pi 4. Improve positional tests and software architecture before changing the controller.

Longer term I still want a CAD assembly and a shared joint-position model between simulation and hardware — a lightweight digital twin. That goal also prefers a clean **position** API over platform hopping.

## Starting again with a better test

The project is still ongoing. Power distribution, I²C, and a first wrist motion exist. Reliable positional control does not.

Rather than change five variables at once, I am resetting to a simpler loop.

## Near-term plan

1. One servo on one ~6V buck  
2. Signal on the PCA9685  
3. Common ground confirmed  
4. A **standalone** positional test — outside the Flask UI  
5. Watch: does it reach a target and hold?  

Only after that works do I redesign the main app around joint positions. Then test the other four motors the same way so we know if the 360° behaviour is one bad unit or a systemic issue.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/robotic_arm1.webp" alt="Full robotic arm on the bench as currently assembled" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Where the arm stands now — assembled, wired for experiments, not yet a finished controller story</figcaption>
</figure>

```mermaid
flowchart TB
  s1[Stage 1: one servo holds position] --> s2[Stage 2: all five individually]
  s2 --> s3[Stage 3: joint calibration]
  s3 --> s4[Stage 4: positional Flask or UI redesign]
  s4 --> s5[Stage 5: coordinated poses]
  s5 --> s6[Stage 6: CAD or digital twin]
```

Assembled metal and blinking I²C are not the finish line. A working arm needs predictable, repeatable, safe movement. **Next milestone: one commanded position that holds.** Everything else builds from there.

Hub: [Raspberry Pi robotic arm](/projects/robotic-arm/).

---

**Previous:** [When an MG996R spins instead of holding position](/posts/robotic-arm-servo-behaviour/)

**Next:** [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/)
