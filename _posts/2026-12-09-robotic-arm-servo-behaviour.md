---
title: "When an MG996R spins instead of holding position"
date: 2026-12-09 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, servos, pca9685, control-systems, python, flask]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-robotic_arm_2.jpg
  thumb: /assets/img/thumbs/robotic-arm-robotic_arm_2.webp
  alt: "MG996R servos on the robotic arm"
author: dadishimwe
permalink: /posts/robotic-arm-servo-behaviour/
redirect_from:
  - /posts/robotic-arm-code-review/
summary: >-
  Full rotations under a fixed 1600 µs pulse, and a Flask app that assumed continuous rotation all along.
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

## Reviewing the code

After the wrist tests, I dug into the software I already had: `hardware.py`, `config.py`, `servo_config.json`, `web.py`, and `static/app.js`.

The control model was continuous-rotation shaped. Configuration looked like:

- Back ≈ 1400 µs  
- Stop ≈ 1500 µs  
- Forth ≈ 1600 µs  

The browser UI matched: hold-to-move / latch Back and Forth. That fits a motor where pulse width means **direction and speed**. It does **not** fit a positional joint where pulse width means **angle**.

```mermaid
flowchart LR
  subgraph old [Current app model]
    ui1[Back / Stop / Forth] --> hw1[Pulse as speed or direction]
  end
  subgraph goal [Needed model]
    ui2[Joint angle or position] --> hw2[Pulse as target]
    hw2 --> hold[Servo holds]
  end
```

I do not want to throw away the Flask API, config plumbing, or browser shell. I do need to replace the movement semantics: command **base 90°, shoulder 60°, elbow 120°** — with per-joint calibration — instead of “spin forth for N seconds.”

Until a clean positional hardware test exists, rewriting the whole app is premature. Keep what is useful; change the control contract when the bench proves it.

---

**Previous:** [Getting a Raspberry Pi and PCA9685 to move the first servo](/posts/robotic-arm-i2c/)

**Next:** [Raspberry Pi or ESP32 for a robotic arm, and a better servo test](/posts/robotic-arm-controller-choice/)
