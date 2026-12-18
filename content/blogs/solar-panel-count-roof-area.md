---
order: 41
title: "How Many Solar Panels Fit Your Roof? Area, Layout and Wattage"
description: "Estimate how many solar panels fit a roof: module dimensions, watts per square metre, usable area versus gross area, orientation, and a worked 6 m × 4 m layout."
keywords: "how many solar panels fit, solar panel roof area, panel count calculation, watts per square metre solar, solar panel dimensions, solar layout"
category: System Planning
image: assets/img/img-600x400-5.jpg
image_alt: "Solar panels laid out on a pitched roof between set-backs and roof obstructions"
image_caption: "Panel count comes from usable roof area and module size, not from dividing the total roof area by a panel size."
read_time: 7
quick_answer: "Divide **usable roof area** by the footprint of one module plus spacing, then check the result with a real layout. A 6 m × 4 m roof with 0.3 m edge set-backs holds **six 550 W panels in a rotated layout (3.3 kWp)** or four in an upright layout. Modern modules deliver roughly **200 to 230 W per m²** of module area."
---

## Module size and watt class: what fits

Panels are not a standard size. A 400 W module and a 700 W module can differ by more than half a metre in length, and the shape matters as much as the wattage. Typical dimensions for current crystalline silicon products are shown below; always use the actual datasheet for the product you are quoting.

| Module class | Typical dimensions (m) | Module area | Watts per m² |
| --- | --- | --- | --- |
| 400 W | 1.72 × 1.13 | 1.94 m² | 206 |
| 450 W | 1.90 × 1.13 | 2.15 m² | 210 |
| 550 W | 2.28 × 1.13 | 2.58 m² | 213 |
| 600 W | 2.17 × 1.30 | 2.82 m² | 213 |
| 700 W | 2.38 × 1.30 | 3.09 m² | 226 |

Two trends stand out. Higher-wattage modules are generally a little more efficient per square metre, rising from about 206 to 226 W/m² across this range, but the gain is modest. At the same time, modules have become larger, which makes physical fitting on a small or broken-up roof more important than the Watt class on the datasheet.

Frame, clamps and clamping zones also matter. A module can only be clamped in the zones the manufacturer allows, usually a short distance in from the frame ends. A layout that fits on paper but leaves clamps outside those zones is not buildable. Rail spacing follows from the same clamping zones and is covered in the rooftop rail sizing guide.

## Watts per square metre: a fair comparison

Watts per square metre lets you compare modules of different sizes, and estimate the capacity of a roof before choosing a product.

:::formula
Module W/m² = module rating (W) / module area (m²)
System kWp = usable roof area × layout fill factor × module W/m² / 1000
:::

For a plan area of 18.4 m², a fill factor of 0.8 and modules rated at 210 W/m²:

:::formula
18.4 × 0.8 × 210 / 1000 = 3.09 kWp
:::

The fill factor is the share of usable roof area actually occupied by modules. It is below 1 because of gaps between panels, clamp and rail clearances, expansion gaps and awkward shapes around obstructions. On a clean rectangular roof, 0.8 to 0.85 is realistic; on a roof with several chimneys and valleys, it may drop to 0.6 or lower.

Do not confuse module W/m² with system W/m² based on the whole roof. A 6 m × 4 m roof carrying 3.3 kWp has a gross ratio of 3,300 / 24 = 138 W/m², even though its modules are rated at 213 W/m². Quoting the module figure against the full roof area overstates what the roof delivers by a factor of 1.5 or more.

## Usable roof area versus gross roof area

Gross area is length times width. Usable area is what is left after everything that cannot or should not carry a module:

- **Edge and ridge set-backs.** Wind uplift is highest at corners and edges, and many fire or building rules require clear paths or margins. A common planning allowance is 0.3 m to 0.5 m from edges and ridges; check your local requirements and the mounting manufacturer's instructions.
- **Fire access and walkways.** Some jurisdictions require clear strips or paths for firefighters, or keep panels away from certain roof areas. These can consume a fifth of the roof.
- **Roof obstructions.** Chimneys, flues, vent pipes, skylights, antennas, satellite dishes and roof windows need clearance and cast shadows.
- **Shading zones.** The shadow of a chimney moves through the day; the [shading analysis guide](solar-shading-analysis-guide.html) explains how to map it. Keep panels out of the shadow path rather than relying on optimisers to rescue the output.
- **Roof condition and safety.** Old or brittle roofing, moss, or a roof due for replacement should be fixed before panels go on. Roof access and fall protection also limit where installers can work.

A simple pitched roof in good condition often yields 75% to 85% of its gross area as usable area after set-backs. Complex roofs do worse. Useful checks are in the [site survey checklist](solar-site-survey-checklist.html).

## Worked layout: a 6 m × 4 m roof

Take a rectangular roof plane 6.0 m along the eave and 4.0 m up the slope, giving 24 m² gross. Allow 0.3 m clear at every edge, so the usable rectangle is 5.4 m × 3.4 m = 18.36 m². Use 550 W modules at 1.13 m × 2.28 m.

**Upright (long side up the slope).** Along the 5.4 m eave width, 5.4 / 1.13 = 4.8, so four modules fit across. Up the 3.4 m slope, 3.4 / 2.28 = 1.5, so one row fits. That is **4 modules, 2.2 kWp**, occupying 10.3 m² of the 18.4 m² usable area. Half the roof is unused.

**Rotated (long side along the eave).** Along the eave, 5.4 / 2.28 = 2.37, so two modules fit across. Up the slope, 3.4 / 1.13 = 3.0, so three rows fit. That is **6 modules, 3.3 kWp**, occupying 15.5 m².

| Layout | Across eave | Up slope | Panels | DC capacity | Module area |
| --- | --- | --- | --- | --- | --- |
| Upright | 4 | 1 | 4 | 2.2 kWp | 10.3 m² |
| Rotated | 2 | 3 | 6 | 3.3 kWp | 15.5 m² |

Rotating the same modules increases the panel count by 50% on this roof because it fills the shape better. That is why a quick area division can be badly wrong, and why a drawn layout is worth the effort. The rotated arrangement has trade-offs: more rails and clamps, rail positions set by the rotated clamping zones, and a longer cable route to the end of each row. On a pitched roof, the lower edge of the lower row also needs a clear gutter or drainage path so rainwater and snow do not collect behind the modules.

If the roof were 4.6 m up the slope rather than 4.0 m, the usable depth would be 4.0 m and two upright rows of four would fit, giving 8 modules (4.4 kWp) instead of 6. Small changes in roof dimensions swing the best arrangement, so test both orientations on every plane.

## Orientation, obstructions and documenting the layout

The panel count above is the physical maximum for one plane. Whether it is the right array depends on yield and the rest of the design.

- **Orientation and tilt.** A plane facing away from the equator produces less annual energy per kWp. East and west planes produce flatter, earlier and later peaks that can suit self-consumption, while north-facing planes in the northern hemisphere are usually a poor use of roof. The [tilt angle guide](solar-tilt-angle-guide.html) explains plane selection.
- **Shading.** A chimney or tree that shades one module in a string can reduce the output of the whole string unless the design uses optimisers, microinverters or shorter strings. Leave the shaded area empty if possible.
- **Mixed orientations.** Keep panels on different planes on separate strings or MPPT inputs unless the inverter and string design specifically allows otherwise.
- **Access and cable route.** Leave a route for installers and cables, and keep the DC run from the array to the inverter as short as practical.
- **Future work.** If the roof is likely to need maintenance or extension, draw the layout so that a clear strip or removable section remains.

Draw the layout to scale over a roof plan or satellite image. Mark every set-back, obstruction and shadow zone, number the modules, note the string group of each row and record the dimensions you measured. That sketch is the document the installer and the structural designer will both work from, and it prevents the classic surprise of ordering nine panels for a roof that fits eight.

:::note Panel count is a starting point, not a design
The number of panels that physically fit tells you the maximum array on that roof. Check it against the target kWp from the load and yield calculation, the inverter's input limits, the structural capacity and the budget before committing.
:::

## Frequently asked questions

### How many panels fit on an average house roof?

There is no universal average. A clean 25 m² to 35 m² usable roof plane holds roughly 10 to 14 modules of about 2.5 m² each, but chimneys, hips, set-backs and shading often reduce that. Measure the usable area of each plane and draw the layout.

### Is a higher-wattage panel always better?

Not always. A 700 W module produces more per unit area, but it may not fit between obstructions or may need special handling. Compare W/m², physical fit, warranty and inverter compatibility together.

### Why do I need set-backs at the roof edges?

Wind uplift is strongest at corners and edges, so mounting hardware and rails are often designed for reduced zones near edges. Fire and access rules can also require clear margins. Both reduce usable area.

### Does the inverter limit how many panels I can fit?

Yes. Every inverter has a maximum DC input power and a maximum open-circuit voltage, and strings must stay within the MPPT voltage window. A roof that holds 20 panels may need more than one inverter or a different string layout. Check the numbers with the [PV sizing calculator](pv-sizing-calculator.html).

## Bottom line

Count panels by drawing a real layout on usable area, not by dividing gross roof area by panel size. For a 6 m × 4 m roof with 0.3 m set-backs, rotated 550 W modules fit six (3.3 kWp) against four upright, and small changes in dimensions can change the answer. Confirm the resulting kWp against the energy target in the [PV sizing calculator](pv-sizing-calculator.html), then check the site details with the [survey checklist](solar-site-survey-checklist.html).
