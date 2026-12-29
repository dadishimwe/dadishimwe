---
title: "Two days to a remote targeting HUD"
date: 2026-12-13 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, flask, opencv, pca9685]
project: vision-guided-teleop-arm
series: vision-guided-teleop-arm
mermaid: true
image:
  path: /assets/img/og/robotic-arm-rcarm-night-vision.jpg
  thumb: /assets/img/thumbs/robotic-arm-rcarm-night-vision.webp
  alt: "Live optic feed on the Lattice-style arm control HUD"
author: dadishimwe
permalink: /posts/vision-guided-teleop-two-day-hud/
summary: >-
  A weekend side build — Flask HUD, fisheye CSI, Twingate, and OpenCV motion TRACK on a three-joint rig.
---

*Friday–Saturday, 12–13 December 2026 · side project spun off the [robotic arm](/projects/robotic-arm/) servo mix-up*

I did not set out to ship a product. I wanted a **remote pan–tilt toy** I could arm from my phone, see through a real camera, and maybe nudge toward motion without the base spinning in circles. Two days later it had a name that sounds boring on purpose: a **vision-guided teleoperated servo arm**.

Context for the pivot: [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/) and [the buyer’s guide](/posts/robotic-arm-buying-servos-guide/).

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-setup.webp" alt="Three-joint bench rig with Raspberry Pi and camera" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Day one hardware — CR base, positional shoulder/elbow, Pi 4, PCA9685</figcaption>
</figure>

## What shipped in forty-eight hours

| Layer | Choice |
|-------|--------|
| Brain | Raspberry Pi 4 |
| PWM | [PCA9685](https://learn.adafruit.com/16-channel-pwm-servo-driver-with-raspberry-pi/overview) @ I²C `0x40` |
| UI | [Flask](https://flask.palletsprojects.com/) “Lattice” HUD — ARMED gate, E-STOP, gamepad-friendly layout |
| Optic | **picamera2**, OV5647 fish-eye (NoIR night-vision module — pink indoors) |
| Remote | [Twingate](https://www.twingate.com/docs/) — no port-forward on `:5000` |
| Tracking | [OpenCV](https://opencv.org/) motion center-lock (**TRACK**), off by default + kill switch |
| Always-on | `systemd` `arm-control` unit |

Code: [github.com/dadishimwe/robotic-arm](https://github.com/dadishimwe/robotic-arm) (same repo; this project is the **teleop** story, not the five-joint arm).

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-setup-back.webp" alt="Rear view of wiring and Pi on the bench" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Back of the bench — where “shared ground” stops being theoretical</figcaption>
</figure>

## Operator workflow

1. Reach the Pi over **Twingate** (Resource on LAN IP, port 5000).  
2. Unlock with operator token; leave **ARMED** off until intentional.  
3. **CAM ON** for MJPEG; pick resolution (LQ/HQ).  
4. **TARGETING** + click the optic to aim (short base bursts + shoulder nudge).  
5. Optional **TRACK** — follows largest motion blob; anti-spin limits on the CR base.  
6. **CAM OFF** closes the sensor; IR LED boards on the camera module may still glow unless unplugged.

```mermaid
flowchart LR
  phone[Phone over Twingate] --> flask[Flask HUD]
  flask --> pca[PCA9685]
  flask --> cam[picamera2 stream]
  cam --> track[OpenCV TRACK optional]
  track --> aim[Short base pulses]
  pca --> joints[Base CR + shoulder/elbow]
```

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-fisheye.webp" alt="Fish-eye camera module mounted on the rig" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Fish-eye CSI module — wide view for aiming, heavy magenta cast under room lights</figcaption>
</figure>

## Camera reality check

The “night vision” fish-eye is **NoIR**: fine for motion in the dark; **purple/pink** under normal lights. TRACK uses frame differencing, so it still works; colour-based fly detection would not be my first move on this lens.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/rcarm-night-vision.webp" alt="HUD screenshot showing live fisheye feed with pink color cast" width="1600" height="1200" loading="lazy" decoding="async">
  <figcaption>Live HUD — optic label shows OV5647; CAM OFF actually closes the sensor to cut heat</figcaption>
</figure>

## Safety habits I kept

- **ARMED** is a permission gate — disarm cuts motion.  
- **E-STOP** drops PWM and clears **TRACK**.  
- Idle auto-disarm after quiet minutes.  
- TRACK never latches the base; cooldown and same-direction caps so it cannot “hunt” itself into a spin.

## Related projects

- **This hub:** [Vision-guided teleop arm](/projects/vision-guided-teleop-arm/)  
- **Original journal:** [Raspberry Pi robotic arm](/projects/robotic-arm/) (five-servo positional hunt — still paused)

---

**Previous:** [Buying servos: continuous rotation vs positional](/posts/robotic-arm-buying-servos-guide/)

**Hub:** [Vision-guided teleop arm](/projects/vision-guided-teleop-arm/)