---
order: 24
title: "Battery C-Rate in Solar Storage: Charge and Discharge Limits"
description: "C-rate sets how fast a solar battery can charge and discharge. Learn the maths, typical limits for lead-acid and lithium, and how to match battery power to loads."
keywords: "battery C-rate, solar battery charge rate, battery discharge rate, LFP C-rate, lead-acid charge current, battery power rating"
category: Batteries & Storage
image: img/img-600x400-6.jpg
image_alt: "Battery monitor showing charge and discharge current for a solar storage bank"
image_caption: "C-rate links a battery's amp-hour capacity to the current it can safely accept or deliver."
read_time: 7
quick_answer: "C-rate is the current divided by the battery's amp-hour capacity. A **0.5C** rate on a 200 Ah battery is **100 A**; at 48 V that is roughly **5 kW**. Check charge and discharge limits separately, because lithium and lead-acid batteries accept charge much more slowly than they can deliver it, and cold temperatures reduce both."
---

## What C-rate actually means

A battery's C-rate expresses current as a multiple of its capacity in amp-hours. A 1C discharge empties a fully charged battery in one hour at a constant current; 0.5C takes about two hours; 0.2C takes about five hours. The definition is:

:::formula
I (A) = C-rate × C_nominal (Ah)
P (kW) ≈ C-rate × Nominal energy (kWh)
:::

For a 10 kWh, 48 V battery, the nominal capacity is 10,000 ÷ 48 ≈ **208 Ah**. A 0.5C rate is therefore about **104 A**, and at 48 V that is roughly **5 kW**. On a 51.2 V LFP pack the same current gives about 5.3 kW, which is why it helps to calculate with the actual nominal voltage rather than assuming 48.0 V.

Two cautions apply. First, C-rate is defined on amp-hours, not kilowatt-hours, so a 24 V battery and a 48 V battery with the same kWh have different Ah ratings and different currents for the same C-rate. Second, the one-hour rule is exact only for an ideal battery. Lead-acid capacity falls at high discharge rates (the Peukert effect), so a 100 Ah flooded battery discharged at 0.5C delivers noticeably less than 100 Ah before reaching its cut-off voltage.

## Charge and discharge limits are not the same

Batteries usually accept charge more slowly than they deliver it. The table gives typical continuous values for solar storage; the manufacturer's datasheet always overrides it.

| Chemistry | Typical charge C-rate | Typical discharge C-rate | Notes |
| --- | --- | --- | --- |
| Flooded lead-acid | 0.10 to 0.20C | 0.10 to 0.20C | Longer absorption charge; water loss at high rates |
| AGM lead-acid | 0.15 to 0.30C | 0.20 to 0.30C | Heat builds up if charge current is too high |
| Gel lead-acid | 0.10 to 0.20C | 0.10 to 0.20C | Lower charge acceptance than AGM |
| LFP (LiFePO4) | 0.30 to 0.50C | 0.50 to 1.0C | BMS limits current and blocks cold charging |
| NMC lithium | 0.50 to 1.0C | 0.50 to 1.0C | Higher energy density, tighter thermal limits |

A battery may allow a higher short-duration discharge for motor starts, often 1C to 2C for a few seconds, while its continuous rating stays at 0.5C. Those are different numbers on the datasheet. Using the surge rating for continuous loads overheats cells and shortens life.

## Worked example: a 10 kWh battery at 0.5C

Take a 48 V nominal, 200 Ah LFP battery, rated 10.24 kWh. Its recommended continuous discharge is 0.5C, or 100 A.

- **Continuous power:** 100 A × 48 V = 4.8 kW at nominal voltage. At 46 V near the end of discharge, the same 100 A gives 4.6 kW.
- **A 5 kW load:** the inverter draws 5,000 ÷ (0.95 × 48) ≈ 110 A, which is 0.55C. That is close to the limit; at 46 V the current rises to about 114 A. A battery with a 100 A BMS would clip the inverter to roughly 4.4 kW.
- **Charge side:** if the inverter's maximum charge current is 80 A, the battery sees 0.4C, within a typical LFP charge limit. If the array can produce more, the inverter throttles it.
- **Time at 0.5C:** about two hours from full to empty, ignoring efficiency and voltage sag. Delivered energy is lower than nominal because of round-trip losses and the BMS reserve at the bottom.

The example shows why a battery's kWh rating alone does not tell you what inverter it can support. The same 10 kWh pack with a 0.2C limit would deliver only 2 kW.

## What limits the real current

Several limits act at once, and the smallest one wins:

- **Inverter charge current setting.** A 5 kW hybrid might cap battery charging at 80 A, regardless of how much PV is available.
- **Battery BMS.** The BMS reports charge and discharge current limits, often tapering them near full or empty and at temperature extremes.
- **Array or grid capacity.** A 4 kW array cannot sustain 5 kW of charging; a grid connection limited by the main breaker cannot either.
- **Cable and fuse ratings.** A 100 A continuous current needs conductors and a fuse rated for it, with derating for high ambient temperature.
- **Temperature.** LFP discharge capacity falls to roughly 85 to 90% at 0°C and lower still at −20°C. Charging LFP below 0°C is normally blocked unless the pack is heated. Lead-acid loses capacity in the cold and accepts charge more slowly.
- **Generator size.** A generator charging a 48 V bank at 100 A must supply about 5.5 to 6 kW of DC charging plus the house load. Running a large generator at a small fraction of its rating for hours is inefficient and can damage diesel engines.

For lead-acid, charge acceptance also tapers as the battery fills, so the last part of the charge takes much longer than the bulk stage. A 0.2C bulk rate may fall to 0.05C or less during absorption.

## Matching battery power rating to your loads

Work from the inverter's maximum output, not the average load:

1. Note the inverter's continuous AC rating and its surge rating and duration.
2. Convert to DC current at the lowest battery voltage: I = P ÷ (efficiency × V_min).
3. Require the battery's continuous discharge rating to exceed the continuous current, and its short-duration rating to exceed the surge current.
4. Divide by the per-module current rating to find how many parallel modules are needed.

An 8 kW inverter at 48 V draws about 8,000 ÷ (0.95 × 46) ≈ **183 A** at low state of charge. Two 100 Ah LFP modules rated 100 A continuous each, paralleled, give 200 A and cover it; a single 200 Ah module with a 100 A BMS does not, even though its energy rating looks generous. If the inverter can surge to 12 kW, the battery bank must supply roughly 275 A for the stated surge time, or the inverter will trip on motor starts.

## Frequently asked questions

### Is a higher C-rate better for solar?

Not automatically. A higher discharge rating means the battery can support a larger inverter, but high charge and discharge rates usually reduce cycle life and increase heat. Most home batteries are happiest at 0.2C to 0.5C for daily cycling.

### What is a 1C rate in kW for a 5 kWh battery?

About 5 kW, because C-rate multiplied by nominal energy gives approximate power. At 48 V nominal, 1C on a 5 kWh battery is roughly 104 A. The exact figure depends on the nominal voltage and efficiency.

### Can I charge a lithium battery at 1C?

Some LFP and NMC cells allow it, but the battery's BMS and datasheet set the real limit, and many stationary packs cap charging at 0.5C or less. Charging faster also produces more heat and can shorten life, so there is little benefit for a battery that charges over several sunny hours.

### Why does my battery charge slower in winter?

Cold cells accept less current and have lower capacity. LFP charging is typically blocked near 0°C to prevent lithium plating. A heated battery enclosure or a BMS-controlled heater restores normal charge rates, at the cost of some energy.

## Bottom line

Treat C-rate as the bridge between energy and power. Convert the inverter's continuous and surge output into DC current at the lowest battery voltage, then confirm that the battery's BMS and datasheet allow it for the required duration. Use the [battery calculator](battery-calculator.html) for usable energy and the [hybrid inverter sizing guide](hybrid-inverter-battery-sizing.html) to check surge loads, and remember that cold weather reduces both capacity and the current a battery will accept.
