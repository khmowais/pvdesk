---
order: 21
title: "Battery Depth of Discharge: Cycle Life and Usable Capacity"
description: "Depth of discharge explained: usable capacity, cycle life for LFP, NMC and lead-acid, worked 10 kWh sizing example and the economics of cycling depth."
keywords: "battery depth of discharge, dod solar battery, usable battery capacity, lfp cycle life dod, lead acid depth of discharge, solar battery sizing dod"
category: Batteries & Storage
image: assets/img/img-600x400-3.jpg
image_alt: "Lithium battery bank and monitoring display showing state of charge for a solar storage system"
image_caption: "Depth of discharge sets how much of a battery's rated capacity you can use and how many cycles it will last."
read_time: 8
quick_answer: "Depth of discharge (DoD) is the share of a battery's rated capacity that has been used, so **usable capacity = rated capacity × DoD**. A 10 kWh battery at 80% DoD delivers 8 kWh. Deeper cycling gives more usable energy from a smaller battery but usually shortens cycle life, so size the bank with a reserve margin and check the manufacturer's cycle-life curve for the chemistry."
---

## What depth of discharge means

Depth of discharge is the percentage of a battery's rated capacity that has been taken out since it was last full. If a 100 Ah battery supplies 80 Ah before recharging, it has cycled to 80% DoD. Its state of charge (SoC) at that point is 20%. The two numbers add to 100%.

DoD is usually quoted as a maximum for daily operation: "cycle to 80% DoD" means leave 20% in reserve. That reserve keeps the battery away from its low-voltage cutoff, covers cell imbalance and gives some capacity for an unexpected outage. For lead-acid batteries the reserve is also a life-saving margin, because deep discharge damages the plates.

A "cycle" is one charge and discharge. Manufacturers count equivalent full cycles, so two discharges of 50% count as one full cycle. That matters when comparing a system that cycles shallowly every day with one that cycles deeply every second day.

## Usable capacity, reserve margin and the sizing formula

Nameplate capacity is measured at a nominal voltage and a slow discharge rate. It is not the same as usable energy. The relationship is:

:::formula
E_usable = E_rated × DoD
E_rated = E_daily / (η_inv × DoD)
Example: 48 V × 100 Ah = 4.8 kWh; at 80% DoD, 3.84 kWh usable
:::

| Battery example | Rated energy | DoD | Usable energy |
| --- | --- | --- | --- |
| Lead-acid 12 V, 100 Ah | 1.2 kWh | 50% | 0.6 kWh |
| LFP 48 V, 100 Ah | 4.8 kWh | 80% | 3.84 kWh |
| LFP 48 V, 100 Ah | 4.8 kWh | 90% | 4.32 kWh |

The reserve margin is 1 − DoD, so 80% DoD leaves a 20% margin. In practice, add a further allowance for ageing, cold weather and cell imbalance. A new battery that just meets the daily load at its stated DoD will be short of capacity in a few years.

## Cycle life: LFP, NMC and lead-acid

Cycle life is how many charge-discharge cycles a battery delivers before its capacity falls to a stated end-of-life level, often 70% or 80% of rated. It depends strongly on DoD, temperature, charge and discharge rate, and time spent at high SoC.

| Chemistry | Typical cycle life at 80% DoD | Typical at 50% DoD | Notes |
| --- | --- | --- | --- |
| LFP (LiFePO₄) | 3,000–6,000 | 5,000–8,000+ | Flat voltage; good for daily cycling |
| NMC / NCA | 1,500–3,000 | 2,500–4,000 | Higher energy density; watch heat |
| AGM / gel lead-acid | 300–600 | 500–1,000 | Shallow cycling greatly extends life |
| Flooded lead-acid | 300–500 | 600–1,200 | Needs maintenance and ventilation |

These are indicative ranges at moderate temperature and C-rate; always use the manufacturer's curve for the exact model. The curve is not linear. Going from 90% to 80% DoD may add 25–40% more cycles, while going from 80% to 50% can double cycle life. You cannot extrapolate a single datasheet point to a different DoD and expect an accurate answer.

## Worked example: a 10 kWh daily load at 80% and 90% DoD

Take a house that uses 10 kWh of AC energy per day, supplied from the battery through an inverter with 92% efficiency. The DC energy the battery must deliver is:

- 10 kWh / 0.92 = 10.87 kWh per day.
- At 80% DoD: rated capacity = 10.87 / 0.80 = 13.6 kWh.
- At 90% DoD: rated capacity = 10.87 / 0.90 = 12.1 kWh.
- Difference: 1.5 kWh, or about 11% less nameplate capacity for the 90% case.

Add a 10% allowance for ageing and temperature and the numbers become about 15.0 kWh at 80% DoD versus 13.3 kWh at 90% DoD. The deeper-cycling battery is smaller and cheaper, but it works its cells harder every day. Whether that trade is worthwhile depends on the cycle-life curve and the warranty.

This calculation sizes the battery for the daily load, not for days of autonomy. For backup, repeat it with the outage energy you want to cover and the maximum DoD you are prepared to use during an outage. Many systems allow a deeper emergency discharge than their daily limit, because outages are infrequent.

## BMS limits, voltage and temperature

The battery management system (BMS) enforces the real limits. It disconnects the pack at low cell voltage, stops charge at high voltage, balances cells and blocks charging outside the temperature window. Those limits can reduce the usable energy below the nominal DoD figure.

LFP cells have a nominal voltage of about 3.2 V, with full charge around 3.45–3.65 V and low cutoff around 2.5–3.0 V depending on the BMS. A 48 V LFP pack commonly uses 16 cells in series, giving 51.2 V nominal. The voltage stays flat through most of the discharge, so the BMS estimates SoC by counting charge rather than reading voltage. It may reserve a few percent at the bottom to avoid a sudden shutdown.

Lead-acid batteries show a clearer voltage slope: a 12 V battery is near 12.7 V at rest when full, around 12.0 V at half charge and about 10.5 V at the usual low cutoff. Charging needs an absorption stage around 14.4–14.8 V and a float around 13.5–13.8 V, set to the manufacturer's values and temperature-compensated.

Temperature changes the picture. LFP capacity falls noticeably below about 10 °C, and many BMS units block charging near 0 °C to avoid lithium plating. Heat above 35–40 °C speeds ageing. Keep the bank ventilated and, in cold climates, place it in a frost-free space or use heating. High discharge rates also reduce delivered capacity and cycle life; check the sustained C-rate your inverter or load will draw.

## The economics of cycling depth

A smaller battery costs less up front, but you buy energy over its life, not just capacity on day one. The useful comparison is cost per delivered kilowatt-hour:

:::formula
Cost per delivered kWh = P / (N × E_rated × DoD)
Example: US$4,080 / (6,000 × 13.6 × 0.8) = US$0.0625/kWh
:::

Using an illustrative US$300 per kWh of rated capacity (installed prices vary widely by region and product), the 80% case is 13.6 × 300 = US$4,080. At 6,000 cycles and 10.88 kWh usable per cycle, it delivers about 65,280 kWh, or US$0.0625/kWh.

The 90% case is 12.1 × 300 = US$3,630. If the deeper cycling cuts life to 4,500 cycles, delivered energy is 4,500 × 12.1 × 0.9 = 49,005 kWh, or US$0.0741/kWh. That is about 19% more per kilowatt-hour despite the lower purchase price. If cycle life at 90% were 5,000 cycles, the cost would be US$0.0667/kWh, still higher. Use the manufacturer's own cycle-life data and your installed quote, and check whether the warranty is limited by throughput (MWh) as well as years.

## Frequently asked questions

### What depth of discharge should a solar battery use?

For daily cycling, LFP systems commonly use 80–90% DoD and lead-acid systems about 50%. Those are starting points; the battery's datasheet and warranty set the actual limits, and the reserve must cover ageing, cold weather and outages.

### Does 100% DoD damage a lithium battery?

Occasional deep discharge is usually acceptable, but cycling to 100% every day uses up cycle life faster. Most systems keep a small reserve at the bottom to protect the cells and avoid BMS shutdown. Emergency use is different from the daily limit.

### How do I convert battery amp-hours to usable kWh?

Multiply nominal voltage by amp-hours and divide by 1,000 to get rated kWh, then multiply by DoD. A 48 V, 100 Ah battery is 4.8 kWh rated, or 3.84 kWh usable at 80% DoD. The result depends on the actual discharge rate and temperature.

### Is a smaller battery with deeper cycling always cheaper?

Not necessarily. A smaller battery costs less to buy, but cost per delivered kWh can rise if cycle life falls faster than capacity. Compare total delivered energy, warranty throughput and backup needs rather than nameplate price alone.

**Bottom line:** choose DoD and capacity together. Start from the daily load and inverter efficiency, divide by DoD, then add a reserve for ageing and temperature. Check the cycle-life curve at that DoD and compare cost per delivered kWh. Use the [battery bank sizing guide](battery-bank-sizing-guide.html) to build the full daily energy balance and the [battery calculator](battery-calculator.html) to test capacity options.
