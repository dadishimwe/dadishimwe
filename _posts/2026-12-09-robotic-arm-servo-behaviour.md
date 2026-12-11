---
title: "When the motor doesn’t behave as expected"
date: 2026-12-09 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, servos, pca9685, control-systems]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/thumbs/robotic-arm-robotic_arm_2.webp
  alt: "MG996R servos on the robotic arm"
author: dadishimwe
permalink: /posts/robotic-arm-servo-behaviour/
summary: >-
  Fixed 1600 µs and full 360° turns — why that breaks the positional-servo mental model.
---

This was the most confusing stretch so far.

A healthy positional MG996R should move toward a pulse-defined angle and **hold**. In some tests the shaft kept going. The clearest observation: under a fixed **1600 µs** command, the shaft made repeated full rotations instead of settling.

That is not what I expect from a standard positional MG996R.

## Hypotheses (none proven yet)

1. Servo modified or sold as continuous-rotation despite the label  
2. Internal feedback pot damaged or disconnected  
3. Signal / PCA9685 / test setup misbehaving  
4. Another process fighting the PWM channel  

```mermaid
flowchart TB
  pulse[Fixed pulse width e.g. 1600 us] --> expect{Expected MG996R?}
  expect -->|positional| hold[Move to angle and hold]
  expect -->|continuous rotation| spin[Direction or speed while pulse held]
  obs[Observed: repeated 360 turns] --> spin
```

## An important distinction

Leaving a test script running for several seconds does **not** mean the servo should keep travelling for those seconds. For a positional servo, that duration is how long you **maintain** the target pulse. The mechanism should already be at the target and holding.

I also noticed the existing application was built around Back / Stop / Forth — continuous-rotation thinking. So there may be **two** problems: physical behaviour and software model. Neither is closed yet.

---

**Previous:** [First wrist movement](/posts/robotic-arm-wrist-test/)

**Next:** [Reviewing the code](/posts/robotic-arm-code-review/)
