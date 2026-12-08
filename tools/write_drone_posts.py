#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path

meta = json.load(open("/tmp/drone-image-meta.json"))
p = Path("assets/img/posts/drone-1/day_4of4.webp")
if p.exists():
    w = int(subprocess.check_output(["sips", "-g", "pixelWidth", str(p)]).decode().split(":")[-1])
    h = int(subprocess.check_output(["sips", "-g", "pixelHeight", str(p)]).decode().split(":")[-1])
    meta["day_4of4"]["w"] = w
    meta["day_4of4"]["h"] = h
    meta["day_4of4"]["bytes"] = p.stat().st_size


def fig(stem, alt, caption=None, eager=False):
    m = meta[stem]
    load = 'loading="eager"' if eager else 'loading="lazy"'
    cap = ("\n  <figcaption>" + caption + "</figcaption>") if caption else ""
    return (
        '<figure class="post-figure post-figure--'
        + m["orientation"]
        + '">\n'
        '  <img src="'
        + m["path"]
        + '" alt="'
        + alt
        + '" width="'
        + str(m["w"])
        + '" height="'
        + str(m["h"])
        + '" '
        + load
        + ' decoding="async">'
        + cap
        + "\n</figure>"
    )


def yaml_list(items):
    return "[" + ", ".join(('"' + i + '"' if " " in i else i) for i in items) + "]"


def make_fm(title, date, tags, thumb_stem, alt, summary):
    m = meta[thumb_stem]
    return "\n".join(
        [
            "---",
            'title: "' + title.replace('"', '\\"') + '"',
            "date: " + date,
            "categories: [Personal Projects, Aviation]",
            "tags: " + yaml_list(tags),
            "project: drone-1",
            "series: drone-1",
            "image:",
            "  path: " + m["thumb"],
            '  alt: "' + alt.replace('"', '\\"') + '"',
            "author: dadishimwe",
            "summary: >-",
            "  " + summary,
            "---",
            "",
        ]
    )


def nav(prev, nxt):
    out = ["", "---", ""]
    if prev:
        out += ["**Previous:** [" + prev[1] + "](" + prev[0] + ")", ""]
    if nxt:
        out += ["**Next:** [" + nxt[1] + "](" + nxt[0] + ")", ""]
    return "\n".join(out)


posts_dir = Path("_posts")


def write(name, content):
    (posts_dir / name).write_text(content)
    print("wrote", name)


write(
    "2024-06-25-drone-1-planning-and-building.md",
    make_fm(
        "Before the First Test: Planning and Building Drone 1",
        "2024-06-25 09:00:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "build_1",
        "Drone 1 during the build phase",
        "Fixed-wing RC drone from foam, wood, and scavenged motors: V-tail, dual-channel radio, and a thrust-line decision that would dominate our first test week.",
    )
    + """The five test days in July look sudden if you only see the logs. They stood on weeks of planning and building. Emmanuel had already been working on the airframe for months before we lined up for the first taxi run.

"""
    + fig("build_1", "Early Drone 1 airframe on the bench", "White foam wings and fuselage taking shape.", True)
    + """

## The goal

Build a fixed-wing remote-controlled aircraft from low-cost, easy-to-find materials. Learn how every subsystem works by assembling it ourselves. Get it into the air — or at least understand, with evidence, what was stopping it.

"""
    + fig("build_2", "Build progress on Drone 1", "Low-cost materials, high learning density.")
    + """

## Research and planning

Before cutting foam we had to settle the architecture:

| Decision | Choice | Why it mattered later |
|----------|--------|------------------------|
| Configuration | Fixed-wing with a **V-tail** (ruddervators) and **ailerons** | Pitch and roll without a conventional elevator/rudder split |
| Motor placement | Initially **on top of the fuselage** | Created a high thrust line and nose-down moment under power |
| Control link | Two-channel remote in the **27–49 MHz** range | Simple hardware; wiring had to encode differential aileron motion |
| Power | Lithium-ion packs, tested in sets of **two** and **four** | Thrust and weight changed dramatically with pack count |

"""
    + fig("build_3", "Electronics and structure during assembly", "Receiver, wiring, and the first power switch in the line.")
    + """

## Materials and parts

From the build photos and the hardware we actually used:

- White foam for the wings and fuselage
- Small DC geared motors for the control surfaces, plus a larger motor and propeller for thrust
- A receiver and wiring harness, with a switch in the power line
- Metal-rod landing gear with small wheels, first supported by plastic parts
- Wooden strips for braces, plus glue and tape

"""
    + fig("build_4", "Landing gear and fuselage details", "Plastic supports looked fine — until Day One proved otherwise.")
    + """

## How the control wiring works

With a simple two-channel radio we did not have fancy proportional mixes on the transmitter, so the **wiring did the thinking**:

1. **Ailerons** — motors wired in **parallel with opposite polarity**, so when current flows one aileron goes up while the other goes down. That differential deflection rolls the aircraft.
2. **Ruddervators** — motors wired in **parallel with the same polarity**, so both surfaces move together. On a V-tail, that combined motion is what we used to pitch the nose for liftoff attempts.

It is a crude mixer, but it is honest: every taxi run taught us whether the polarity and throw made sense in the real world.

## Building

"""
    + fig("build_5", "Nearly complete Drone 1 before first tests", "It looked ready. Behaviour was still an open question.")
    + "\n"
    + fig("build_6", "Finished build details before Monday testing", "Foam, wood, motors, and optimism.")
    + """

By the end we had an aircraft that looked ready. Whether it would behave was another matter — and we were about to find out at 06:00 on a Monday.
"""
    + nav(
        ("/posts/drone-1-shoutout-to-emmanuel/", "Part 1 — Shoutout to Emmanuel"),
        ("/posts/drone-1-day-one-motor-on-top/", "Part 3 — Day One: Motor on top"),
    ),
)

write(
    "2024-07-01-drone-1-day-one-motor-on-top.md",
    make_fm(
        "Day One: Motor on Top",
        "2024-07-01 06:00:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "day_1of1",
        "Drone 1 on Day One with motor mounted on top",
        "First taxi tests with a top-mounted motor: forward motion, right-hand pull, nose-dive tendency, and a propeller imbalance that tore the motor off.",
    )
    + """*Monday, 1 July 2024 · 06:00 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

This was never meant to be a flight. The goal was simple **taxiing**: drive Drone 1 along the ground and learn how it handled before we asked it to leave the runway.

## The setup

The motor sat **on top of the fuselage**. Electronics matched the Part 2 wiring: ailerons in parallel with opposite polarity, ruddervators in parallel with the same polarity, two-channel 27–49 MHz radio.

"""
    + fig("day_1of1", "Day One setup with top-mounted motor", "Thrust line sitting high above the centre of mass.", True)
    + "\n"
    + fig("day_1of2", "Drone 1 ready for first taxi runs", "Plastic gear supports and an unproven propeller balance.")
    + """

## What happened

- **Two lithium-ion cells:** the aircraft crept forward.
- **Four cells:** much stronger thrust and higher ground speed.
- **Steering:** it kept curving right. One side of the front-wheel mount looked slightly longer than the other — enough to bias the whole track.
- **Attitude:** it stayed glued to the ground. The mass of the motor above the body did not help.
- **Gear:** plastic supports flexed more than we wanted.
- **Balance:** a slight forward tilt invited a nose dive.
- **End of the morning:** propeller imbalance produced heavy vibration. Vibration tore the motor off its stand and damaged the wing.

"""
    + fig("day_1of3", "Damage after Day One vibration failure", "An unbalanced propeller will find the weakest joint.")
    + """

## Why this happened

With the motor on top, thrust acts along a line **above** the centre of mass. That offset creates a nose-down pitching moment that grows with throttle — exactly the behaviour you feel when the nose tucks under a forward tilt. Add an unbalanced propeller and you inject cyclic loads into a foam stand and glue joints; those joints fail long before the motor does.

## What we learned

1. Thrust **placement** matters as much as thrust **power**.
2. Balance the propeller before you run it hard.
3. Plastic landing-gear supports will not survive a week of taxi tests.
4. Millimetres of asymmetry in the nose gear steer the whole aircraft.

It was obvious we needed a redesign. The motor had to move.
"""
    + nav(
        ("/posts/drone-1-planning-and-building/", "Part 2 — Planning and building"),
        ("/posts/drone-1-day-two-motor-to-the-back/", "Part 4 — Day Two: Motor to the back"),
    ),
)

write(
    "2024-07-02-drone-1-day-two-motor-to-the-back.md",
    make_fm(
        "Day Two: Moving the Motor to the Back",
        "2024-07-02 05:45:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "day_2of1",
        "Drone 1 after moving the motor to the rear",
        "Rear-mounted motor and aluminum propeller transformed taxi behaviour — including a brief liftoff — before a tail-down strike bent the prop.",
    )
    + """*Tuesday, 2 July 2024 · 05:45 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

Validate a major redesign, still as a **taxi** test first.

"""
    + fig("day_2of1", "Day Two aircraft after redesign", "Motor aft, wood where plastic had failed.", True)
    + """

## What we changed

- Motor moved to the **rear** of the fuselage
- Propeller swapped from plastic to **aluminum**, with a slightly different blade shape
- Rear wheel supports upgraded from plastic to **wood** after both rear wheels failed on Day One
- Assorted repairs from the previous morning’s vibration damage

"""
    + fig("day_2of2", "Rear motor mount and aluminum propeller", "Thrust closer to the centreline.")
    + """

## What happened

The morning was a surprise success.

- Moving the motor aft produced a much smoother drive.
- Thrust felt balanced; the aluminum propeller ran cleaner.
- Packs were not fully charged — with two cells the aircraft was sluggish.
- With **four** lithium-ion cells it accelerated hard.
- On the second four-cell run, Drone 1 produced a **brief liftoff**.
- The subsequent tail-down attitude bent the propeller and ripped the motor off its mount. Frustrating — and also proof that we finally had usable thrust and lift.

"""
    + fig("day_2of3", "Taxi testing on Day Two", "Smooth roll, then the first hop.")
    + "\n"
    + fig("day_2of4", "Moment around the brief liftoff", "Evidence that the airframe could produce lift.")
    + "\n"
    + fig("day_2of5", "Aftermath of the propeller strike", "Rear props hate tail-down rotation near the ground.")
    + """

## Why this happened

A rear-mounted motor pushes closer to the aircraft’s longitudinal axis, so you lose most of the high-thrust-line nose-down couple from Day One. A stiffer aluminum propeller holds its shape better under load, which reduces vibration. The hop proved we had enough dynamic pressure and angle for lift — but a rear prop on soft gear has almost no clearance when the nose rises.

## What we learned

1. The redesign was correct: motor position had been the core problem.
2. Log battery state of charge before every run — “four cells” is not the same as “four charged cells.”
3. Tail-down rotation at liftoff will keep punishing a pusher propeller. That problem returned on Day Four.
"""
    + nav(
        ("/posts/drone-1-day-one-motor-on-top/", "Part 3 — Day One"),
        ("/posts/drone-1-day-three-broken-in-half/", "Part 5 — Day Three: Broken in half"),
    ),
)

write(
    "2024-07-03-drone-1-day-three-broken-in-half.md",
    make_fm(
        "Day Three: Broken in Half, Glued Back Together",
        "2024-07-03 06:00:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "day_3of3",
        "Drone 1 structural repairs on Day Three",
        "A mid-fuselage break under taxi loads, a burnt switch, wooden braces on both faces, and a second test that finally rolled smoothly — except for a crooked nose wheel.",
    )
    + """*Wednesday, 3 July 2024 · 06:00 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

Finish Day Two’s repairs and run two tests: confirm taxi behaviour, then watch for new failure modes.

"""
    + fig("day_3of3", "Preparing Day Three repairs and checks", "Foam remembers every hard landing.", True)
    + """

## The plan we did not carry out

We wanted longer wing spars — rods running through the fuselage — to stiffen the wing–body join. We postponed it. Without enough glue and materials, the surgery risked weakening the structure we still needed for taxi work. That decision haunted the next two days.

"""
    + fig("day_3of4", "Wing and fuselage join under review", "The through-body spar stayed on the wish list.")
    + """

## Test one: short and costly

There was already a suspected soft spot mid-fuselage. Taxiing confirmed it.

- A wing tip brushed Emmanuel during a run — the last straw on an overloaded joint.
- The right aileron motor tore free.
- The fuselage cracked halfway through the middle.
- The rear propeller bent.
- The power switch burned out. We had no spare, so we left the circuit as-is for the rest of the morning.

"""
    + fig("day_3of1", "Mid-body structural failure on Day Three", "Wing loads plus a detaching servo found the weakest foam section.")
    + """

## The repair

We took the aircraft home, glued the break, and added **wooden braces above and below** the fracture so the load path was no longer a single glue line. We straightened the propeller and returned to the test area.

"""
    + fig("day_3of5", "Wooden braces across the repair", "Two-sided bracing spreads shear instead of trusting adhesive alone.")
    + """

## Test two: much smoother

The second session was a different aeroplane. Two nearly identical runs: smooth motion and real promise of a clean liftoff later. The remaining villain was the **front wheel**, still crooked, still dragging us into right-hand curves — unacceptable if we ever used a ramp.

"""
    + fig("day_3of6", "Smooth taxi after structural repair", "Proof that the brace worked — and that nose-gear alignment still did not.")
    + """

## Why this happened

Foam is anisotropic in practice: fine in some directions, soft where cuts, glue joints, and concentrated servo loads meet. When an aileron motor ripped free, the wing–fuselage interface dumped that energy into the mid-body. Bracing both faces turns a crack into a reinforced section instead of a hinge.

## What we learned

1. Bring spares — especially switches.
2. Reinforce the mid-fuselage before you chase speed.
3. A braced repair can survive immediate re-test.
4. Keep people clear of wing tips during powered taxi.
"""
    + nav(
        ("/posts/drone-1-day-two-motor-to-the-back/", "Part 4 — Day Two"),
        ("/posts/drone-1-day-four-signal-cliff-broken-back/", "Part 6 — Day Four: Signal, cliff, broken back"),
    ),
)

write(
    "2024-07-04-drone-1-day-four-signal-cliff-broken-back.md",
    make_fm(
        "Day Four: Signal, a Cliff and a Broken Back",
        "2024-07-04 05:30:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "day_4of1",
        "Day Four preparations after physics teacher advice",
        "Antenna extension took radio range from ~10 m to 100 m+, taxi hops kept striking the pusher prop, and a cliff launch snapped the rear fuselage.",
    )
    + """*Thursday, 4 July 2024 · 05:30 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

Verify radio range, clean up taxi behaviour, and attempt a real departure from the ground.

## A visit from the physics teacher

The day before, our physics teacher inspected the aircraft. A few small mechanical tweaks later, we arrived with more confidence and a clearer checklist.

"""
    + fig("day_4of1", "Drone 1 on Day Four after teacher feedback", "Minor changes, bigger ambitions.", True)
    + """

## Range test

On site the aircraft only responded inside roughly a **10-metre** bubble. Extending the antenna transformed it: solid control well **beyond 100 metres**. Without that check, any flight attempt would have been a short, expensive walk.

"""
    + fig("day_4of2", "Antenna and radio range work", "Ten metres versus a hundred is not a detail — it is the whole flight.")
    + """

## Landing gear and wings

The nose gear still refused a straight track, so we added support. The wings looked soft in bending; a little extra bracing made us willing to push harder.

"""
    + fig("day_4of3", "Gear and wing support updates", "Straight roll first, then energy.")
    + """

## Taxi runs

Several runs showed liftoff beginning around **14 metres** of ground roll — but at a steep nose-up angle that drove the **pusher propeller into the ground** again and again. That left two options: build a ramp, or use a small drop-off. We chose the cliff.

## The cliff launch

We staged the aircraft about 14 metres from a small cliff and ran it. It appeared to glide off the edge — then the **rear fuselage snapped in two**. Our working theory: the aft section was heavy relative to the nose, and the body could not carry the new flight loads through a still-weak rear.

"""
    + fig("day_4of4", "Aftermath of the cliff launch structural failure", "Taxi strength is not flight strength.")
    + """

## Why this happened

A steep rotation with a rear propeller is a ground-strike machine. Leaving the cliff added bending and shear the taxi tests never produced. A heavy tail on a foam boom with yesterday’s scars is a hinge waiting for a moment.

## What we learned

1. Always range-test before a flight attempt.
2. Antenna length is not optional RF folklore — it was a 10× capability change.
3. A steep liftoff angle is a balance warning, not only a runway complaint.
4. Structures that survive taxi can still fail the first time they see flight loads.
"""
    + nav(
        ("/posts/drone-1-day-three-broken-in-half/", "Part 5 — Day Three"),
        ("/posts/drone-1-day-five-straight-taxi-no-liftoff/", "Part 7 — Day Five: Straight taxi, no liftoff"),
    ),
)

write(
    "2024-07-05-drone-1-day-five-straight-taxi-no-liftoff.md",
    make_fm(
        "Day Five: Straight Taxi, No Liftoff",
        "2024-07-05 06:00:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "day_5of1",
        "Day Five rebuilt Drone 1 ready for taxi tests",
        "Inner wooden beam and nose-gear fix delivered the first straight taxi runs — and a stubborn no-liftoff mystery pointing at centre-of-mass vs centre-of-lift.",
    )
    + """*Friday, 5 July 2024 · 06:00 CAT · by Emmanuel Ngarukiyimana & Dadi Ishimwe*

## The goal

Rebuild after Thursday’s break and explain why the aircraft still refused a clean departure.

## What we rebuilt

- A **wooden beam inside the fuselage** after the rear failure
- Front landing-gear support moved **forward** of the nose gear, where it could actually do work
- Longer landing gear later in the day, to buy propeller clearance

"""
    + fig("day_5of1", "Internal wooden beam reinforcement", "Flight loads need a continuous load path, not hope.", True)
    + "\n"
    + fig("day_5of2", "Nose gear support relocated forward", "Millimetres of geometry decide whether you track straight.")
    + """

## The mood

Confidence was high. Wings and body felt better than at any point in the week. Radio behaviour was finally trustworthy. For the first time, Drone 1 **tracked straight**.

## The tests

Multiple runs, consistent results: straight taxi, no clean liftoff. We still believed liftoff wanted a large pitch angle, so we lengthened the gear. Clearance improved; departure did not.

## Our working explanation

The **centre of mass** was likely too far aft of the wing’s **centre of lift**. That mismatch produces a steep nose-up attempt without the rotation and acceleration profile you need to fly away. Power was not the scarce resource anymore — **balance** was.

### Experiments for the next campaign

1. Balance the airframe on two fingertips under the wings and mark the CG against the expected lift centre.
2. Shift mass forward (batteries or ballast) and repeat identical taxi runs.
3. Change **one** variable per test and log battery state, wind, and roll distance.
4. Measure wing incidence relative to the fuselage and ruddervator position at full throttle.

"""
    + fig("day_5of4", "Day Five reflection with the rebuilt aircraft", "Straight taxi is a milestone. Liftoff is the next equation.")
    + """

## What we learned

1. Straight taxiing proves structure and steering are finally cooperating.
2. Liftoff is a balance problem as much as a power problem.
3. A falsifiable hypothesis is already progress — it tells you what to measure next.
"""
    + nav(
        ("/posts/drone-1-day-four-signal-cliff-broken-back/", "Part 6 — Day Four"),
        ("/posts/drone-1-five-days-five-lessons/", "Part 8 — Five days, five lessons"),
    ),
)

write(
    "2024-07-12-drone-1-five-days-five-lessons.md",
    make_fm(
        "Five Days, Five Lessons",
        "2024-07-12 10:00:00 +0200",
        ["drone", "rc-plane", "aerodynamics", "prototyping"],
        "group-sunrise",
        "Drone 1 team at sunrise after the test week",
        "Five July mornings distilled: thrust placement, structural load paths, alignment, RF basics, and balance over brute power — plus the note that Drone 1 did eventually fly.",
    )
    + """Five mornings. Five test days. Three major mechanical redesigns. A lot of glue. This post is the index I want when the next airframe starts.

"""
    + fig("group-sunrise", "Team with Drone 1 around the test week", "Early light, foam dust, and a longer antenna than we started with.", True)
    + "\n"
    + fig("drone_shot_1", "Drone 1 airframe overview", "The shape of a week’s worth of arguments with physics.")
    + "\n"
    + fig("drone_shot_2", "Another view of the finished test article", "Not pretty. Documented.")
    + """

## The five lessons

1. **Thrust placement decides the pitch story.** Motor on top pushed the nose down (Day One). Moving it aft fixed the drive (Day Two).
2. **Strength must follow the loads.** Mid-body failed on Day Three; the rear snapped on Day Four. Double-sided braces and an inner beam addressed the first; the cliff showed what flight energy demands of the second.
3. **Alignment is not a detail.** A few millimetres in the nose-gear mount steered us for days.
4. **Test the basics first.** A range check turned a 10-metre toy into a 100-metre aircraft.
5. **Balance beats raw power.** We had thrust enough to hop; CG versus lift still owed us a clean flyaway.

## What went well

- We repaired and re-tested within a day instead of shelving the project.
- The design improved monotonically: by Day Five we had straight taxi.
- Two builders with different instincts caught different failure modes.

## What I would do differently

- Keep a proper test sheet: battery charge, wind, temperature, roll distance, anomalies.
- Balance the propeller before every hard run.
- Install the through-body spar earlier (the Day Three plan we deferred).
- Design a ramp or measured runway before improvising a cliff.

## What came next

It eventually did fly. The week’s value was not only that flight — it was the sequence of falsified assumptions that made later flights less mysterious.

"""
    + fig("day_5of3", "Later flight success after the five-day campaign", "The logs were the real deliverable; flight was the confirmation.")
    + """

## Thanks

To **Emmanuel Ngarukiyimana**, who started it. To our physics teacher, whose walkaround sharpened the Day Four checklist. To foam, wood, and every switch that burned so we would remember spares.

*End of the Drone 1 origin series — related posts stay linked from the [project page](/projects/drone-1/).*
"""
    + nav(("/posts/drone-1-day-five-straight-taxi-no-liftoff/", "Part 7 — Day Five"), None),
)

print("all posts written")
