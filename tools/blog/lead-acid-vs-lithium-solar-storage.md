---
order: 28
title: "Lead-Acid vs Lithium Solar Batteries: Real Lifecycle Cost"
description: "Compare lead-acid and lithium solar batteries on usable depth of discharge, cycle life, efficiency and lifetime cost, with a worked example and when lead-acid wins."
keywords: "lead-acid vs lithium solar battery, solar battery lifecycle cost, AGM vs lithium, flooded lead-acid solar, battery cost per kWh, solar battery replacement"
category: Batteries & Storage
image: img/img-600x400-4.jpg
image_alt: "Flooded lead-acid battery bank beside a lithium iron phosphate solar battery"
image_caption: "Sticker price per battery is misleading; usable energy, cycle life and efficiency decide the cost per delivered kWh."
read_time: 8
quick_answer: "On daily cycling, **LFP usually delivers energy at roughly half the lifetime cost of lead-acid**, because it uses 80 to 90% of its capacity instead of 50%, returns 90 to 95% of the energy put in, and lasts several times as many cycles. Lead-acid still makes sense for shallow, infrequent cycling, emergency-only backup and very tight upfront budgets where local replacement is cheap and easy."
---

## Compare usable energy, not nameplate kWh

A 12 V 200 Ah flooded battery and a 48 V 100 Ah LFP battery both carry nominal ratings that look comparable. They are not. The lead-acid battery should not be discharged below about half its capacity if it is to last, while LFP can use 80 to 90% each cycle. That means a 20 kWh lead-acid bank provides about 10 kWh of usable energy, the same as an 11 to 12 kWh LFP bank.

Three properties then drive lifetime cost:

1. **Usable depth of discharge (DoD):** how much of the nameplate capacity you can cycle.
2. **Cycle life at that DoD:** how many charge and discharge cycles the battery survives before capacity falls to an agreed end-of-life threshold.
3. **Round-trip efficiency:** how much of the energy put in comes back out, which affects both running cost and array size.

Maintenance, replacement labour, weight on the structure and temperature tolerance add to the total.

## Flooded, AGM, gel and lithium compared

The figures below are indicative industry ranges for solar storage. Cycle life depends heavily on depth of discharge, temperature and charge control.

| Property | Flooded lead-acid | AGM or gel | LFP | NMC |
| --- | --- | --- | --- | --- |
| Typical usable DoD | 50% | 50% | 80 to 90% | 80 to 90% |
| Cycle life at rated DoD | 800 to 1,500 | 500 to 1,000 | 4,000 to 8,000 | 2,000 to 4,000 |
| Round-trip efficiency | 75 to 80% | 80 to 85% | 90 to 95% | 92 to 96% |
| Maintenance | Watering, cleaning | Little | None routine | None routine |
| Venting | Hydrogen during charge | Sealed, pressure release | Fault venting only | Fault venting only |
| Approximate weight | 25 to 35 kg/kWh | 20 to 30 kg/kWh | 8 to 12 kg/kWh | 5 to 8 kg/kWh |
| Cold-weather behaviour | Capacity falls, can freeze if discharged | Similar, less tolerant of deep discharge | Charges restricted below 0°C | Slightly better cold discharge |
| Heat tolerance | Life halves per 8 to 10°C above 25°C | Similar | Better, still ages faster in heat | Similar to LFP |

Flooded batteries cost the least per nominal kWh and are simple and repairable, but they need watering, ventilation for hydrogen and a safe spill containment. AGM and gel remove watering but cost more and still dislike deep discharge. LFP carries a built-in battery management system, needs no routine watering, and holds far more usable energy per kilogram.

## Lifetime cost method with a worked example

A fair comparison spreads purchase, installation, replacement and maintenance across the energy actually delivered:

:::formula
Cost per delivered kWh = Total lifetime cost ÷ Lifetime delivered energy
Lifetime delivered energy = Usable kWh × Cycles per bank × η × Banks used
:::

Numbers below are illustrative currency units chosen only to show the method. They are not a price quote. Labour, taxes, discounting and recycling credits are excluded, and local prices will differ.

**Assumptions:** 8 kWh delivered per day, 2,920 kWh per year, 20-year horizon.

**Lead-acid option:** 20 kWh nominal flooded bank at 50% DoD gives 10 kWh usable DC. At 0.80 round-trip efficiency each cycle delivers 8 kWh at the load. At 1,000 cycles per bank, life is 8,000 kWh, or 2.7 years at 2,920 kWh per year. Over 20 years you need about 8 banks. At an assumed 2,500 units each, plus 100 units per year for watering and terminal care, total cost is 20,000 + 2,000 = 22,000 units. Lifetime energy delivered is 58,400 kWh.

**LFP option:** 10 kWh nominal at 90% DoD gives 9 kWh usable DC. At 0.92 efficiency each cycle delivers 8.28 kWh. At 5,000 cycles per bank, life is 41,400 kWh, or 14.2 years. Two banks cover 20 years at an assumed 5,000 units each, total 10,000 units.

| Item | Lead-acid (flooded) | LFP |
| --- | --- | --- |
| Nominal capacity | 20 kWh | 10 kWh |
| Usable energy per cycle at load | 8.0 kWh | 8.3 kWh |
| Cycles per bank | 1,000 | 5,000 |
| Banks needed over 20 years | 8 | 2 |
| Assumed cost per bank | 2,500 units | 5,000 units |
| Maintenance over 20 years | 2,000 units | 0 |
| Total lifecycle cost | 22,000 units | 10,000 units |
| Cost per delivered kWh | 0.38 units | 0.17 units |

Even if the lead-acid bank cost only 1,500 units, the total would be 14,000 units, or 0.24 per kWh, still above LFP. The ranking changes when the battery is barely used. If the same bank is cycled only 50 times a year, the lead-acid option lasts the full 20 years as one bank, costing 2,500 units for 8,000 kWh delivered, while LFP sits at 5,000 units for the same energy. Low utilisation favours the cheaper upfront purchase.

## Where lead-acid still makes sense

- **Seasonal cabins and emergency-only backup:** low cycle counts may never exhaust a lead-acid bank's cycle life.
- **Very tight upfront budgets with reliable local supply:** if capital is limited and replacement batteries are available nearby, lead-acid can be the practical choice.
- **Simple, repairable systems in remote locations:** a flooded battery can be checked with a hydrometer and topped up, and a failed cell can be replaced in some banks.
- **High-current engine starting:** lead-acid still excels at short, high-current bursts, though that is a different duty from solar cycling.
- **Extreme cold with high discharge rates:** lead-acid capacity suffers, but it can deliver high current and does not need a BMS to prevent charging below 0°C, provided the charge controller is set correctly.

Where daily cycling is the norm, LFP's lower lifetime cost, lower weight and maintenance-free operation usually outweigh the higher purchase price.

## Recycling, transport and end of life

Lead-acid recycling is well established. Scrap batteries have a market value, and smelters recover most of the lead and plastic, so the residual value at replacement partly offsets the next purchase. Handle them as hazardous waste because of the acid and lead content.

Lithium recycling is developing but less mature. LFP contains relatively low-value materials, so collection economics are harder than for NMC, which carries nickel and cobalt. Never put lithium batteries in general waste. Lithium cells are regulated dangerous goods for transport, with restrictions on state of charge and packaging depending on the mode and jurisdiction. Plan for collection, storage and disposal before the bank reaches end of life.

## Frequently asked questions

### Is lead-acid cheaper than lithium for solar?

Upfront, usually yes per nominal kWh. Over the life of a daily-cycled system, no: lead-acid's lower usable depth of discharge, shorter cycle life and lower efficiency typically make delivered energy cost more. For infrequent cycling, lead-acid can remain cheaper overall.

### How long does a lead-acid solar battery last?

With daily cycling to 50% depth of discharge, a flooded bank typically lasts 800 to 1,500 cycles, roughly three to five years, and AGM or gel often less. Cool temperatures and good charge control extend that; heat, deep discharge and undercharging shorten it sharply.

### Can I replace lead-acid with lithium on the same inverter?

Sometimes, if the inverter has a lithium charge profile or can be configured for the battery's voltage limits. Lead-acid charge controllers often lack the communication and voltage settings a lithium BMS needs, so check compatibility before buying.

### Do lithium solar batteries need maintenance?

Routine maintenance is minimal: keep terminals clean and torqued, ensure ventilation and check the monitoring app for alarms. The BMS handles cell balancing and protection, but it is not a substitute for correct fusing, cable sizing and a suitable location.

## Bottom line

Compare batteries on usable energy, cycle life and efficiency, then spread the cost over the kWh they actually deliver. For daily-cycled solar storage, LFP typically comes out at around half the lifecycle cost of lead-acid; for occasional backup or seasonal use, lead-acid can still be the cheaper buy. Size the bank with the [battery bank sizing guide](battery-bank-sizing-guide.html), then compare options in the [battery calculator](battery-calculator.html).
