---
order: 18
title: "Wind Uplift on Rooftop Solar: Roof Zones and Edge Setbacks"
description: "Why rooftop solar corners and edges see higher wind uplift, how roof zones are set, and how edge setbacks trade mounting cost against energy yield."
keywords: "roof zone solar wind uplift, solar roof edge setback, wind uplift rooftop pv, roof corner wind pressure, solar ballast wind zones, rooftop solar wind load"
category: Structures & Mounting
image: assets/img/img-600x400-6.jpg
image_alt: "Rooftop solar array showing modules set back from the roof edge and corner"
image_caption: "Wind pressure is not uniform across a roof. Corners and edges see the highest suction, so the array layout and fixings must follow the zones."
read_time: 7
quick_answer: "Wind suction on a roof is highest at **corners and edges**, where flow separates and creates strong negative pressure. Codes divide roofs into zones and assign higher loads to the perimeter, so fixings or ballast must be heavier there. Setting the array back from edges reduces uplift but loses usable roof area; the right balance comes from the wind report, not a fixed rule."
---

## How wind acts on a rooftop array

Wind flowing over a building does not press evenly on the roof. It accelerates over the edge, separates from the surface and creates a low-pressure region that tries to lift the array. The effect is strongest at corners, where two edges meet and the flow is disturbed from two directions.

Several factors change the pressure: building height, roof pitch, the size and shape of the roof, surrounding terrain, the array's tilt and the gap between modules and roof. A tall building in open country sees stronger wind at roof level than a low building sheltered by neighbours. A tilted array presents more area to the wind than a low-profile one.

Design codes such as ASCE 7, EN 1991-1-4 and their national equivalents define pressure coefficients and roof zones. The coefficients in this article are illustrative only; the project's code and wind report supply the real values.

## Roof zones: corners, edges and interior

| Zone | Typical location | Relative uplift | Design response |
| --- | --- | --- | --- |
| Interior (field) | More than about 1 m from any edge | Lowest | Standard fixings or ballast |
| Edge | Within about 1 m of one edge | About 1.3–2 times field | Closer fixings or extra ballast |
| Corner | Within about 1 m of two edges | About 2–3 times field | Avoid the zone, or use a specific engineered detail |

The zone width is not a universal 1 m. It depends on building dimensions, height and the code, and can be a significant fraction of the roof. Read the zone map in the wind report rather than measuring a nominal distance from memory.

Parapets complicate the picture. They can shield the array from direct flow, but they also create turbulence and snow drifts, and they do not remove the corner effect. A parapet is not a substitute for zone-based fixing design.

## Calculating uplift force

The calculation starts with velocity pressure, then applies a net pressure coefficient for the array and the zone:

:::formula
q = 0.5 × ρ × v²
p = q × Cp,net × Ce
F = p × A × SF
:::

Here q is velocity pressure in Pa, ρ is air density (about 1.225 kg/m³ at sea level), v is the design wind speed in m/s, Cp,net is the net pressure coefficient, Ce is the exposure or height factor, A is the tributary area, and SF is the safety factor required by the code.

Take v = 35 m/s. Then q = 0.5 × 1.225 × 35² = 750 Pa, or 0.75 kPa. For a module of 2.0 m² in the field zone, assume an illustrative Cp,net of 0.9:

- p = 0.75 × 0.9 = 0.675 kPa.
- Uplift F = 0.675 × 2.0 = 1.35 kN per module.
- With SF = 1.5, the fixing or ballast must resist 2.03 kN.

In a corner zone with Cp,net = 1.6, the same module sees p = 1.2 kPa, F = 2.4 kN, and 3.6 kN with the safety factor. That is a 78% increase in demand from location alone. Real coefficients can be higher, and the exposure factor may add more.

## What zones mean for fixings and ballast

In the field, a standard clamp layout or a moderate ballast tray may be enough. At edges, the design usually needs closer rail fixings, additional clamps, mechanical anchors or more ballast. At corners, the cheapest answer is often to leave the zone free of modules, especially on small roofs where the corner area is a large share of the total.

Ballasted arrays are particularly sensitive because the resisting force is fixed by weight. If the corner demand doubles, the ballast must roughly double unless the array is anchored. This is why ballast schedules are zone-based, and why a uniform tray layout copied from another project can fail. The [flat-roof ballast guide](flat-roof-solar-ballast-design.html) works through the mass calculation.

Mechanical fixings have their own limits. A clamp or hook may be strong enough in the field but not at the edge, and the roof structure may not accept the extra point load. Check both the fixing capacity and the roof's local capacity.

## Edge setbacks versus energy yield

Setting the array back from the perimeter lowers the wind demand and gives maintenance access, but it removes roof area. On a 10 m × 12 m roof, the effect is easy to see:

| Setback | Usable area | Share of roof | Comment |
| --- | --- | --- | --- |
| 0 m | 120 m² | 100% | Full area, but heavy edge fixing |
| 0.5 m | 99 m² | 82.5% | Common compromise |
| 1.0 m | 80 m² | 66.7% | Lower uplift, clear walkway |

The table ignores row spacing and walkways, so the module area is smaller than the usable area in every case. A 1 m setback can cut the available roof by a third, which may cost more energy than the extra fixings would cost. On a large commercial roof, the perimeter is a small fraction of the total and a setback is usually sensible. On a small residential roof, losing 1 m all round may remove an entire row.

A practical approach is to keep the array out of the corner zones, allow a smaller setback along the edges if the fixings are designed for it, and use the saved area for modules. The decision should be made with the yield model and the mounting cost side by side, not by a blanket rule.

## Reading a wind load report

A wind load report for a rooftop array should state:

- The code edition and the basic wind speed or reference pressure.
- Terrain category, exposure and building height used.
- Roof pitch, eaves height and any parapet dimensions.
- The zone map and the pressure coefficient for each zone.
- Design pressures in kPa, with the sign and direction clear.
- Load combinations and safety factors.
- Demand per clamp, hook, rail or ballast unit.
- Any assumptions about array tilt, gaps and shielding.

Check that the pressures are negative (suction) where expected, and that the units match your calculations. A report in Pa and a spreadsheet in kPa is a common source of factor-of-1000 errors. If the report gives only a single pressure for the whole roof, ask whether it is an envelope value or a field value; using an envelope value everywhere is conservative but may overdesign the interior.

## Frequently asked questions

### How wide is a roof edge zone?

It depends on the building dimensions, height and the code. Zone widths are often a fraction of the building height or width, not a fixed 1 m. Use the zone map in the project's wind report rather than a rule of thumb.

### Can I avoid edge zones by setting the array back?

You can reduce the demand, but not always eliminate it. The setback must be large enough to leave the array in the field zone, and the report defines that boundary. A small setback still leaves modules in a higher-pressure area.

### Does a parapet reduce uplift?

It can reduce some edge pressures, but it also creates turbulence, snow drifts and local suction. A parapet is not a simple fix and should be assessed in the wind report. Do not assume it makes edge ballast unnecessary.

### Why are corners worse than edges?

At a corner, flow separates from two edges at once, producing a stronger and more turbulent low-pressure region. That is why corner zones usually carry the highest suction coefficients and the heaviest fixing or ballast demand.

**Bottom line:** wind uplift is a zone problem, not a single roof-wide number. Get the zone map and pressures from the wind report, design fixings and ballast for each zone, and compare setback options against the energy lost. The [wind load guide](wind-load-solar-mounting.html) covers the full load path from roof to foundation.
