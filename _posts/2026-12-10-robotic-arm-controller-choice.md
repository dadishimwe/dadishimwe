---
title: "Raspberry Pi or ESP32? Choosing the right direction"
date: 2026-12-10 18:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, esp32, pca9685]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/thumbs/robotic-arm-pd_5f_and_smps_buck.webp
  alt: "Power setup with ESP32 on the bench"
author: dadishimwe
permalink: /posts/robotic-arm-controller-choice/
summary: >-
  Why I kept the Pi 4 — PCA9685 already owns PWM timing — and parked ESP32 as a temptation, not a fix.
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

---

**Previous:** [Reviewing the code](/posts/robotic-arm-code-review/)

**Next:** [Starting again with a better test](/posts/robotic-arm-better-test/)
