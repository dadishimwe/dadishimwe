---
title: "Reviewing the code: discovering the bigger problem"
date: 2026-12-10 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, python, flask, servos, control-systems]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/thumbs/robotic-arm-robotic_arm1.webp
  alt: "Robotic arm project on the bench"
author: dadishimwe
permalink: /posts/robotic-arm-code-review/
summary: >-
  The Flask app assumed continuous rotation — Back, Stop, Forth — not joint positions.
---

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

**Previous:** [When the motor doesn’t behave](/posts/robotic-arm-servo-behaviour/)

**Next:** [Pi or ESP32?](/posts/robotic-arm-controller-choice/)
