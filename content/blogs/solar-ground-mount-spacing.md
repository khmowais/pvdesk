---
order: 10
title: "Ground-Mount Solar Row Spacing and GCR Calculation"
description: "Calculate inter-row spacing for ground-mounted solar from module length, tilt and winter solstice sun altitude, then convert the result into GCR and land use."
keywords: "solar row spacing, ground mount solar spacing, gcr solar, ground coverage ratio, solar array pitch calculation, inter row shading solar"
category: Design & Sizing
image: assets/img/img-600x400-4.jpg
image_alt: "Ground-mounted solar rows on open land viewed from the side, showing clear gaps between tilted module rows"
image_caption: "Row pitch is set by the shadow a tilted row casts at the lowest sun angle the design must tolerate."
read_time: 8
quick_answer: "Row pitch equals the module's horizontal projection plus the shadow it casts: **pitch = D × cos β + (D × sin β) ÷ tan α**, where α is the noon solar altitude at winter solstice. At latitude 30° with a 2.0 m module at 30°, that is **3.08 m** and a GCR of about **0.65**."
---

## The geometry behind row spacing

Ground-mounted arrays are arranged in parallel rows, and each row shades the one behind it when the sun is low. Spacing is therefore a geometric problem with three inputs: the module's slope length, the tilt angle and the solar altitude at the moment you choose to design for.

The top edge of a tilted row sits at height `h` above the ground. The shadow it casts extends horizontally by `h` divided by the tangent of the solar altitude. The next row must start beyond that shadow, measured from the back edge of the first row.

:::formula
h = D × sin β
L = h ÷ tan α
pitch = D × cos β + L
where D is module slope length, β is tilt, α is solar altitude
:::

Note what the formula ignores: the module's bottom edge is assumed to sit at ground level. If the array is raised on posts, the shadow starts from the actual top-edge height, and the geometry changes. For most ground mounts the bottom edge is 0.5 m to 1.0 m above grade, which reduces the effective shadow slightly but also raises the top edge, so the net effect is small.

## Solar altitude at the design date

The design moment is almost always the winter solstice at solar noon, because that is when the noon sun is lowest and shadows are longest.

:::formula
Northern hemisphere: α = 90° − latitude − 23.44°
Southern hemisphere: α = 90° − |latitude| − 23.44° at the June solstice
:::

The 23.44° term is the Earth's axial tilt. At the equator the winter solstice noon altitude is 66.56°; at latitude 50° it is 16.56°; at latitude 66.5°, inside the Arctic Circle, it reaches zero and the sun does not rise.

Designing for noon alone gives the minimum spacing that avoids shade at the worst moment. Many designers use 9:00 to 15:00 solar time instead, because the sun is both lower and off-axis then, and the shadow across the row is longer. That choice raises the pitch by 15% to 30% and lowers the GCR accordingly. It is a commercial decision: more spacing costs land, less spacing costs winter yield.

## Worked example at latitude 30°

Take a 2.0 m module at 30° tilt, on a site at latitude 30° north.

:::formula
α = 90° − 30° − 23.44° = 36.56°
h = 2.0 × sin 30° = 1.00 m
L = 1.00 ÷ tan 36.56° = 1.00 ÷ 0.742 = 1.35 m
pitch = 2.0 × cos 30° + 1.35 = 1.73 + 1.35 = 3.08 m
:::

The row pitch is 3.08 m. Each row occupies 2.0 m of module slope but only 1.73 m of ground projection, so 1.35 m of the pitch is empty ground that exists purely to clear the winter shadow.

If the same array were designed for 9:00 to 15:00 instead of noon, the relevant altitude at latitude 30° on the winter solstice is roughly 27°, giving L = 1.00 ÷ 0.51 = 1.96 m and a pitch of 3.69 m. That is 20% more land for the same array.

## Ground coverage ratio and land use

The ground coverage ratio, or GCR, expresses how much of the site is covered by modules:

:::formula
GCR = module area ÷ land area = D ÷ pitch
GCR = 2.0 ÷ 3.08 = 0.65
:::

A GCR of 0.65 means 65% of the ground is under module, and 35% is access and shadow clearance. Some designers instead define GCR on the horizontal projection of the module, which gives 1.73 ÷ 3.08 = 0.56 for the same array. State which definition you are using, because mixing them causes land-area estimates to be wrong by 15%.

GCR converts directly into capacity per hectare once the module power density is known. A 550 W module of 2.0 m × 1.0 m has a density of 275 W/m².

| Latitude | Noon altitude, winter solstice | Shadow behind a 1.0 m row | Pitch for 2.0 m module at 30° | GCR | Approx. MWp per hectare |
| --- | --- | --- | --- | --- | --- |
| 20° | 46.6° | 0.95 m | 2.68 m | 0.75 | 2.05 |
| 30° | 36.6° | 1.35 m | 3.08 m | 0.65 | 1.79 |
| 40° | 26.6° | 2.00 m | 3.73 m | 0.54 | 1.47 |
| 50° | 16.6° | 3.36 m | 5.09 m | 0.39 | 1.08 |
| 60° | 6.6° | 8.70 m | 10.43 m | 0.19 | 0.53 |

The last row shows why ground-mount solar is rare at high latitudes: the land required per megawatt roughly quadruples between latitude 30° and 60° for the same tilt. Designers there reduce tilt, accept more winter shading, or move to vertical bifacial east-west configurations.

## Terrain, azimuth and practical margins

The flat-ground formula is a starting point. Real sites need adjustments.

- **Sloping ground.** A slope falling away in the shadow direction increases the height difference between rows and requires more spacing. A slope rising toward the back row reduces it. Survey the ground profile along the shadow direction, not just the average gradient.
- **Azimuth deviation.** When the design sun is not perpendicular to the rows, only the component of the shadow across the rows matters. Multiply the shadow length by the cosine of the angle between the sun's azimuth and the row normal.
- **Tracker layouts.** Single-axis trackers use much lower GCR, often 0.30 to 0.45, because the rows rotate and need room to avoid shading each other at low sun angles.
- **Access and drainage.** Add width for service vehicles, cable trenches, drainage channels and fire access. These often consume 5% to 10% of the site independent of shading.
- **Fencing and setbacks.** Planning conditions frequently require boundary setbacks that reduce usable area well below the geometric GCR.

:::tip Test two spacings, not one
Model the array at the noon-based pitch and at a 15% wider pitch, and compare annual energy against land cost. Inexpensive land usually favours wider spacing; constrained sites favour tighter GCR with accepted winter loss.
:::

## Frequently asked questions

### What is a typical GCR for a ground-mount solar farm?

Fixed-tilt arrays commonly run 0.35 to 0.55 on real sites, with the upper end at low latitudes and low tilt. The geometric maximum from winter-solstice spacing is often higher than the practical value once access, drainage and setbacks are included.

### Should row spacing be based on noon or on 9:00 to 15:00?

Noon gives the minimum spacing and accepts some shade in the early morning and late afternoon of midwinter. The 9:00 to 15:00 window costs more land but protects winter yield. Most utility designs use a window rather than noon alone.

### How do I calculate spacing for a tracker?

Trackers rotate, so spacing depends on the worst-case rotation angle and the module width in that position. Manufacturers publish minimum pitch tables for their specific tracker geometry; use those rather than a fixed-tilt formula.

### Does row spacing change with module size?

Yes. Pitch scales with the module's slope length, so larger-format modules need proportionally more spacing at the same tilt. Capacity per hectare stays roughly constant because the module's power also scales with its area.

## Bottom line

Fix the design sun angle first, then apply the pitch formula, then check the result against the site's real constraints: slope, access, drainage and setbacks. A GCR of 0.6 to 0.7 is workable at low latitudes, while 0.4 or lower is realistic beyond latitude 45°. Use the [PV sizing calculator](pv-sizing-calculator.html) to convert the resulting module count into annual yield, and the [mounting structures guide](solar-mounting-structures-guide.html) for the foundations and frames that hold the rows in place.
