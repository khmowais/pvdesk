---
order: 49
title: "Microcracks in Solar Panels: Causes, Handling and Inspection"
description: "Microcracks are invisible cell fractures that can cut output and create hot spots. See how they happen, when EL imaging is worth it, and how to avoid them."
keywords: "solar microcracks, electroluminescence solar testing, cracked solar cells, solar panel handling damage, el imaging pv, solar module warranty claim"
category: Maintenance & Troubleshooting
image: assets/img/img-600x400-1.jpg
image_alt: "Electroluminescence image of a solar module showing dark lines from cell microcracks"
image_caption: "A microcrack is a fracture in the silicon, not the glass. It is invisible from above and only clear under electroluminescence."
read_time: 8
quick_answer: "Microcracks are hairline fractures in the silicon cells, usually caused by handling, transport, walking on modules or clamping outside the permitted zones. They often cost little power at first but can grow into inactive cell areas and hot spots. Electroluminescence imaging is the only reliable way to see them."
---

## Microcracks versus glass cracks

The two are often confused, and the difference decides what happens next. A **glass crack** is visible from above: a line, a chip or a star pattern in the front glass. It breaks the module's environmental seal, lets water in and usually means replacement.

A **microcrack** is a fracture inside a silicon cell, under intact glass. It may be a few millimetres long, branch like a tree, or run parallel to a busbar. You cannot see it from a ladder, and it does not necessarily reduce power on the day it forms. The cell is still electrically connected across part of its area, so the module may test normally at first.

That delay is what makes microcracks difficult. The damage is done during transport, installation or a hail event, but the performance effect appears months or years later as thermal cycling opens the fracture further. By then the installation crew is long gone and the cause is hard to prove.

## How modules get microcracked

Silicon wafers are brittle. A 60-cell or 72-cell module is a sandwich of glass, encapsulant, cells and backsheet, and it flexes more than most people expect. Anything that bends the laminate or concentrates load on a small area can crack cells without leaving a mark on the glass.

| Cause | How it happens | When it shows up |
| --- | --- | --- |
| Handling and transport | Module carried flat, stacked, or allowed to flex | Delivery inspection, first months |
| Walking or kneeling on modules | Installer steps on glass to reach a clamp | Immediately, but hidden |
| Clamp placement outside the zone | Clamp over a cell rather than the permitted band | Under wind or snow load |
| Over-torqued clamps | Local point load on the frame edge | Progressive, over months |
| Hail | Impact dents or fractures cells under intact glass | After the storm |
| Thermal stress | Rapid temperature change, uneven rear ventilation | After a few seasons |
| Snow load | Uneven accumulation, drift against a parapet | Winter following installation |
| Wind flutter | Insufficient fixings let the module vibrate | Progressive, at exposed edges |

Two patterns dominate in practice. The first is transport damage, which often appears as diagonal cracks radiating from a corner or from the junction box area. The second is installation damage from standing on modules or clamping in the wrong place, which tends to produce cracks near the clamps or under the installer's foot.

:::warning Never stand or kneel on a module
A module is designed to carry snow load across its whole surface, not a person's weight on one point. Use walkways, crawl boards or a pole tool. A single step can crack several cells and leave no visible trace.
:::

## Why damage stays hidden, and what it costs

A microcracked cell loses active area. If the fracture separates a finger or part of a cell from its busbar, the current from that region cannot reach the circuit. The rest of the cell still works, so the module's open-circuit voltage stays close to normal while its current at maximum power drops.

The visible cost is usually modest at first: a fraction of a percent to a few percent of module power, depending on how much area is disconnected. The bigger risk is secondary. A disconnected cell region can be driven into reverse bias by the rest of the string, which produces a hot spot. Moisture can also enter along the fracture over time and accelerate degradation.

The arithmetic for a bypassed substring is straightforward. In a module with three substrings, a substring that is bypassed removes roughly a third of the module's voltage, and therefore about a third of its power.

:::formula
P_loss ≈ V_substring × I_mp
For a 3-substring module: P_loss ≈ 1/3 of module power when one diode conducts
:::

Not every microcrack reaches that stage. Many stay stable for years and cost almost nothing. The problem is that you cannot tell which ones will progress without inspecting them, and the ones that do progress usually announce themselves through a thermal signature.

## Electroluminescence inspection: when it is worth it

Electroluminescence (EL) imaging makes microcracks visible. The module is forward-biased in darkness, and a silicon camera captures the infrared light the cells emit. Cracked or disconnected regions emit little or no light and appear as dark lines or patches. The image is unambiguous in a way that a visual inspection never is.

EL is worth the cost in four situations:

1. **A warranty dispute.** You need evidence that the damage existed before or after a specific event, and a date-stamped EL image is the strongest evidence available.
2. **Delivery inspection on a large project.** Sampling a few modules per pallet catches transport damage before installation, when the supplier is still responsible.
3. **Post-hail or post-storm assessment.** Visible glass damage is easy to find; hidden cell damage is not, and an insurance claim needs both.
4. **Investigating unexplained underperformance.** If a string is 8% down with no shading, soiling or connector fault, EL can show whether cells are cracked.

Field EL requires disconnecting the module, supplying a forward current in darkness, and using a camera sensitive in the near-infrared. Some service providers use a truck-mounted system that tests whole strings at night. For a single residential array, the cost is usually only justified when a warranty claim or an insurance claim depends on the answer.

## Handling and prevention on site

Most microcracks are created before the system is commissioned. Prevention is procedural, not technical.

- Carry modules vertically in pairs, using the frame, and never lift by the cables or junction box.
- Store modules on edge with support, not flat with weight on the glass.
- Never stand, kneel or place tools on a module. Use a crawl board across the array.
- Clamp only within the zones marked by the manufacturer, and torque to the specified value with a calibrated tool. See the [clamp placement guide](solar-mounting-clamp-placement.html) for the pattern.
- Support the module along its length while fixing, so it does not flex under wind or during installation.
- Inspect every module on delivery for glass chips, frame dents and corner damage, and photograph anything suspect before signing.
- On larger projects, require EL sample testing at delivery and again after installation. The comparison separates transport damage from installation damage.

Once a module is installed with cracks, the practical options are monitoring, thermal inspection and replacement. A cracked module that stays cool and produces in line with its neighbours can often remain in service. One that develops a hot spot should be replaced, because the heat will worsen the fracture and stress the bypass diode. The [hot spot diagnosis guide](solar-hot-spot-diagnosis.html) covers the thermal check.

## Frequently asked questions

### Can a microcracked panel be repaired?

No. The fracture is inside the sealed laminate. Repairing it would mean opening the module, which destroys the encapsulation and the warranty. The realistic options are continued monitoring or replacement.

### Do microcracks always reduce power?

No. A crack that does not separate active area from the busbar may have no measurable effect. The risk is that thermal cycling widens it over time, so a module with known cracks deserves periodic checks rather than an immediate replacement.

### Will the manufacturer honour a warranty claim for microcracks?

It depends on the cause and the evidence. Transport and manufacturing defects are usually covered; damage from standing on modules or from incorrect clamping is usually excluded. EL images, delivery photos and installation records decide most disputes.

### How common are microcracks?

They are common enough that EL inspection of installed arrays frequently finds some, especially after transport or roof work. Most are minor and stable. The ones that matter are those that create disconnected cell areas or hot spots.

## Bottom line

Microcracks are a handling and installation problem more than an ageing problem. Treat modules as fragile, clamp them where the manufacturer allows, and never put weight on the glass. When output drops without an obvious cause, or when a claim depends on proving when damage happened, electroluminescence is the tool that answers the question. Otherwise, watch the module thermally and replace it only if it develops a hot spot.
