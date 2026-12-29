---
title: "Buying MG996R and friends: continuous rotation vs positional"
date: 2026-12-12 18:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, servos, pca9685, raspberry-pi]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-rcarm-setup.jpg
  thumb: /assets/img/thumbs/robotic-arm-rcarm-setup.webp
  alt: "Bench setup with Raspberry Pi and servo driver"
author: dadishimwe
permalink: /posts/robotic-arm-buying-servos-guide/
summary: >-
  Listing keywords, a 30-second bench test, and when continuous rotation is actually what you want.
---

If you are shopping for MG996R-class servos for a robotic arm, the spec that matters is not only torque. It is whether the unit is **positional** (angle + hold) or **continuous rotation** (spin forever while powered).

I learned that the expensive way on the [main arm project](/projects/robotic-arm/). This post is the guide I wish I had before checkout.

## Listing red flags

| You want positional | Be careful if the listing says… |
|---------------------|----------------------------------|
| Joint angles, grippers, elbows | **360°**, **continuous rotation**, **CR**, **robot wheel**, **no limit** |
| Standard “RC servo” for rudder/horn | Same SKU with **metal gear** only — gear type does not imply positional |

MG996R is a *family* name. Vendors mix positional and CR versions in the same photos.

## Thirty-second bench test (PCA9685 or servo tester)

1. Power the servo from a proper supply — **not** the Pi 5V pin.  
2. Send a **center/stop** pulse (~1500 µs at 50 Hz).  
3. Nudge to ~1300 µs, then ~1700 µs, then back to center.

**Positional:** horn moves a bit and **stops** at each step; at center it holds.  
**Continuous rotation:** horn **keeps rotating** while the pulse stays away from center; speed changes with pulse width.

If it spins endlessly on a fixed non-center pulse, do not put it on an elbow and expect degrees.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-setup.webp" alt="Raspberry Pi robotic bench with PCA9685 and servos" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Same bench stack — Pi logic, PCA9685 PWM, servo power on its own rails</figcaption>
</figure>

```mermaid
flowchart TB
  pulse[Pulse applied] --> hold{Horn stops at target?}
  hold -->|yes| pos[Positional — joints OK]
  hold -->|no, keeps spinning| cr[Continuous rotation — pan/wheels only]
```

## When continuous rotation is correct

For my side build I **wanted** CR on the base: endless pan without a 180° dead zone. Shoulder and elbow stayed positional (MG90S-class). That maps cleanly to software: Back/Stop/Forth on channel 0, angles on channels 1–2.

## Where this detour went

The two-day HUD sprint — camera, [Twingate](https://www.twingate.com/) remote access, motion TRACK — lives under a separate project, not as a chapter of the five-servo arm:

**[Vision-guided teleop arm](/projects/vision-guided-teleop-arm/)** · [Two days to a remote targeting HUD](/posts/vision-guided-teleop-two-day-hud/)

The original arm journal continues when I verify positional units joint by joint.

---

**Previous:** [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/)

**Next:** [Vision-guided teleop arm project hub](/projects/vision-guided-teleop-arm/)