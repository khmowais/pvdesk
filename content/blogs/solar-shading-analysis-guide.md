---
order: 7
title: "Solar Shading Analysis: Shadows, Strings and Yield Loss"
description: "How shading really affects a PV array: bypass diodes, substring mismatch, a worked pole-shadow calculation, survey methods and layout fixes that work."
keywords: "solar shading analysis, pv shading loss, bypass diode shading, solar shadow calculation, string shading mismatch, solar site shading survey"
category: Design & Sizing
image: assets/img/img-600x400-1.jpg
image_alt: "Afternoon shadow of a pole falling across a row of roof-mounted solar modules"
image_caption: "A shadow covering a small area can cost far more than its share of module area, because cells in series share the same current."
read_time: 8
quick_answer: "Shading loss is not proportional to shaded area. One shaded cell limits the current of its whole series string until a **bypass diode** conducts, which removes roughly a third of a module. Model the **worst-case winter sun angle**, not a midsummer midday."
---

## Two kinds of shading to separate

Shading analysis goes wrong when distant and nearby obstructions are treated as one problem. They behave differently and need different fixes.

**Horizon shading** comes from terrain, distant buildings or a treeline that sits low on the skyline. It cuts the start and end of every day, all year, and it is fairly predictable. The loss is a few percent of annual energy at most sites, larger in steep valleys or dense urban blocks.

**Near shading** comes from chimneys, parapets, poles, antennas, roof vents, adjacent rows and the user's own trees. It is highly seasonal, worst in winter when the sun is low, and it can be severe for an hour or two a day. A chimney that never touches the array in June can wipe out a whole string in December.

Both are measured the same way: as a horizon profile in degrees of elevation, plotted against azimuth. A sun-path diagram overlaid on that profile shows exactly which hours are lost.

## What one shaded cell does to a string

Cells in a series string carry the same current. If one cell cannot pass that current, it becomes a load rather than a source, heating up and blocking the string. Bypass diodes limit the damage by routing current around groups of cells.

A typical 60-cell or 72-cell module has three bypass diodes, each protecting a substring of 20 or 24 cells. Half-cut modules have six half-strings with three diodes, and the halves are wired in parallel, which changes the pattern. When a diode conducts, that substring stops contributing voltage, so the module loses roughly a third of its output.

| Shadow pattern | Approximate loss on the affected module | What happens |
| --- | --- | --- |
| Small leaf or cable shadow on one cell | 5–30% | Cell limits string current, hot spot risk |
| Shadow across one cell column | About 33% | One bypass diode conducts |
| Shadow across two columns | About 66% | Two diodes conduct |
| Full module shade | About 100% | Diodes carry the string current |
| Thin uniform cloud | Proportional to irradiance | No diode action, all cells reduce equally |

The first row explains why a shadow the size of a hand can cost 30% of a module's output. It is also why shading analysis cannot be done by counting shaded square metres.

## Worked example: a pole 15 m away

A 10 m tall pole stands 15 m from the array. At a solar elevation of 25°, how far does its shadow reach?

:::formula
Shadow length = height ÷ tan(elevation)
L = 10 ÷ tan(25°) = 10 ÷ 0.466 = 21.4 m
Shadow height at 15 m = 10 − (15 × tan 25°) = 10 − 6.99 = 3.0 m
:::

The shadow is 21.4 m long, so it passes the array. At the array's distance, the shadow is still 3.0 m tall. If the array's top edge sits 2.2 m above the ground, the pole shades the entire array at that moment. The same pole at 25 m distance would produce a shadow height of 10 − 11.66, which is negative, meaning the shadow ends before reaching the array.

A second check shows how sensitive this is. A tree 8 m tall at 20 m distance, with the sun at 30°:

:::formula
L = 8 ÷ tan(30°) = 8 ÷ 0.577 = 13.9 m
:::

13.9 m is less than 20 m, so no shadow reaches the array at that sun angle. The same tree will shade the array in winter, when the sun drops to 15° and the shadow extends to 8 ÷ 0.268 = 29.9 m.

This is the core of shading analysis: the geometry is simple, but it must be evaluated at the worst hour of the worst day, not at a convenient moment.

## Survey methods and tools

A practical survey combines several methods, because each one misses something.

1. **Walk the site at the worst case.** If possible, visit on or near the winter solstice between 9:00 and 15:00 solar time. Photograph every shadow that touches the intended array area, and note the obstruction.
2. **Sun-path overlay.** A phone app that projects the sun's path onto a camera image gives a quick read of which months are affected. Accuracy depends on compass calibration, so check against a known bearing.
3. **Horizon measurement.** A solar pathfinder or a digital sun-eye tool records elevation angles around the full azimuth circle. This produces the horizon profile that design software needs.
4. **Three-dimensional modelling.** For large or complex roofs, a 3D model handles parapets, adjacent buildings and row-to-row shading that handheld tools cannot resolve. It also lets you test layout changes quickly.
5. **Post-commissioning verification.** String-level monitoring shows whether the predicted shading matches reality. A string that underperforms at the same time each day is telling you something the model missed.

Record the survey date, time, location and the obstruction heights. A shading report without those details cannot be checked later, when a tree has grown or a neighbour has built an extension.

## Design fixes that actually work

There is no single fix for shading; the right answer depends on how much area is affected and how often.

- **Partition the strings.** Put shaded modules on their own MPPT so the unshaded strings can track their true maximum power point. This is the cheapest effective fix on a string inverter.
- **Use microinverters or DC optimisers.** Where shade moves across the array through the day, per-module electronics recover more than string partitioning can. They cost more and add failure points.
- **Change the layout.** Move the array away from the obstruction, remove a row, or increase row pitch. Removing one heavily shaded row often costs less energy than keeping it.
- **Raise the mounting.** Lifting the array above a parapet or a low wall can clear a shadow line entirely, at the cost of wind loading and aesthetics.
- **Choose orientation for the shadow.** In portrait, a horizontal shadow line crosses many cells partially. In landscape, the same line may fall along a substring boundary and take out one third cleanly. Model both before deciding.
- **Manage the obstruction.** Trimming or removing a tree is sometimes the cheapest fix, but it needs the owner's consent and a plan for regrowth.

:::warning Do not design to the average
A system that loses 12% of its output for six weeks each winter can still look acceptable on an annual energy model. The customer sees the winter bill, not the annual average. Report the seasonal loss explicitly, and show the monthly production curve so expectations are set before installation.
:::

## Frequently asked questions

### How much shading is acceptable on a solar array?

There is no fixed threshold, but losses above about 5% of annual energy usually justify a layout change. Brief morning or evening shading that costs 1% to 2% is often accepted because fixing it costs more than the energy is worth.

### Do bypass diodes eliminate shading loss?

No. They limit the damage by allowing current to bypass a substring, but the bypassed substring produces nothing while it is bypassed. Diodes also consume a small forward voltage, and repeated activation adds heat.

### Is shading worse in winter?

For near obstructions, yes, because the sun is lower and shadows are longer. Horizon shading is also worse in winter at high latitudes. Summer shading is usually limited to early morning and late afternoon unless a tall obstruction sits close by.

### Can I test shading before installing?

Yes. A sun-path app with a camera overlay gives a reasonable estimate in minutes. For a large project, a horizon survey plus 3D modelling is worth the effort, and it produces documentation you can show the customer.

## Bottom line

Measure the horizon, identify near obstructions, and calculate shadow lengths at the winter solstice rather than at a convenient date. Then decide whether to move the array, partition the strings or accept the loss. A short, well-documented survey prevents most shading complaints, and the [site survey checklist](solar-site-survey-checklist.html) covers the rest of the pre-design checks. If the array must be tilted, check the [tilt angle guide](solar-tilt-angle-guide.html) so the chosen angle does not make winter shading worse.
