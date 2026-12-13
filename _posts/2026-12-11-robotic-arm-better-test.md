---
title: "Starting again with a better test"
date: 2026-12-11 10:00:00 +0200
categories: [Personal Projects, Robotics]
tags: [robotics, raspberry-pi, servos, python, testing]
project: robotic-arm
series: robotic-arm
mermaid: true
image:
  path: /assets/img/thumbs/robotic-arm-robotic_arm1.webp
  alt: "Robotic arm as it currently stands"
author: dadishimwe
permalink: /posts/robotic-arm-better-test/
summary: >-
  One servo, one buck, a standalone positional script — the next milestone before redesigning the Flask app.
---

The project is still ongoing. Power distribution, I²C, and a first wrist motion exist. Reliable positional control does not.

Rather than change five variables at once, I am resetting to a simpler loop.

## Near-term plan

1. One servo on one ~6V buck  
2. Signal on the PCA9685  
3. Common ground confirmed  
4. A **standalone** positional test — outside the Flask UI  
5. Watch: does it reach a target and hold?  

Only after that works do I redesign the main app around joint positions. Then test the other four motors the same way so we know if the 360° behaviour is one bad unit or a systemic issue.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/robotic-arm/robotic_arm1.webp" alt="Full robotic arm on the bench as currently assembled" width="1600" height="1200" loading="eager" decoding="async">
  <figcaption>Where the arm stands now — assembled, wired for experiments, not yet a finished controller story</figcaption>
</figure>

```mermaid
flowchart TB
  s1[Stage 1: one servo holds position] --> s2[Stage 2: all five individually]
  s2 --> s3[Stage 3: joint calibration]
  s3 --> s4[Stage 4: positional Flask or UI redesign]
  s4 --> s5[Stage 5: coordinated poses]
  s5 --> s6[Stage 6: CAD or digital twin]
```

Assembled metal and blinking I²C are not the finish line. A working arm needs predictable, repeatable, safe movement. **Next milestone: one commanded position that holds.** Everything else builds from there.

Hub: [Raspberry Pi robotic arm](/projects/robotic-arm/).

---

**Previous:** [Pi or ESP32?](/posts/robotic-arm-controller-choice/)

**Next:** [The MG996R mistake](/posts/robotic-arm-continuous-vs-positional-mistake/)
