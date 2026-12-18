---
order: 27
title: "Backup Battery Sizing for Outages: Critical Loads and Days"
description: "Size a backup battery for grid outages: build a critical load list, add standby draw, apply days of autonomy and efficiency, with a worked example."
keywords: "backup battery sizing, solar backup battery, critical load list, days of autonomy, power outage battery, hybrid backup battery"
category: Batteries & Storage
image: assets/img/img-600x400-3.jpg
image_alt: "Home backup battery powering essential loads during a grid outage"
image_caption: "Backup sizing starts with a short list of loads you refuse to lose, not with the whole house."
read_time: 7
quick_answer: "For backup, size the battery from the **critical loads only**: add their daily kWh, include inverter standby draw, multiply by the days of outage you want to cover, then divide by depth of discharge and system efficiency. A typical home critical load of **2 to 3 kWh per day** needs about **4 to 5 kWh** of LFP storage per day of autonomy."
---

## Backup is not the same as off-grid

An off-grid battery must carry the whole house through cloudy seasons, so it needs days of autonomy and a large array to recharge it. A backup battery in a grid-connected home works differently. The grid supplies most energy, and the battery only runs the essential loads while the grid is down. A typical outage lasts a few hours, so most backup systems are sized for half a day to two days rather than the three to five days common off-grid.

That changes the design priorities. Oversizing a backup battery wastes money and sits idle most of the year. The harder questions are which loads stay on, how the inverter behaves when the grid fails, and whether the battery can deliver the starting current of a pump or compressor. The [grid-tied vs hybrid vs off-grid comparison](grid-tied-vs-hybrid-vs-off-grid.html) explains where backup fits among system types.

## Build the critical load list

Walk through the house and list only the loads you want during an outage. For each one, record its running power, how long it runs in a day, and whether it cycles on and off. A refrigerator's nameplate might say 150 W, but the compressor runs only about 35% of the time, so its daily energy is 150 × 24 × 0.35 ≈ 1.26 kWh, not 3.6 kWh.

| Load | Running power | Hours per day | Duty note | Daily energy |
| --- | --- | --- | --- | --- |
| Refrigerator-freezer | 150 W | 24 h | Compressor about 35% duty | 1.26 kWh |
| LED lighting (five rooms) | 50 W | 4 h | Evening use | 0.20 kWh |
| Router and modem | 15 W | 24 h | Continuous | 0.36 kWh |
| Phones and laptops | 65 W | 3 h | Charging | 0.20 kWh |
| Sump pump | 400 W | 0.5 h | Seasonal, intermittent | 0.20 kWh |
| Well pump or booster pump | 750 W | 0.5 h | Short runs | 0.38 kWh |
| **Total critical load** | | | | **2.60 kWh/day** |

Leave out heating, air conditioning, electric cooking, laundry and EV charging unless you have a specific reason and the budget to match. Medical equipment, a home office and security systems are often added. The [load calculator](load-calculator.html) can total these loads and estimate surge if you are unsure of individual figures.

## Days of autonomy, depth of discharge and losses

Days of autonomy is the number of sunless or grid-free days the battery must cover. For a suburban backup that mostly faces short outages, 0.5 to 1 day is common. For rural areas with storm damage or weak grids, 1 to 2 days is more realistic. Extended outages of several days are better handled by reducing the load further or by a generator.

The battery's nameplate capacity is larger than the energy it delivers because of three losses:

:::formula
C_nominal (kWh) = (E_critical + E_standby) × Days ÷ (DoD × η_system)
η_system = battery round-trip × inverter efficiency (about 0.85 for LFP, 0.75 for lead-acid)
:::

**Inverter standby draw** deserves attention in backup systems. A 25 W idle consumption over 24 hours is 0.6 kWh, which is almost a quarter of the critical load in the table. Some hybrid inverters draw 40 to 60 W in backup mode. Check the datasheet and add the figure. **Depth of discharge** is typically 80 to 90% for LFP and 50% for lead-acid. **System efficiency** covers battery discharge losses and inverter conversion, about 0.85 for a modern LFP hybrid system.

## Worked example: a 2.6 kWh critical load

Using the load list above, an inverter standby draw of 25 W (0.60 kWh/day), one day of autonomy, 90% depth of discharge and 85% system efficiency:

1. Daily energy to replace: 2.60 + 0.60 = **3.20 kWh**.
2. Nominal capacity needed: 3.20 × 1 ÷ (0.90 × 0.85) = **4.18 kWh**.
3. Round up to a standard product: one 48 V 100 Ah LFP battery, **5.12 kWh**.
4. Delivered energy at full discharge: 5.12 × 0.90 × 0.85 = **3.92 kWh**, or about **29 hours** at 3.20 kWh per day.

| Autonomy target | Nominal LFP capacity needed | Practical battery choice |
| --- | --- | --- |
| 0.5 day (12 hours) | 2.1 kWh | 2.56 kWh (48 V 50 Ah) |
| 1 day | 4.2 kWh | 5.12 kWh (48 V 100 Ah) |
| 2 days | 8.4 kWh | 10.24 kWh (48 V 200 Ah or 2 × 100 Ah) |
| 3 days | 12.5 kWh | 15.36 kWh (48 V 300 Ah) |

For lead-acid, divide by a lower efficiency and 50% depth of discharge, and the same one-day backup needs about 7.3 kWh of nominal capacity, more than twice the LFP figure. Also check power: the well pump's start-up surge, not the 2.6 kWh total, may decide which inverter and battery current rating you need.

## Solar recharge and generator interaction

A hybrid inverter can recharge the battery from PV during a daytime outage, provided the battery has headroom and the inverter supports PV operation without the grid. That is useful in a long outage but unreliable as a design assumption: storm days produce little, and many outages happen at night. Treat daytime solar as a bonus rather than counting on it for autonomy.

When a generator is part of the plan, size it for the charger plus the house load during charging, not for the whole battery at once. A 48 V 100 Ah LFP battery charged at 0.3C accepts 30 A, roughly 1.6 kW at 54 V. With 0.8 kW of house load during charge, a 3 kW generator runs near 80% load, which is efficient. Charging from 20% to 95% replaces about 3.8 kWh and takes roughly 2.5 hours. Remember that LFP can accept close to full current until about 95% state of charge, while lead-acid current tapers through a long absorption stage, keeping the generator running longer.

## Frequently asked questions

### How many hours will a 5 kWh battery power my house?

If your essential loads average 3.2 kWh per day, including inverter standby, a 5.12 kWh LFP battery delivers about 3.9 kWh and lasts around 29 hours. If you try to back up the whole house at 15 kWh per day, the same battery lasts under seven hours.

### Should I size backup for 1 or 3 days?

Match it to the outages you actually experience and the load you are willing to shed. One day covers most short grid faults; two to three days suits storm-prone or weak-grid areas. Beyond two days, a generator or a plan to switch off freezers is often cheaper than more battery.

### Does the inverter's own consumption matter?

Yes, especially for small loads and long outages. A 25 W standby draw adds 0.6 kWh per day, and larger units can draw twice that. Include it in the energy total and check whether the inverter has a low-power mode for backup operation.

### Can I back up a well pump on battery?

Often yes, if the inverter's surge rating and the battery's short-duration current cover the motor's starting current. Well pumps commonly need three to five times running power for a second or two. Check the pump's locked-rotor current and the inverter datasheet before committing.

## Bottom line

Backup battery sizing is a short, specific list of loads multiplied by the outage length you care about, with standby draw and losses included. Keep the critical load small, verify surge current separately, and treat solar recharge during an outage as a bonus. Run your load list through the [load calculator](load-calculator.html), then convert the kWh to a bank size with the [battery calculator](battery-calculator.html).
