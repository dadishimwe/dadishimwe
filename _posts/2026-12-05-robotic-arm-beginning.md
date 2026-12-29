---
title: "The beginning: building a robotic arm with a Raspberry Pi"
date: 2026-12-05 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, servos, pca9685, python]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-robotic_arm1.jpg
  thumb: /assets/img/thumbs/robotic-arm-robotic_arm1.webp
  alt: "Five-servo robotic arm on the bench"
author: dadishimwe
permalink: /posts/robotic-arm-beginning/
summary: >-
  Why I started a five-servo arm with a Pi 4 and PCA9685 — and why power, not code, was the first real problem.
---

I wanted a project that pulled together mechanics, electronics, and software. The concrete shape: a five-servo robotic arm on a Raspberry Pi 4, with a PCA9685 driving the PWM signals.

On paper it looked straightforward. The arm was assembled, five Tower Pro MG996R DIGI high-torque servos were installed, the Pi and PWM board were on the bench. Connect, write Python, move joints.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/robotic_arm1.webp" alt="Robotic arm with MG996R servos and Pi nearby" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Day-one bench layout — arm, gripper, and control electronics nearby</figcaption>
</figure>

The more I looked at the electronics, the clearer it became that “make five motors move” is not the same as “make five joints controllable.” The first hard problem was **power**. A Pi can talk to motors; it was never meant to feed five high-torque servos.

The kit on the table included a 12V 10A supply and three LM2596 bucks aimed at ~6V for the motors — plus the need for safe distribution and a common ground with the PCA9685.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/all_items.webp" alt="Full robotic arm kit laid out on the workbench" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Full kit — arm, Pi, PCA9685, fused hub, bucks, and the S-120-12 supply</figcaption>
</figure>

I decided to go incrementally: understand power and Pi↔PCA9685 communication before waving all five joints at once. The interesting part of this project would not only be the code — it would be how the systems fit together.

Project hub: [Raspberry Pi robotic arm](/projects/robotic-arm/).

---

**Next:** [Powering the arm](/posts/robotic-arm-power/)
