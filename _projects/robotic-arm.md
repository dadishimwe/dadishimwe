---
title: Raspberry Pi robotic arm
slug: robotic-arm
layout: project
status: active
year: 2026
role: Builder (ongoing)
summary: Five-servo MG996R arm controlled by a Raspberry Pi 4 and PCA9685 — power architecture, I²C, and the hunt for reliable positional control.
stack: [raspberry-pi, pca9685, python, flask, servos, robotics]
cover: /assets/img/projects/robotic-arm.webp
hide_cover: true
repo: https://github.com/dadishimwe/robotic-arm
demo:
image:
  path: /assets/img/og/robotic-arm-robotic_arm1.jpg
  alt: "Five-servo robotic arm on the bench"
featured: true
featured_order: 3
mermaid: true
category: Personal Projects
---

An ongoing engineering project: a five-joint robotic arm driven by Tower Pro MG996R DIGI high-torque servos, a Raspberry Pi 4 as the brain, and a PCA9685 16-channel PWM driver for servo signals. External 12V power, fused distribution, and LM2596 bucks feed the motors — the Pi never supplies servo current.

**Journal window so far:** 5–11 December 2026. Hardware is assembled and talking over I²C; **positional control is not yet verified.** The software still carries continuous-rotation assumptions that do not match the intended servos.

<div class="project-shots">
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/robotic_arm1.webp" alt="Five-servo robotic arm on the bench with Pi and PCA9685 nearby" width="1600" height="1200" loading="eager" decoding="async">
    <figcaption>Arm laid out for wiring — base through gripper, Pi and PCA9685 in the background</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/robotic_arm_2.webp" alt="Robotic arm close-up with MG996R servos and metallic gripper" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Cleaner arm-only view — five MG996R joints and silver gripper</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/all_items.webp" alt="Full kit layout: arm, Raspberry Pi, PCA9685, PowerHub, bucks, and 12V supply" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Kit layout — arm, Pi, PCA9685, PD-5F, bucks, S-120-12 (ESP32 on the table is an alternate under consideration, not the active controller)</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/rpi4_lms.webp" alt="Raspberry Pi 4 wired to PCA9685 over I2C" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Control stack — Pi 4 logic to PCA9685 over I²C</figcaption>
  </figure>
</div>

## Joints

| # | Joint | Role |
|---|--------|------|
| 1 | Base | Rotation of the arm |
| 2 | Shoulder | Lift / lower the main arm |
| 3 | Elbow | Bend / extend |
| 4 | Wrist | End-section orientation |
| 5 | Gripper | Open / close |

## Hardware

| Component | Purpose |
|-----------|---------|
| Raspberry Pi 4 | Main computer |
| PCA9685 16-ch PWM | Servo control signals |
| 5 × MG996R DIGI | Joint actuators |
| S-120-12 (12V 10A) | Main DC supply |
| 3 × LM2596 bucks | ~6V for servos |
| Powerwerx PD-5F | Fused 12V distribution |

## Power and control

```mermaid
flowchart TB
  mains[Mains AC] --> smps[S-120-12 12V 10A]
  smps --> hub[PD-5F fused hub]
  hub --> buck1[LM2596 ~6V]
  hub --> buck2[LM2596 ~6V]
  hub --> buck3[LM2596 ~6V]
  buck1 --> servos[MG996R power]
  buck2 --> servos
  buck3 --> servos
  pi[Raspberry Pi 4] -->|I2C| pca[PCA9685]
  pca -->|PWM signal| servos
  gnd[Common ground] --- pi
  gnd --- pca
  gnd --- servos
```

The Pi talks to the PCA9685; motors take current from the bucks. Logic ground and servo supply ground must meet.

## Status (as of 11 Dec 2026)

| Area | Status |
|------|--------|
| Mechanical assembly | Five servos installed |
| Pi ↔ PCA9685 I²C | Detected at `0x40` |
| LM2596 calibration | All three reported ~6.0V |
| Single-servo power/signal | Wrist powered and moved |
| Positional hold | **Not verified** |
| Five-joint coordination | Not started |
| Browser app | Exists; continuous-rotation model |
| CAD / digital twin | Planned |

**Open question:** fixed pulse widths (e.g. 1600 µs) sometimes produced repeated 360° turns — wrong for a healthy positional MG996R. Hardware vs software vs interference still unresolved.

**Next milestone:** one servo moves to a commanded position and holds it, via a standalone positional test — then redesign the Flask app around joint angles.

## Roadmap (short)

1. Verify one servo positionally  
2. Test all five individually  
3. Calibrate joint pulse ranges  
4. Redesign software (positional API + UI)  
5. Coordinated poses / sequences + safety limits  
6. CAD assembly and digital-twin path  

## How to read the series

Posts use `series: robotic-arm` (oldest → newest under Related posts):

1. [The beginning](/posts/robotic-arm-beginning/)  
2. [Powering the arm](/posts/robotic-arm-power/)  
3. [Getting a Raspberry Pi and PCA9685 to move the first servo](/posts/robotic-arm-i2c/)  
4. [When an MG996R spins instead of holding position](/posts/robotic-arm-servo-behaviour/)  
5. [Raspberry Pi or ESP32 for a robotic arm, and a better servo test](/posts/robotic-arm-controller-choice/)  
6. [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/) — *side detour*  
7. [Buying servos: CR vs positional](/posts/robotic-arm-buying-servos-guide/) — *side detour*  

The weekend **vision-guided teleop** HUD (camera, [Twingate](https://www.twingate.com/), OpenCV TRACK) is a **separate project**, not chapter nine of this five-servo build: [Vision-guided teleop arm](/projects/vision-guided-teleop-arm/).
