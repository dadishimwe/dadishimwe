---
title: Vision-guided teleop arm
slug: vision-guided-teleop-arm
layout: project
status: active
year: 2026
role: Builder (weekend side project)
summary: Remote vision-guided teleoperated servo rig — Lattice Flask HUD, fisheye CSI, Twingate, and OpenCV motion TRACK on a three-joint bench build.
stack: [raspberry-pi, pca9685, flask, picamera2, opencv, twingate, systemd, robotics]
cover: /assets/img/projects/vision-guided-teleop-arm.webp
repo: https://github.com/dadishimwe/robotic-arm
demo:
image:
  path: /assets/img/og/project-teleop.jpg
  alt: "Three-joint teleoperated servo rig"
featured: false
mermaid: true
category: Personal Projects
---

A **fun side detour** after the [five-servo arm](/projects/robotic-arm/) MG996R mix-up: a three-degree-of-freedom bench rig you drive over the network like a tiny targeting station. Continuous rotation on the base, positional shoulder (MG90S) and elbow, live fish-eye video, click-to-aim, and optional motion TRACK — not a finished weapon, not the original five-joint story.

Built across **12–13 December 2026** (about two days). Same GitHub repo as the arm experiments; this page is the **teleop / HUD** narrative only.

<div class="project-shots">
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/rcarm-setup.webp" alt="Three-joint teleop rig with Raspberry Pi and servos on the bench" width="1600" height="1200" loading="eager" decoding="async">
    <figcaption>Bench rig — Pi 4, PCA9685, three active joints</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/rcarm-fisheye.webp" alt="Fish-eye CSI camera on the arm" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Fish-eye OV5647 optic mounted for wide-field aiming</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/rcarm-night-vision.webp" alt="HUD live feed showing the control interface" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Lattice-style HUD with live MJPEG (NoIR colour cast in daylight)</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/robotic-arm/rcarm-setup-back.webp" alt="Rear wiring view of the bench setup" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Power and ground — separate servo supply, shared logic ground</figcaption>
  </figure>
</div>

## Joints (active)

| Channel | Joint | Actuator | Mode |
|---------|--------|----------|------|
| 0 | Base | MG996R | Continuous rotation (pan) |
| 1 | Shoulder | MG90S | Positional |
| 2 | Elbow | Positional | Positional |

## Stack

| Piece | Role |
|-------|------|
| [Flask](https://flask.palletsprojects.com/) | Operator HUD + REST API |
| [PCA9685](https://learn.adafruit.com/16-channel-pwm-servo-driver-with-raspberry-pi/overview) | 50 Hz servo PWM |
| **picamera2** | CSI MJPEG, snapshots, TRACK frames |
| [Twingate](https://www.twingate.com/docs/) | Remote access without exposing the Pi |
| [OpenCV](https://opencv.org/) | Motion center-lock **TRACK** (optional) |
| **systemd** | `arm-control` always-on service |

```mermaid
flowchart TB
  op[Operator phone / laptop] -->|Twingate| hud[Flask HUD :5000]
  hud --> pca[PCA9685]
  hud --> cam[picamera2]
  cam --> cv[OpenCV TRACK]
  cv --> aim[Short burst aim]
  pca --> rig[3-DOF rig]
```

## Safety (MVP)

- **ARMED** gate before motion  
- **E-STOP** cuts PWM and clears TRACK  
- TRACK: kill switch, base cooldown, same-direction cap (no endless spin)  
- **CAM OFF** closes the sensor; IR LED boards on the camera may stay lit unless unplugged  

## Status (Dec 2026)

| Area | Status |
|------|--------|
| Remote HUD over Twingate | Working |
| CAM ON/OFF + gallery | Working |
| Click-to-aim | Working |
| Motion TRACK | Working (needs `python3-opencv`) |
| Five-joint metal arm | **Separate project** — paused |

## Origin story

The pivot is documented in the main arm series:

- [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/)  
- [Buying servos: CR vs positional](/posts/robotic-arm-buying-servos-guide/)  

## Series (this project)

Posts use `series: vision-guided-teleop-arm`:

1. [Two days to a remote targeting HUD](/posts/vision-guided-teleop-two-day-hud/)  