---
order: 39
title: "Off-Grid Solar System Sizing: Generation, Storage and Backup"
description: "Size an off-grid solar system step by step: daily load, autonomy, LFP battery bank, worst-month array, inverter surge, charge controller limits and generator backup."
keywords: "off grid solar system sizing, off grid battery bank sizing, off grid solar array size, lfp battery 48v, off grid inverter sizing, generator charging solar"
category: System Planning
image: img/img-600x400-3.jpg
image_alt: "Off-grid solar power installation with battery bank, charge controller and inverter"
image_caption: "Off-grid sizing ties four choices together: daily load, days of storage, worst-month array output and a reliable way to recharge in cloudy weather."
read_time: 8
quick_answer: "Start with a measured daily load, then size the battery for the chosen days of autonomy, the array for the **worst month's peak sun hours**, and the inverter for the largest motor surge. For **8 kWh per day, two days of autonomy and a 48 V LFP bank**, expect roughly **19 kWh of battery and a 3.3 kWp array**, plus an 80 A MPPT controller and a small backup generator."
---

## Fix the design load and autonomy first

Everything in an off-grid design hangs off two decisions: how much energy the house uses per day and how many sunless days the battery must cover. Neither should be guessed.

Start with the [load calculator](load-calculator.html) and an appliance-level audit. Use the average daily consumption across the year for the battery, but note the worst month's consumption as well, because winter lighting and pumps can coincide with the least sunshine. Separate essential loads from optional ones so that a cloudy week can be managed by turning something off.

Then choose autonomy. Two days is a reasonable minimum for a full-time home in a climate with regular sunny spells; three to five days is more comfortable in cloudy winter regions, and many owners add a generator rather than doubling the battery. For a weekend cabin, autonomy of one to two days plus a generator is normal.

The example in this article uses **8 kWh per day** of AC load, **two days of autonomy**, a **48 V lithium iron phosphate (LFP)** battery, and an inverter with **92% efficiency**.

## Size the battery bank

The nominal battery capacity must cover the daily load times the autonomy days, allowing for the depth of discharge you want to use and the inverter's conversion loss. Wiring losses between battery and inverter are separate; add a few percent if the run is long.

:::formula
E_batt = daily kWh × autonomy days / (DoD × η_inverter)
8 × 2 / (0.90 × 0.92) = 19.3 kWh
:::

At 48 V nominal, 19.3 kWh corresponds to 19,300 / 48 ≈ 402 Ah. The nearest standard bank is **400 Ah at 48 V, or 19.2 kWh**. With LFP's 90% usable depth, the bank delivers about 17.3 kWh from its terminals and about 15.9 kWh at the inverter output, just under two full days of the 8 kWh load.

Why LFP is the usual choice for a new off-grid build: 80% to 90% depth of discharge, high round-trip efficiency, long cycle life and no regular watering. Compare that with lead-acid, which is cheaper per kWh upfront but should only be cycled to 50% and loses capacity at low temperatures.

Check the peak charge and discharge current against the bank's rating. A 400 Ah LFP bank rated at 0.5C can accept 200 A and deliver 200 A continuously, far more than this design needs, but the inverter's surge current and the charge controller's maximum output must still be checked against it.

## Size the array for the worst month

The array must do two jobs: replace daily consumption and recharge the battery after cloudy days. Design on the worst month's peak sun hours, not the annual average.

For the example, assume the worst month offers **4.0 peak sun hours** per day on the array plane, and the array-to-AC efficiency is **0.75**. That figure bundles soiling, temperature, mismatch, MPPT conversion, battery round-trip loss and inverter efficiency.

:::formula
kWp = daily kWh / (PSH_worst × PR_system)
8 / (4.0 × 0.75) = 2.67 kWp
:::

Add a margin for ageing, unusually cloudy weeks and loads that exceed the audit, say 15% to 20%, and the target becomes about 3.1 kWp to 3.2 kWp. Six 550 W modules give **3.3 kWp**. In the worst month they produce 3.3 × 4.0 × 0.75 ≈ 9.9 kWh per day, a 24% surplus over the 8 kWh load, which recovers some of what the battery lost during cloudy spells.

| Month (illustrative) | PSH | AC energy from 3.3 kWp at PR 0.75 |
| --- | --- | --- |
| December | 2.5 | 6.2 kWh per day |
| January (worst month) | 4.0 | 9.9 kWh per day |
| April | 5.2 | 12.9 kWh per day |
| July | 5.5 | 13.6 kWh per day |

In December the array produces less than the load, so the battery or generator must carry the difference, which is why autonomy and a backup charge source are part of the design rather than an optional extra.

## Inverter, charge controller and backup generator

**Inverter.** Size for the highest simultaneous load, not the daily energy. From the load audit, assume the base load is 2.5 kW and the well pump adds a 2.2 kW surge for a second. A **5 kW continuous inverter with 10 kW surge for 5 seconds** covers that with margin. Check the surge rating is specified for the load type you have: motors and compressors are harder to start than resistive heaters.

**Charge controller.** The MPPT controller must accept the array's cold-weather open-circuit voltage and its full short-circuit current. The example array has six 550 W modules, each with Voc around 49.5 V at 25 °C. At −10 °C, string voltage rises roughly 9%, so three modules in series reach 3 × 49.5 × 1.09 ≈ 162 V. Choose a controller rated at 250 V input, or arrange the array as two in series per string. The output current at 48 V nominal charging is roughly 3,250 W / 54 V ≈ 60 A; an **80 A, 250 V MPPT controller** leaves headroom. The array can be wired as three parallel strings of two modules, giving about 108 V at the coldest expected temperature and around 40 A of array current.

**Generator and charger.** A generator is chosen for the power the charger can put into the battery, plus the house load running at the same time. Charging at 0.15C for the 400 Ah bank is 60 A, which at 54 V is about 3.2 kW into the battery. With charger efficiency around 0.85, the generator needs about 3.8 kW for charging, plus roughly 1 kW of simultaneous house load, so a **5 kW to 6 kW generator** is sensible. Bigger is not better: a generator run at less than half load for hours is inefficient and can wet-stack a diesel engine. Make sure the charger and generator are compatible, and set the charger's absorption voltage to the battery manufacturer's specification.

## Derates, margins and seasonal reality

A resilient off-grid design carries explicit margins rather than hoping the weather cooperates:

- **Battery usable energy** is below nominal because of depth of discharge, inverter efficiency and cold-cell capacity reduction. LFP loses usable capacity at low temperatures, and many systems heat the battery or derate charging below freezing.
- **Array yield** falls with heat, dust, snow cover and partial shading. Allow 15% to 25% extra array capacity if the site is dusty, shaded part of the day or snow-prone.
- **Ageing** reduces both battery capacity and module output. A 10% capacity fade over the first decade is a reasonable planning allowance.
- **Load creep** is common once people live off-grid; add 10% to 20% to the audited load.
- **Maintenance and monitoring** matter more than for a grid-tied system. Remote monitoring, a battery state-of-charge display and a low-voltage alarm are basic equipment, not luxuries.

:::warning Do not double count battery losses
Use one efficiency chain and stick to it. If your PR for the array already includes battery round-trip and inverter losses, do not apply them again when checking daily output. In this example, PR 0.75 covers array-to-AC including the battery round trip.
:::

## Frequently asked questions

### How many days of autonomy do I need off-grid?

Two to three days for a full-time home with a generator or regular sunny spells, and three to five days where winter cloud is persistent and no generator is wanted. Each extra day adds roughly 25% to 30% to the battery cost.

### Can I start with a smaller battery and add more later?

Yes, if the battery is in a separate cabinet, the busbars and cabling are sized for the final bank, and the added modules are the same voltage, chemistry and, ideally, age. Mixing a new battery with an old one in parallel can cause uneven current sharing.

### What size generator do I need to charge the battery?

Match it to the charger's output plus the simultaneous house load, and then make sure the generator will run loaded at 50% to 80% of its rating. For the 400 Ah, 48 V bank here, a 5 kW to 6 kW generator with a 60 A charger is a reasonable match.

### Why is the array larger than a grid-tied system for the same load?

Because it must cover the worst month, recharge the battery after cloudy spells and make up for battery round-trip losses. A grid-tied array can use the annual average and export or import the difference.

## Bottom line

Off-grid sizing is a chain: load audit, autonomy, battery capacity, worst-month array, inverter surge and charge source. For 8 kWh per day with two days of autonomy, a 48 V, 400 Ah LFP bank (19.2 kWh), a 3.3 kWp array, an 80 A MPPT controller and a 5 kW to 6 kW generator form a coherent design. Measure the real load before buying, keep the efficiency assumptions in one place, and size the cables and fuses for the final currents. Use the [battery calculator](battery-calculator.html), the [PV sizing calculator](pv-sizing-calculator.html) and the [load calculator](load-calculator.html) to test your own numbers.
