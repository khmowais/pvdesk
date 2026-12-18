---
order: 30
title: "Solar String Fuses: Sizing, Placement and Fault Protection"
description: "When parallel PV strings need fuses, how to size them against module Isc and maximum series fuse rating, and how to place and inspect string protection."
keywords: "solar string fuse, pv string fusing, string fuse sizing, solar fuse rating, reverse current solar panel, string combiner box fuse"
category: Cables & Protection
image: assets/img/img-600x400-6.jpg
image_alt: "String combiner box with DIN-rail mounted fuses and surge protection on a commercial rooftop"
image_caption: "A string fuse only does its job when it is rated above normal string current and below the module's maximum series fuse rating."
read_time: 7
quick_answer: "Fuse each parallel string when **three or more strings** can feed a fault in one string. Use a gPV fuse rated at least **1.25 × Isc** and no more than the module's **maximum series fuse rating** (often 20–30 A). For a module with 11 A Isc, a 15 A or 16 A gPV fuse is typical; **one or two strings** generally need no string fuses, though DC isolators are still required."
---

## Why a faulted string can be fed by the others

A healthy string drives current forward into the inverter. If one string develops a short circuit or a low-resistance fault, the inverter no longer loads that string, and its voltage collapses. The other parallel strings still have full voltage across them, so they push current backward through the faulted string — current the faulted string's cables, connectors and modules were never designed to carry.

Whether that reverse current is dangerous depends on how many healthy strings are in parallel. With one string on its own, nothing can feed it except its own modules, whose current is limited to Isc. With two strings, one faulted string can be fed by only the other string's Isc, which is usually within its components' ratings. With three or more parallel strings, the sum of the remaining strings' short-circuit currents can exceed the module's maximum series fuse rating (typically 20–30 A for modern crystalline modules). That is the point where string fusing or another listed reverse-current protection method becomes necessary.

:::warning Check the module datasheet first
The fuse rating is bounded on one side by normal string current and on the other by the **maximum series fuse rating** printed on the module datasheet. Never install a fuse larger than that number. If the datasheet does not state it, ask the manufacturer before designing the array.
:::

## Sizing the string fuse

The fuse must pass normal operating current without nuisance blowing, including on hot days when irradiance spikes and the string briefly exceeds STC Isc, and it must clear a fault before the back-fed current damages the module or cable. Standard practice with gPV fuses is:

:::formula
1.25 × Isc ≤ In ≤ maximum series fuse rating
In ≤ 2.4 × Isc is a common upper bound for the faulted string to be protected
:::

Typical gPV string fuse choices for common module short-circuit currents:

| Module Isc | Minimum fuse (1.25 × Isc) | Common gPV fuse | Notes |
| --- | --- | --- | --- |
| 9.0 A | 11.25 A | 12 A or 15 A | Small residential strings |
| 10.5 A | 13.1 A | 15 A | Common 400–450 W range |
| 11.0 A | 13.75 A | 15 A or 16 A | Check holder temperature derating |
| 13.0 A | 16.25 A | 20 A | Needs module max fuse ≥ 20 A |
| 14.0 A | 17.5 A | 20 A | High-current modules |

Worked example. A module has Isc = 11.0 A and a maximum series fuse rating of 25 A. Four strings are paralleled in a combiner box.

- Minimum fuse rating: 1.25 × 11.0 = 13.75 A, so select at least 15 A.
- Maximum by module rating: 25 A.
- Common gPV fuse sizes: 15 A, 16 A, 20 A.
- Choose **15 A or 16 A**; 15 A gives the lower continuous loss and still clears the maximum expected back-feed quickly. Confirm the fuse's derating for enclosure temperature so it does not exceed an acceptable operating current at high ambient temperature.

If the array used only two parallel strings, the fault current from one string into the other would be at most about 11 A, below the modules' series fuse rating, so string fuses would not be mandatory in most codes. Some designers still fit one fuse or a disconnect per string for maintenance and troubleshooting convenience. Never substitute an AC fuse or a DC-rated cartridge of the wrong voltage class: a 600 VDC-rated gPV fuse has a DC interrupting rating and arc-quenching construction that a 250 VAC glass fuse does not.

## Where the fuse goes

Each string fuse belongs in the **positive conductor** of that string, inside a string combiner box or at the array before the paralleling point. Placing the fuse after the strings are joined does nothing: the fault current flows between strings and never passes through the shared conductor.

- **One fuse per string** on the positive leg, with a matching negative busbar (or fused negative in some regulations for certain configurations).
- **Fuse holders** must be rated for the system's maximum DC voltage at the coldest temperature and for the fuse body size, and the holder itself must be touch-safe.
- **IP-rated enclosures** with UV-resistant, temperature-rated cable glands and proper drainage prevent water tracking and corrosion in outdoor combiner boxes.
- **Label each string** at the fuse, the connectors and the inverter end, so a technician can isolate the correct string without guessing.
- **String fuses cannot replace a DC isolator**, a surge protective device or an inverter DC switch. They protect cables and modules from reverse current, not the inverter from all faults.

## Combiner box checks before commissioning

1. Verify every fuse is the specified current and voltage rating, seated fully, and that the holder spring clips grip the fuse end cap. This catches the common error of a 10 A fuse in a 16 A design that will open on the first clear summer day.
2. Check polarity on each string with a DC clamp meter or multimeter before energising the combiner.
3. Measure open-circuit voltage of each string and confirm all strings are within a few volts of each other. A single low string may indicate a wrong string length, a reversed module or a wiring fault.
4. Clamp the current of each string under the same irradiance; large differences point to a fault or shading, not a fuse issue.
5. Torque fuse holder connections and busbar bolts to the manufacturer's values and re-check after the first thermal cycle.
6. Record the fuse type and rating in the commissioning document so replacement uses the same part.

## What happens when a string fuse blows

A blown string fuse is a symptom, not the root cause. Do not simply replace it and energise. Test the affected string for insulation resistance, polarity, connector condition and shorted bypass diodes first. Common causes are water in a connector, a damaged cable from rodents or rooftop work, a failed module junction box, or a fault in the combiner box itself. If only one string fuse in a four-string array opens after years of service, thermal fatigue of a cheap holder is possible, but confirm insulation resistance before re-fusing.

Replacement fuses must match the original type, current rating, DC voltage rating and interrupting capability. A physically smaller fuse with a lower interrupting rating is not interchangeable, and a fuse of a different current rating defeats the design.

## Frequently asked questions

### Do I need string fuses with two strings?

Usually not. One faulted string can only be fed by the other string's short-circuit current, which is normally within its components' ratings. Three or more parallel strings are the common threshold for mandatory per-string fuses, though local code and inverter manufacturer instructions always take priority.

### Can I use a circuit breaker instead of a string fuse?

Some listed DC string breakers are acceptable where the local code permits them and they are rated for the voltage, current and DC interrupting duty. For array string protection, gPV fuses in a combiner box are the most common and simple choice. A DC breaker rated for 600 VDC is not cheap to certify, so do not use an AC breaker for DC fusing.

### What size fuse for a 13 A Isc module?

Minimum 1.25 × 13 = 16.25 A, so choose 20 A, provided the datasheet's maximum series fuse rating is at least 20 A (many modern modules allow 25 A or 30 A). If the module allows only 15 A, the array configuration or module choice needs review.

### Does every parallel string need its own fuse in both polarities?

In most codes, fusing one pole (usually positive) per string is sufficient when the negative conductors are solidly connected at the combiner and not separately switched or earthed in a way that could introduce fault current from elsewhere. Some older or specific national standards require double-pole fuses; check the code governing your project.

## Bottom line

String fuses are cheap, simple and essential once three or more strings are paralleled. Size each fuse between 1.25 × Isc and the module's maximum series fuse rating, fit one per positive string at the paralleling point, and never replace a blown fuse without finding out why it opened. If you are still deciding how many modules to put in series, start with the [string sizing guide](solar-string-sizing-guide.html), then size the DC cables with the [cable sizing guide](solar-cable-sizing-guide.html).
