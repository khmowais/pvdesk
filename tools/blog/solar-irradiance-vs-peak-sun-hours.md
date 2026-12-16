---
order: 4
title: "Solar Irradiance vs Peak Sun Hours: What the Numbers Mean"
description: "Irradiance in W/m², irradiation in kWh/m² and peak sun hours are three different things. Learn the conversions, global ranges and why 4.5 PSH is not 4.5 hours of sun."
keywords: "peak sun hours, solar irradiance, solar insolation, kwh m2 per day solar, peak sun hours vs hours of sunlight, plane of array irradiance"
category: Design & Sizing
image: img/img-600x400-4.jpg
image_alt: "Pyrheliometer and irradiance sensors mounted beside a solar array on a clear day"
image_caption: "Irradiance is a power measurement taken at an instant; peak sun hours compress a whole day of energy into an equivalent number of hours."
read_time: 7
quick_answer: "**Irradiance** is instantaneous power per area in W/m². **Irradiation** is energy per area over a day in kWh/m². **Peak sun hours** are daily irradiation divided by 1 kW/m², so 5.4 kWh/m²/day equals **5.4 PSH** — not 5.4 hours of sunshine."
---

## Irradiance, irradiation and peak sun hours

The three terms describe the same sunlight at different levels of aggregation, and mixing them up is the most common source of errors in yield estimates.

- **Irradiance** is a power density, measured in watts per square metre. It changes minute by minute as clouds pass and as the sun moves. A clear midday at sea level might read 850 W/m² to 950 W/m².
- **Irradiation**, also called insolation, is energy density over a period, measured in kilowatt-hours per square metre per day, or in megajoules per square metre per day. It is the integral of irradiance over time.
- **Peak sun hours** express daily irradiation as the number of hours the sun would need to shine at exactly 1000 W/m² to deliver the same energy.

:::formula
Peak sun hours = daily irradiation (kWh/m²) ÷ 1 kW/m²
Daily energy = array kWp × peak sun hours × performance ratio
:::

The 1000 W/m² reference is not arbitrary. It is the irradiance used for standard test conditions, together with a 25 °C cell temperature and the AM1.5 spectrum. Peak sun hours therefore convert directly into the units that module ratings use.

## Converting between the units

Most confusion comes from unit conversions rather than physics. One kilowatt-hour equals 3.6 megajoules, so a site reporting 19.4 MJ/m²/day is reporting 5.4 kWh/m²/day.

| Quantity | Common unit | What it describes |
| --- | --- | --- |
| Irradiance | W/m² | Instantaneous power density |
| Irradiation, daily | kWh/m²/day | Energy density over one day |
| Irradiation, daily | MJ/m²/day | Same energy, SI unit (divide by 3.6) |
| Peak sun hours | h/day | Daily irradiation divided by 1 kW/m² |
| Standard test conditions | 1000 W/m², 25 °C, AM1.5 | Module nameplate reference |

Three worked conversions:

1. A site with 5.4 kWh/m²/day on the array plane has **5.4 peak sun hours**.
2. A dataset in MJ gives 19.4 MJ/m²/day. Divide by 3.6 to get 5.39 kWh/m²/day, so **5.4 PSH**.
3. An irradiance logger records 850 W/m² for six hours and nothing otherwise. Energy is 0.85 kW/m² × 6 h = 5.1 kWh/m², so **5.1 PSH**.

That third example already shows why peak sun hours are an equivalent, not a clock.

## Why 4.5 peak sun hours is not 4.5 hours of sun

A day with 4.5 peak sun hours might have 13 hours between sunrise and sunset. Divide 4.5 kWh/m² by 13 hours and the average irradiance is 346 W/m². The sun was up for 13 hours, but it only delivered the energy of 4.5 hours at full standard irradiance.

This matters in three places:

- **Power sizing.** Inverter and cable ratings follow instantaneous power, which peaks near midday. Peak sun hours say nothing about that peak.
- **Thermal behaviour.** A long day at moderate irradiance heats the module differently from a short day at high irradiance.
- **Clipping and curtailment.** Two sites with identical daily irradiation can have very different peak power, so the same DC/AC ratio behaves differently.

Peak sun hours also cannot exceed the daylight length, but they can come close on a high-altitude tropical day where irradiance stays near 1000 W/m² for several hours. Conversely, a hot desert day with 7 PSH still has a lower instantaneous peak than the nameplate suggests, because the 1000 W/m² reference is rarely sustained for long.

:::note Nameplate power is not a field expectation
A 400 W module does not produce 400 W for every peak sun hour. It produces 400 W only at 1000 W/m² and 25 °C cell temperature. Real modules run hotter and often see less than 1000 W/m², which is why the performance ratio sits around 0.75 to 0.85 rather than 1.0.
:::

## Typical ranges around the world

The values below are indicative annual averages on a horizontal plane. They are useful for early planning and useless for a final design, because monthly variation and local terrain matter more than the regional average.

| Location type | Indicative daily irradiation (kWh/m²/day) | Peak sun hours |
| --- | --- | --- |
| Hot desert, high altitude | 6.0–7.5 | 6.0–7.5 |
| Mediterranean and semi-arid | 4.5–5.5 | 4.5–5.5 |
| Continental temperate | 3.5–4.5 | 3.5–4.5 |
| Tropical, humid | 4.0–5.5 | 4.0–5.5 |
| Temperate maritime, northwest Europe | 2.5–3.5 | 2.5–3.5 |
| Polar, strong seasonal swing | 0.3–6.0 | 0.3–6.0 |

Seasonal spread is larger than the table suggests. A site averaging 3.0 kWh/m²/day across the year might see 0.6 in December and 5.5 in June. Off-grid systems should be sized on the worst month, not the annual average, or the battery will be empty every winter. Grid-tied systems usually use the annual figure because the grid absorbs the seasonal mismatch.

## Horizontal versus plane-of-array

Weather datasets usually report **global horizontal irradiance**, the energy falling on a flat surface. Modules are almost never flat. Tilting them toward the equator raises the annual energy received at mid and high latitudes because the array faces the sun more directly and intercepts more of the direct beam.

The difference is called the tilt or transposition gain. At latitude 40°, a 30° tilt typically collects 8% to 15% more annual energy than a horizontal surface, with the gain concentrated in winter when the sun is low. Near the equator the gain is small, and in the tropics a tilt chosen for self-cleaning may matter more than yield.

Diffuse conditions change the picture. Under heavy overcast, a tilted plane can collect slightly less than a horizontal one because it sees more sky and less ground-reflected light. Sites with a high diffuse fraction therefore gain less from tilt than clear sites.

Use plane-of-array irradiation for every yield calculation, and state which plane you used. A yield estimate built on horizontal data and applied to a 35° array will understate production by around a tenth at mid latitudes.

## Frequently asked questions

### Are peak sun hours the same as daylight hours?

No. Daylight hours count time between sunrise and sunset. Peak sun hours count energy, normalised to 1000 W/m². A 14-hour winter day in a cloudy climate might deliver only 1.5 peak sun hours.

### Why does my system produce less than kWp × peak sun hours?

Because peak sun hours ignore temperature, inverter conversion, soiling, cabling and shading losses. Multiply by a performance ratio of roughly 0.75 to 0.85 to get a realistic daily energy figure.

### Do peak sun hours change with array tilt and orientation?

Yes. Peak sun hours are always measured on a stated plane. A tilted array at a good azimuth sees more peak sun hours per day than a horizontal surface at the same site, while an east-facing array sees fewer than a south-facing one.

### Where do I find reliable irradiation data for my site?

National meteorological services, satellite-derived datasets and PV design tools all publish long-term averages. Prefer at least ten years of data, check the plane and the uncertainty, and confirm with a local irradiance measurement for large projects.

## Bottom line

Treat irradiance as power, irradiation as daily energy, and peak sun hours as energy expressed in standard-test units. Multiply array kWp by peak sun hours and a realistic performance ratio to get daily energy, and never read peak sun hours as a count of sunny clock hours. For a first estimate, the [PV sizing calculator](pv-sizing-calculator.html) applies these conversions for you; for the tilt angle that maximises plane-of-array irradiation at your latitude, see the [tilt angle guide](solar-tilt-angle-guide.html).
