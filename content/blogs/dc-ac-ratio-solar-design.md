---
order: 2
title: "DC/AC Ratio in Solar Design: Clipping and the Right Number"
description: "How the DC/AC ratio works in PV design, why inverters clip, typical overload factors by system type, and a worked hourly example at a ratio of 1.33."
keywords: "dc ac ratio solar, inverter clipping, solar overload factor, pv array oversizing, dc to ac ratio, inverter undersizing solar"
category: Design & Sizing
image: assets/img/img-600x400-2.jpg
image_alt: "Ground-mounted solar array with a compact inverter cabinet, showing the DC to AC sizing relationship"
image_caption: "The DC/AC ratio compares array nameplate power at standard test conditions with the inverter's continuous AC rating."
read_time: 7
quick_answer: "The DC/AC ratio is array kWp divided by inverter AC kW. Most systems run **1.1 to 1.3**, which clips a small slice of midday energy but produces more annual kWh per inverter. Model the actual site before going above **1.35**, and use the [PV sizing calculator](pv-sizing-calculator.html) to check the energy trade."
---

## What the DC/AC ratio measures

A PV system carries two power ratings that are easy to confuse. The DC rating is the sum of module nameplate power at standard test conditions, written in kWp. The AC rating is the inverter's continuous output in kW. The DC/AC ratio divides one by the other:

:::formula
DC/AC ratio = total module power (kWp) ÷ inverter AC rating (kW)
Example: 10.0 kWp ÷ 8.0 kW = 1.25
:::

A ratio above 1.0 means the array can, at times, offer more DC power than the inverter can convert. That is normal and deliberate. Modules rarely reach nameplate in the field, while the inverter is the expensive item per kW, so a system at 1.3 is not "30% oversized" in any wasteful sense.

Datasheets also call it the overload or sizing factor. Check which definition a document uses: a ratio quoted against maximum DC input is not the same as one quoted against continuous AC output.

## Why inverters clip and what it costs

An inverter has a hard ceiling on AC output. When available DC power rises above it, the inverter holds output steady and the surplus is not converted. This is **clipping**. The array is still working; the inverter has run out of capacity.

Clipping starts at roughly the AC rating divided by conversion efficiency. A 7.5 kW inverter at 97% efficiency begins clipping when the array offers about 7.7 kW, and the power curve flattens into a horizontal top.

The lost energy comes from a narrow band of hours and forms only on clear days. In monitoring, clipping shows as a flat top on the power curve at the same level every clear afternoon, matching the inverter rating while DC voltage stays high.

:::formula
Clipping loss = (E_DC available − E_AC delivered) ÷ E_DC available
Annual yield ≈ P_DC × PSH × PR × (1 − clipping loss)
:::

## Typical ratios by system type

The right ratio depends on the irradiance profile, the tariff and the relative cost of modules and inverters. These ranges are planning benchmarks, not rules.

| System type | Typical DC/AC ratio | Reason |
| --- | --- | --- |
| Residential roof, area-limited | 1.05–1.20 | Roof caps the array, so extra DC is not available |
| Residential roof, unshaded | 1.20–1.30 | Modules cost less per kW than inverter capacity |
| Commercial and industrial | 1.15–1.35 | Load shape and demand charges drive the choice |
| Utility fixed-tilt | 1.25–1.40 | Cool temperatures, high irradiance, tight margins |
| East-west or high latitude | 1.25–1.45 | Flat DC profile with a lower peak |
| Off-grid with battery | 0.9–1.10 | The inverter must also carry loads directly |

Every inverter datasheet states a maximum DC input power, often 1.3 to 1.5 times the AC rating. Staying inside it is a warranty condition.

## Worked example: one clear day at 1.33

Take a 10 kWp array with a 7.5 kW inverter, a ratio of 1.33. The table shows DC power available at the array and the AC power delivered, with conversion losses left out so clipping stays visible.

| Time | DC available (kW) | AC delivered (kW) | Clipped (kW) |
| --- | --- | --- | --- |
| 06:00 | 0.3 | 0.3 | 0 |
| 07:00 | 1.3 | 1.3 | 0 |
| 08:00 | 2.9 | 2.9 | 0 |
| 09:00 | 4.6 | 4.6 | 0 |
| 10:00 | 6.3 | 6.3 | 0 |
| 11:00 | 7.7 | 7.5 | 0.2 |
| 12:00 | 8.6 | 7.5 | 1.1 |
| 13:00 | 8.3 | 7.5 | 0.8 |
| 14:00 | 7.2 | 7.2 | 0 |
| 15:00 | 5.6 | 5.6 | 0 |
| 16:00 | 3.6 | 3.6 | 0 |
| 17:00 | 1.7 | 1.7 | 0 |
| 18:00 | 0.5 | 0.5 | 0 |
| **Day total** | **58.6 kWh** | **56.5 kWh** | **2.1 kWh** |

The array offers 58.6 kWh and the inverter delivers 56.5 kWh, so 2.1 kWh, about 3.6%, is clipped on this day. Cloud, haze and low winter sun remove most of the surplus, so annual clipping at this ratio usually lands near 1% to 2%.

Compare with an 8 kWp array on the same inverter. At 5.86 kWh per kWp it would deliver about 46.9 kWh. Adding the last 2 kWp lifts daily output by 9.6 kWh, roughly 20% more energy, and gives up 2.1 kWh to clipping. The trade is worth it if the extra modules cost less than the energy they forgo over the system life.

## When a high ratio pays off, and when to stay near 1.0

Ratios of 1.25 to 1.40 tend to be right when irradiance is moderate, the array faces east and west, bifacial rear gain is expected, or inverter capacity is expensive relative to modules. In hazy or high-latitude locations the array rarely approaches nameplate.

Stay near 1.0 to 1.1 when:

- Irradiance is very high and the sky is clear most of the year, such as high-altitude desert sites.
- Export is capped by a grid connection limit or a feed-in contract, so extra DC cannot be sold.
- The unit is a hybrid inverter that must also pass through loads or charge a battery, leaving less AC headroom.
- Monitoring already shows long flat tops across several months.

Cold ambient temperatures raise DC output and argue for a slightly lower ratio; soiling and ageing modules argue for a higher one. Check the datasheet's maximum DC power and per-MPPT current before committing, since exceeding either can void the warranty. The [inverter sizing guide](solar-inverter-sizing-guide.html) covers those limits in detail.

## Frequently asked questions

### Does clipping damage the inverter?

No. The inverter is running at its rated continuous output, which is what it was built for. Damage risk comes from overvoltage, overcurrent or restricted cooling, not from holding rated power for a few hours.

### Is a DC/AC ratio above 1.3 allowed by warranty?

Only if it stays inside the datasheet's maximum DC input power and current limits. Many modern inverters allow 1.5, while older or smaller units may cap out near 1.2.

### How much annual energy does clipping really lose?

Under 1% at 1.2, about 1% to 2% at 1.3, and 2% to 4% at 1.4. The figures depend on the irradiance profile and temperature, so model the site.

### Can I add modules later without replacing the inverter?

Sometimes, up to the DC power and current limits. Check cold-weather string voltage and per-MPPT current first, and confirm the firmware handles the new configuration.

## Bottom line

Choose the ratio from the site's irradiance profile, not from habit. 1.2 to 1.3 suits most residential and commercial roofs, 1.25 to 1.4 suits utility and east-west layouts, and 1.0 stays correct where export is capped. Keep within the datasheet's DC limits, then use the [PV sizing calculator](pv-sizing-calculator.html) to compare annual yield at two or three ratios.
