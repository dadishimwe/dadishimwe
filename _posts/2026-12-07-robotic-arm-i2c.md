---
title: "Getting the Raspberry Pi to talk to the PCA9685"
date: 2026-12-07 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, pca9685, i2c, electronics]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/thumbs/robotic-arm-rpi4_lms.webp
  alt: "Raspberry Pi 4 wired to PCA9685"
author: dadishimwe
permalink: /posts/robotic-arm-i2c/
summary: >-
  I²C wiring, a missing /dev/i2c-1 scare, and the PCA9685 appearing at 0x40.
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

---

**Previous:** [Powering the arm](/posts/robotic-arm-power/)

**Next:** [First wrist movement](/posts/robotic-arm-wrist-test/)
