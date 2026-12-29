---
title: "Powering the arm: more than connecting wires"
date: 2026-12-06 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, servos, power, electronics]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-pd_5f.jpg
  thumb: /assets/img/thumbs/robotic-arm-pd_5f.webp
  alt: "S-120-12 supply and Powerwerx PD-5F hub"
author: dadishimwe
permalink: /posts/robotic-arm-power/
summary: >-
  Separate servo power, fused distribution, buck calibration to ~6V, and why common ground matters for PWM.
---

Servo motors need more respect electrically than I first gave them. Five MG996R units share a control story; they should **not** share the Pi’s 5V rail — and I did not want to assume the PCA9685 board could safely carry every motor’s current through its screw terminals alone.

## Architecture

I used a S-120-12 (12V / 10A), a Powerwerx PD-5F fused PowerHub, and three LM2596 bucks stepping down toward ~6V for the servos.

```mermaid
flowchart LR
  smps[S-120-12 12V] --> pd5f[PD-5F fused hub]
  pd5f --> bucks[LM2596 bucks ~6V]
  bucks --> motors[Servo power red or brown]
  pca[PCA9685] -->|orange PWM| motors
  gnd[Common GND] --- smps
  gnd --- pca
  gnd --- motors
  gnd --- pi[Raspberry Pi]
```

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/pd_5f.webp" alt="S-120-12 power supply connected to Powerwerx PD-5F hub" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>S-120-12 into the PD-5F — fused branches before the bucks</figcaption>
</figure>

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/pd_5f_and_smps_buck.webp" alt="Power supply, PD-5F hub, and LM2596 buck converters" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Hub plus LM2596 modules. The ESP32 on the table is not the active controller — that debate comes later.</figcaption>
</figure>

## Lessons that stuck

- **Signal wire ≠ power wire.** Thin leads that are fine for GPIO are not fine for stall current.  
- **PCA9685 VCC vs V+.** Logic supply and servo supply are different jobs.  
- **Common ground.** PWM needs a shared reference between Pi, PCA9685, and the external servo negative.  
- **Calibrate before load.** All three bucks were brought to about **6.0V** on the meter before trusting them under motion.

What remains open: whether those bucks hold voltage when motors actually move under load, and how we fuse and size conductors for all five at once. For early tests I preferred **one servo on one buck**.

---

**Previous:** [The beginning](/posts/robotic-arm-beginning/)

**Next:** [Pi talking to the PCA9685](/posts/robotic-arm-i2c/)
