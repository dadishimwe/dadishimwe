---
title: "The first movement: testing the wrist"
date: 2026-12-08 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, servos, pca9685, raspberry-pi]
project: robotic-arm
series: robotic-arm
image:
  path: /assets/img/thumbs/robotic-arm-robotic_arm_2.webp
  alt: "Robotic arm gripper and wrist servo"
author: dadishimwe
permalink: /posts/robotic-arm-wrist-test/
summary: >-
  One servo, one buck, one PWM channel — the wrist moved, then pulse-width experiments got weird.
---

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

**Previous:** [Pi talking to the PCA9685](/posts/robotic-arm-i2c/)

**Next:** [When the motor doesn’t behave](/posts/robotic-arm-servo-behaviour/)
