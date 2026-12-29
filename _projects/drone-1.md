---
title: Drone 1
slug: drone-1
layout: project
status: shipped
year: 2024
role: Co-builder & test pilot (with Emmanuel Ngarukiyimana)
summary: Fixed-wing foam RC aircraft — five dawn test days from a high thrust-line failure to straight taxi, RF range fixes, structural rebuilds, and the balance lessons that led to flight.
stack: [rc-plane, aerodynamics, prototyping, foam, radio-control]
cover: /assets/img/projects/drone-1.webp
repo:
demo:
image:
  path: /assets/img/og/project-drone-1.jpg
  alt: "Drone 1, a fixed-wing foam RC aircraft"
featured: true
featured_order: 2
category: Personal Projects
---

Drone 1 is a hand-built fixed-wing remote-controlled aircraft: white foam airframe, V-tail ruddervators, ailerons, scavenged DC motors, and lithium-ion packs. The project started as a spark after seeing Zipline hardware on a school trip, became real when Emmanuel Ngarukiyimana began the build, and was proven (and broken) across five consecutive July mornings in 2024.

<div class="project-shots">
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/drone-1/drone_shot_1.webp" alt="Drone 1 airframe overview" width="1600" height="1200" loading="eager" decoding="async">
    <figcaption>Airframe overview after the redesign week</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/drone-1/build_5.webp" alt="Drone 1 on the bench during build" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Bench build — foam, wood braces, and control wiring</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/drone-1/day_2of2.webp" alt="Rear motor mount and aluminum propeller" width="1600" height="1199" loading="lazy" decoding="async">
    <figcaption>Day Two: motor moved aft with an aluminum propeller</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/drone-1/day_5of3.webp" alt="Drone 1 in later flight" width="1600" height="890" loading="lazy" decoding="async">
    <figcaption>Later flight after the five-day campaign</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/drone-1/group-sunrise.webp" alt="Team with Drone 1 at sunrise" width="1600" height="1200" loading="lazy" decoding="async">
    <figcaption>Sunrise testing with Emmanuel</figcaption>
  </figure>
</div>

## Design snapshot

| Area | Choice |
|------|--------|
| Layout | Fixed-wing, V-tail (ruddervators) + ailerons |
| Structure | Foam fuselage/wings, wooden braces and an inner beam after failures |
| Propulsion | Brushed/geared thrust motor; plastic then aluminum propeller |
| Thrust line | Day 1 top-mounted → Day 2+ rear / pusher |
| Control | Two-channel 27–49 MHz radio; ailerons opposite-polarity parallel, ruddervators same-polarity parallel |
| Gear | Metal rods + wheels; plastic supports replaced with wood |

## Test week at a glance

| Day | Date | Main change | Result | Main problem |
|-----|------|-------------|--------|--------------|
| 1 | Mon 1 Jul | Motor on top | Taxied; nose-dive tendency; motor tore off | High thrust line; unbalanced prop |
| 2 | Tue 2 Jul | Motor aft, aluminum prop, wooden rear supports | Smooth taxi; brief liftoff | Prop strike / motor detach on tilt |
| 3 | Wed 3 Jul | Mid-body braces after break | Smooth second test | Crooked nose wheel; burnt switch |
| 4 | Thu 4 Jul | Antenna extend, gear/wing support, cliff attempt | Range 10 m → 100 m+; rear snapped | Steep rotation; flight loads |
| 5 | Fri 5 Jul | Inner beam; nose support forward | Straight taxi | No clean liftoff (CG aft of lift) |

## What the design taught us

1. **Thrust placement** dominates pitch behaviour under power.
2. **Load paths** must be designed before you ask foam to fly, not after.
3. **Millimetres of alignment** (especially nose gear) write the entire ground track.
4. **RF basics** (antenna length) can be a 10× capability change.
5. **Balance** (CG vs centre of lift) eventually matters more than packing more cells.

The nine-part series below is the full narrative — origin, co-builder shoutout, build notes, each test day, and the distilled lessons. Drone 1 did eventually fly; the logs are how we earned that flight.
