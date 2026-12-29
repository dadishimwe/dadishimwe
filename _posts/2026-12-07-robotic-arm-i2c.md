---
title: "Getting a Raspberry Pi and PCA9685 to move the first servo"
date: 2026-12-07 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, pca9685, i2c, electronics, servos]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-rpi4_lms.jpg
  thumb: /assets/img/thumbs/robotic-arm-rpi4_lms.webp
  alt: "Raspberry Pi 4 wired to PCA9685"
author: dadishimwe
permalink: /posts/robotic-arm-i2c/
redirect_from:
  - /posts/robotic-arm-wrist-test/
summary: >-
  I²C wiring, a missing /dev/i2c-1 scare, the PCA9685 at 0x40, and a first wrist movement that raised new questions.
---

With power architecture sketched, the next gate was communication: the Pi configures the PCA9685 over I²C; the chip then generates the servo PWM edges.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rpi4_lms.webp" alt="Raspberry Pi 4 with case open connected to PCA9685 over jumper wires" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Pi 4 (case open) to PCA9685 — logic and I²C only; servo power stays external</figcaption>
</figure>

## Pin map

| Raspberry Pi (physical) | PCA9685 |
|-------------------------|---------|
| Pin 1 — 3.3V | VCC |
| Pin 3 — GPIO2 / SDA | SDA |
| Pin 5 — GPIO3 / SCL | SCL |
| Pin 9 — GND | GND |

```mermaid
flowchart LR
  pi[Pi 4] -->|SDA SCL 3V3 GND| pca[PCA9685 @ 0x40]
  pca -->|PWM channels| servoHdr[Servo headers]
```

## The first `i2cdetect`

```bash
sudo i2cdetect -y 1
```

The first run complained that `/dev/i2c-1` was missing. That was confusing — until I listed what was actually there:

`/dev/i2c-1`, `/dev/i2c-20`, `/dev/i2c-21`

A retry showed the PCA9685 at address **`0x40`**. Small line of terminal output; large milestone. The Pi could see the PWM controller. Servo behaviour could become a real experiment instead of a guess about wiring.

## First movement: the wrist

I finally tested a motor — the wrist only. Five joints at once would have mixed too many unknowns.

## Setup

- Red → LM2596 OUT+ (~6V)  
- Brown → LM2596 OUT−  
- Buck negative also tied to PCA9685 GND  
- Orange → a PCA9685 PWM channel  

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/robotic_arm_2.webp" alt="Robotic arm showing wrist and gripper with MG996R servos" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Wrist and gripper end of the arm — the first joint under test</figcaption>
</figure>

After checking connections, the wrist opened successfully. That was real progress: external power + signal path worked for one actuator.

## Then the pulse widths

I tried values around 1475, 1500, 1525, and 1600 µs. I expected positional hops — move to a target, hold. What I saw was messier: direction changes, continuous-looking motion, stops that did not match a clear angle map.

That raised the question that still drives the project: **is this behaving like a continuous-rotation servo, or is the command path wrong?**

The label says MG996R DIGI High Torque — which should be positional. The bench behaviour did not feel that simple. First movement was both a win and the start of the next investigation.

---

**Previous:** [Powering the arm](/posts/robotic-arm-power/)

**Next:** [When an MG996R spins instead of holding position](/posts/robotic-arm-servo-behaviour/)
