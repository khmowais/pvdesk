---
order: 6
title: "Bifacial Solar Panels: Rear Yield, Height and Albedo"
description: "How bifacial modules collect reflected light, what albedo, mounting height and tilt do to rear yield, and when the extra cost does not pay back."
keywords: "bifacial solar panels, bifacial gain, bifaciality factor, albedo solar, bifacial module height, bifacial vs monofacial"
category: Design & Sizing
image: assets/img/img-600x400-6.jpg
image_alt: "Elevated bifacial solar modules on a light gravel surface showing the reflective ground beneath the array"
image_caption: "Rear yield depends on how much light the ground reflects, how high the modules sit and how much of the sky the back of the module can see."
read_time: 8
quick_answer: "A bifacial module adds power from light hitting its rear face, equal to **bifaciality × rear irradiance**. Typical gains run **3% to 6% on roofs** and **5% to 15% on elevated ground mounts** with a bright surface. Design for the conservative end and confirm the rear is not shaded."
---

## How a bifacial module makes extra power

A bifacial module has photovoltaic cells on a transparent or partially transparent back sheet, so light arriving at the rear generates current as well. The datasheet gives a **bifaciality factor**, the ratio of rear efficiency to front efficiency. Typical values are 0.70 to 0.80 for PERC cells, around 0.80 for TOPCon and 0.85 to 0.90 for heterojunction.

The rear contribution is proportional to the light it receives, scaled by that factor:

:::formula
Power = P_STC × (G_front ÷ 1000) × (1 + BF × R_rear)
where BF is the bifaciality factor and R_rear is rear ÷ front irradiance
:::

A 400 W module with BF 0.80, front irradiance 1000 W/m² and rear irradiance 120 W/m² gives R_rear = 0.12, so the gain is 0.80 × 0.12 = 9.6%, and the module produces about 438 W. That is a real gain, but it depends entirely on light reaching the back, which the designer controls through albedo, height and spacing.

Rear irradiance is never uniform. It is strongest near the row edges and weakest at the bottom of the module, where the next row blocks the ground reflection. That non-uniformity is the reason bifacial strings need more care than monofacial ones.

## Albedo: the ground decides half the gain

Albedo is the fraction of incoming light a surface reflects. It sets the ceiling on rear irradiance for a ground-mounted array, and it varies more than most designers expect.

| Surface | Indicative albedo |
| --- | --- |
| Fresh snow | 0.80–0.90 |
| Aged or patchy snow | 0.45–0.70 |
| White single-ply roof membrane | 0.60–0.80 |
| Light concrete or pale pavers | 0.25–0.40 |
| Sand | 0.20–0.35 |
| Green grass | 0.20–0.25 |
| Dry grass or stubble | 0.15–0.25 |
| Gravel and crushed stone | 0.15–0.25 |
| Dark asphalt | 0.05–0.15 |
| Open water | 0.05–0.10 |

These are planning values; real albedo changes with sun angle, moisture and surface ageing. Wet grass reflects less than dry grass, and a dusty white membrane drops toward concrete values within a season.

The table explains most of the spread in reported bifacial gains. An array over dark asphalt on a rooftop will collect almost nothing at the rear. The same modules over light gravel at 1.2 m clearance can collect several percent.

## Height, tilt and row spacing

Three geometric variables decide how much reflected light reaches the back face.

**Mounting height.** Rear irradiance rises quickly with clearance. At 0.2 m above a surface, the back of the module sees a narrow strip of ground and a lot of nearby structure. At 1 m, it sees a wide field. Above about 1.5 m the gain flattens, because the rear view is already dominated by the ground and the sky.

**Tilt.** Lower tilts expose more of the rear surface to the ground and to low-angle reflections. Tilts between 10° and 25° usually collect the most rear light. A steep 45° array faces the rear upward into the sky, which contributes diffuse light but little reflection.

**Row spacing.** Wider pitch means less rear shading from the neighbouring row. A ground coverage ratio near 0.3 to 0.45 leaves plenty of ground visible from the back. Dense layouts above 0.6 lose much of the bifacial advantage, which is a direct trade against land use.

| Mounting situation | Indicative rear gain |
| --- | --- |
| Flush roof mount, 0.1 m clearance, dark surface | 0–3% |
| Tilted roof mount, 0.3 m clearance | 3–6% |
| Ground mount, 1.0 m, grass | 5–9% |
| Ground mount, 1.0 m, light gravel or concrete | 8–12% |
| Ground mount, 1.5 m, snow or white membrane | 10–20% |

The last row is the optimistic end and assumes no rear shading, a clean surface and a module with a high bifaciality factor. Do not use it as a design assumption.

## String layout and mismatch risk

Rear irradiance varies across an array in ways the front never does. Edges of a row collect more reflected light than the middle, the bottom of a module collects less than the top, and the first row of a block behaves differently from the interior rows.

Practical rules that avoid most problems:

- **Keep strings within one row position.** Do not mix first-row and interior-row modules on the same MPPT, because their rear irradiance differs through the day.
- **Do not mix bifacial and monofacial modules on one tracker.** The maximum power points sit at different currents, and the tracker settles between them.
- **Account for rear gain when checking the DC/AC ratio.** A 10% rear gain effectively raises array kWp, so a design at 1.30 becomes closer to 1.43 at peak. That is usually acceptable, but it should be a deliberate choice rather than a surprise.
- **Check the rear for obstructions.** Rails, cable trays, ballast blocks and structural bracing all cast rear shadows that cost more than their area suggests.

## When bifacial does not pay

Bifacial modules cost more per watt than monofacial equivalents, and the premium only makes sense when the rear can collect light.

- **Flush rooftop mounting.** With 100 mm to 150 mm clearance over a dark roof, rear gain is often under 3%, which rarely covers the price difference.
- **Dark or obstructed ground.** Asphalt, dense vegetation and shaded courtyards reflect little.
- **Steep tilt on a dark surface.** The rear faces the sky rather than the ground.
- **Small systems.** The absolute gain in kWh may be too small to justify a more complex design and a wider set of parts.
- **Snow-free, dusty sites with frequent soiling.** Rear surfaces are hard to clean, and accumulated dust on the back cannot be reached without dismantling.

Where bifacial does pay: elevated ground mounts over light gravel or concrete, carports and canopies where the underside is open, snow-prone sites in spring, and large utility arrays where a 5% gain on tens of megawatts is significant.

## Frequently asked questions

### Is bifacial gain included in the module's nameplate rating?

No. The nameplate rating is a front-side measurement at standard test conditions. Rear gain is additional and must be modelled separately, which is why bifacial systems are sometimes quoted with a "bifacial equivalent" rating.

### Does bifacial work on a white roof?

Yes, a white membrane with albedo around 0.7 is one of the better roof surfaces. The limiting factor is usually clearance: a flush mount leaves little room for reflected light to reach the back, so gains stay modest.

### How much extra energy does bifacial produce in a year?

On an elevated ground mount over light gravel, 6% to 10% is a reasonable planning figure in a sunny climate. On a flush roof, 1% to 3% is more realistic. Model the specific geometry rather than applying a single number.

### Can I retrofit bifacial modules to an existing monofacial array?

You can, but mixing them on one MPPT creates mismatch. If the existing inverter has spare MPPT capacity and the new modules face the same direction, a separate tracker makes the retrofit workable.

## Bottom line

Bifacial modules are worth their premium only when the rear face can see a bright, unshaded surface. Check albedo first, then clearance, then tilt and row spacing, and design strings so that modules with similar rear irradiance share a tracker. Use a conservative 3% to 6% for roofs and 5% to 10% for well-exposed ground mounts, and let the [PV sizing calculator](pv-sizing-calculator.html) show what that gain does to annual yield. For the row spacing that governs rear shading, see the guide to [ground-mount spacing](solar-ground-mount-spacing.html).
