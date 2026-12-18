---
order: 9
title: "East-West Solar Arrays vs South-Facing: Yield, Layout"
description: "Compare east-west opposed solar rows with a south-facing array: annual yield per kWp, kWp per roof area, inverter ratio, tariff timing and where each wins."
keywords: "east west solar array, east west vs south facing solar, solar array orientation, opposed tilt rows, solar roof layout, east west solar yield"
category: Design & Sizing
image: assets/img/img-600x400-3.jpg
image_alt: "Flat roof with two rows of solar modules tilted toward opposite directions forming a shallow ridge"
image_caption: "Opposed east and west rows trade a little annual yield per kWp for a much larger array on the same roof area."
read_time: 8
quick_answer: "East-west opposed rows usually yield about **85% to 92% of a south-facing array per kWp**, but fit **1.3 to 1.7 times more kWp** on the same roof. The result is often **15% to 35% more annual energy** from a fixed area, with a flatter daily curve."
---

## Two shapes of daily production

A south-facing array in the northern hemisphere produces a single broad peak around solar noon. Output climbs steeply after sunrise, plateaus through the middle of the day, then falls away. Almost all the energy arrives in a six-hour window, which is why south-facing systems pair so badly with evening household demand unless a battery is added.

An east-west layout splits the array into two groups facing opposite directions. The east group peaks in the morning, the west group peaks in the afternoon, and the combined output forms a flatter curve with two shoulders and a dip at noon. Total energy per kWp is lower, because neither group faces the sun squarely at midday.

The shape difference is the whole argument. The east-west curve starts earlier, ends later, and never reaches the same height. Whether that is better depends on what you value: maximum kWh per kWp, maximum kWh per square metre of roof, or maximum coincidence with load.

## Why opposed rows fit more kWp

Row spacing for a tilted south-facing array is set by winter shadowing. At latitude 40°, a 30° tilt needs roughly 3.3 m of pitch between rows to keep the December noon sun off the row behind. That spacing leaves a lot of empty roof.

Opposed east-west rows are usually installed at a shallow tilt of 10° to 15°. Because the tilt is small, each row is short in the north-south direction, and because adjacent rows face opposite ways, the "row behind" is not shaded by the row in front in the same way. The result is a much higher ground coverage ratio: more module area per square metre of roof.

The cost is structural and electrical: more rows mean more rail, more clamps and more roof penetrations per kWp, and the array needs a string layout that keeps east and west modules on separate MPPTs.

## Worked comparison on a 100 m² roof

Assumptions: latitude 40°, 400 W modules of 1.75 m × 1.1 m, no obstructions, south rows at 30° spaced for no shading at winter solstice noon, east-west pairs at 10° with a 0.9 m gap between pairs.

:::formula
South: h = 1.75 × sin 30° = 0.875 m
Shadow at 26.56° altitude = 0.875 ÷ 0.500 = 1.75 m
Pitch = 1.516 + 1.75 = 3.27 m
:::

| Layout | Tilt | Row pitch | GCR | kWp per 100 m² | Annual yield per kWp | Annual energy per 100 m² |
| --- | --- | --- | --- | --- | --- | --- |
| South-facing | 30° | 3.27 m | 0.54 | 11.1 kWp | 100% | 100% |
| East-west opposed | 10° | 4.35 m per pair | 0.81 | 16.7 kWp | about 87% | about 130% |

The east-west roof carries 50% more module capacity. At 87% of the south-facing yield per kWp, it produces about 30% more energy from the same area. Change the gap between pairs to 0.5 m and the density rises further; change it to 1.5 m and much of the advantage disappears. That sensitivity is why the layout must be drawn, not assumed.

The 87% figure is indicative. Reported comparisons range from about 80% to 92% depending on latitude, tilt, row gap and how much diffuse light the site receives. At low latitudes the gap narrows, because the sun is high and south-facing arrays also perform well at modest tilt. At high latitudes the south-facing advantage per kWp grows, but so does the spacing penalty, so the area comparison can still favour east-west.

## Inverter ratio and tariff timing

A flatter DC profile changes how the inverter should be sized. The combined east-west peak is lower relative to installed kWp than a south-facing peak, so the array spends more hours at a moderate fraction of nameplate.

That has two consequences:

- **Higher DC/AC ratios are tolerable.** Because the peak is lower and broader, an east-west array at a ratio of 1.2 to 1.4 clips less than a south-facing array at the same ratio. The inverter runs closer to its rated output for longer, which also improves its weighted efficiency.
- **Generation matches time-of-use tariffs.** Morning and evening output coincides with peak tariff periods in many markets, and with the evening load peak in households that return from work. On a flat export tariff this advantage is worth nothing; on a time-of-use tariff it can be worth more than the lost annual kWh.

There is a second tariff effect worth checking: midday export curtailment. Where the grid operator limits export during the middle of the day, an east-west array exports less at exactly the constrained hours, so less energy is wasted.

## Where east-west loses

The layout is not a universal improvement. It loses ground when:

- **Roof area is not the constraint.** With plenty of land or roof, a south-facing array at the optimal tilt produces more kWh per kWp and per dollar of mounting hardware.
- **Snow is common.** A 10° tilt sheds snow poorly, and snow cover can persist for days. South-facing arrays at 30° to 40° clear themselves much faster.
- **Soiling is heavy and rain is the only cleaning.** Low tilt receives less washing action from rain, so losses accumulate faster between manual cleans.
- **The site is at high latitude with a long, dark winter.** The west-facing half contributes very little in December, and the annual yield penalty grows.
- **Wind uplift governs the structure.** Low-tilt arrays on large roofs experience different pressure distributions, and edge zones may need more attachments than a compact south-facing block.
- **Cable and string design becomes complex.** Two orientations need separate MPPTs, and unbalanced string lengths can waste inverter capacity.

## Frequently asked questions

### Is east-west better than south-facing for solar?

It depends on what limits the design. East-west is better when roof area is fixed and you want maximum energy from it, or when the tariff rewards morning and evening production. South-facing is better when you are optimising kWh per kWp or per unit of hardware cost.

### How much less does an east-west array produce per kWp?

Typically 8% to 20% less than a south-facing array at optimal tilt, with the exact figure set by latitude, tilt angle and row spacing. Shallow tilts and low latitudes sit at the better end of that range.

### Can east and west modules share one inverter?

Yes, but they should not share one MPPT. Give each orientation its own tracker so both can operate at their own maximum power point. A single tracker serving both orientations loses several percent.

### Does east-west work on a pitched roof?

It is less common because a pitched roof already has a fixed orientation. It is used on flat roofs, on industrial sheds with a low pitch, and on ground mounts where the array is arranged in opposed pairs.

## Bottom line

East-west opposed rows are an area strategy, not an efficiency strategy. They win when the roof or land is the binding constraint, when the tariff values morning and evening energy, or when export is curtailed at midday. Draw the actual layout, calculate the pitch from the winter sun angle, and compare total annual kWh rather than yield per kWp. For the orientation and tilt fundamentals behind the comparison, see [solar design basics](solar-design-basics.html) and the explanation of [peak sun hours](solar-irradiance-vs-peak-sun-hours.html).
