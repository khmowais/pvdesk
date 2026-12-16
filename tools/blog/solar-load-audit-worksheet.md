---
order: 37
title: "Solar Load Audit: Building a Daily kWh Worksheet"
description: "Build an appliance-level solar load audit: watts, hours, duty cycles, standby loads, seasonal variation and diversity, with a worked daily kWh table for a small home."
keywords: "solar load audit, daily kwh calculation, solar load worksheet, appliance energy audit, off-grid load calculation, solar load calculator"
category: System Planning
image: img/img-600x400-1.jpg
image_alt: "Notebook and calculator on a table beside a home appliance energy worksheet"
image_caption: "An appliance table turns a vague electricity bill into numbers you can size an array, battery and inverter from."
read_time: 7
quick_answer: "List every appliance with its **power in watts**, the **hours per day** it runs and its **duty cycle**, then sum watts × hours × duty ÷ 1000 to get daily kWh. Add standby loads and a **10% to 20% margin**, and check the result against your bills. The same table drives array sizing, battery sizing and backup planning."
---

## Start with an appliance inventory, not the bill

A recent electricity bill is the best sanity check you have, but it is a poor design tool on its own. A monthly total hides what matters: which loads run at night, which have motors that surge on start, which are essential during an outage, and how the total changes in summer or winter.

A load audit answers those questions. Sit down with the last 12 months of bills, walk through the house room by room and record every significant load. The Solar Load Calculator does the arithmetic for you, but the quality of its output depends on the inputs you collect.

For each appliance or group, record:

- **Quantity.** Eight 8 W LED lamps is 64 W, not 8 W.
- **Power while running.** Use the nameplate for simple resistive loads and a plug-in power meter for electronics, fridges and anything with a display.
- **Hours per day.** Estimate honestly. A television on for four hours is a real number; "sometimes" is not.
- **Duty cycle.** The fraction of those hours the appliance actually draws full power. A fridge compressor cycles, and a laptop on mains may draw its charger rating only while charging.
- **Season.** Note loads that only run for part of the year, such as a fan, heater, dehumidifier or pool pump.

Nameplate ratings overstate real draw for many devices. A 500 W television may average 90 W, and a laptop charger rated at 65 W may draw 40 W in normal use. For any load that matters to a battery-based design, measure it for a week with a plug-in energy monitor and use that number.

## The formula and a worked table for a small home

The daily energy for each load is straightforward:

:::formula
E_day = Σ (P × n × h × DF) / 1000
P = rated watts, n = quantity, h = hours per day, DF = duty factor (1 for continuous full-load operation)
:::

Here is a complete audit for a two-person home with a fridge, a freezer, a water pump and ordinary electronics. The figures are illustrative, not a benchmark for every home.

| Load | Qty | Rated W | Hours per day | Duty factor | kWh per day |
| --- | --- | --- | --- | --- | --- |
| Fridge-freezer | 1 | 150 | 24 | 0.35 | 1.26 |
| Chest freezer | 1 | 120 | 24 | 0.35 | 1.01 |
| LED lighting | 8 | 8 | 5 | 1.0 | 0.32 |
| Television and media | 1 | 120 | 4 | 1.0 | 0.48 |
| Laptop | 1 | 65 | 6 | 1.0 | 0.39 |
| Router and modem | 1 | 10 | 24 | 1.0 | 0.24 |
| Washing machine | 1 | 500 | 1 | 1.0 | 0.50 |
| Water pump | 1 | 750 | 0.5 | 1.0 | 0.38 |
| Microwave | 1 | 1500 | 0.25 | 1.0 | 0.38 |
| Standby loads | 1 | 25 | 24 | 1.0 | 0.60 |
| Phone chargers | 3 | 10 | 3 | 1.0 | 0.09 |
| **Total** | | **3,334 W connected** | | | **5.64** |
| Total with 12% margin | | | | | **6.32** |

A few things stand out. The connected load is 3.3 kW, but the daily energy is 5.6 kWh, because the big loads run briefly. The fridge and freezer together use 2.27 kWh, about 40% of the total, and they run around the clock. Standby loads add 0.6 kWh, more than the lights. A design that ignores standby or treats the microwave as a continuous load would be badly wrong in opposite directions.

Divide the daily figure by 24 to get the average load in kW: 5.64 / 24 ≈ 0.24 kW. That average is useful for thinking about how long a battery lasts, not for sizing an inverter.

## Standby loads, duty cycles and motor surges

Two mistakes repeat in almost every amateur load audit: forgetting the quiet loads and misreading the cycling ones.

**Standby and continuous loads** run 24 hours a day and dominate off-grid energy use. Add up the router, alarm panel, smart speakers, garage door controller, microwave clock, TV standby, CCTV recorder, inverter self-consumption and any battery system's own idle draw. A hundred watts of always-on load is 2.4 kWh per day, which is roughly the output of a 600 Wp array in an average location. Measure this with the plug-in meter or by watching the meter with everything switched off.

**Duty-cycle loads** are best handled with measured daily energy. Fridges and freezers cycle, pumps start and stop, and heat pumps modulate. The labelled annual consumption divided by 365 is more reliable than nameplate watts times guessed hours. Where a compressor label is all you have, a duty factor of 0.3 to 0.45 is a reasonable starting estimate for a fridge in a temperate kitchen, but check it in summer.

**Motor surges** matter for the inverter, not the daily kWh. A well pump rated at 0.75 kW may draw 2 kW or more for a fraction of a second on start, and a compressor does the same. Record the largest motor and its starting current or locked-rotor rating. This is the figure that decides whether an off-grid inverter can start the pump while the fridge is running.

## Seasonal variation, diversity and design load

A single daily kWh figure is an average. Design decisions need the right version of it.

- **Grid-tied annual sizing** uses the annual average, 5.64 kWh per day here, because the grid absorbs the seasonal differences.
- **Battery backup** uses only the essential loads you intend to back up and a chosen outage duration. A backup audit might keep the fridge, lights, router, pump and standby loads and drop the washing machine and microwave, giving roughly 2.8 kWh per day for the backup panel.
- **Off-grid design** uses the worst month. A heating or cooling load can double daily energy in one season, and an off-grid array has to cover the load in the month with the least sun, not the annual average.

Diversity is the gap between connected load and what runs at once. Of the 3.3 kW connected here, a realistic peak is 1.5 kW to 2.5 kW, because the microwave and washing machine rarely run together with the pump. For an inverter, list the loads that can genuinely be on together, including motor start, and apply a diversity factor between 0.5 and 0.8 to the remaining general loads. For a battery, diversity does not help as much: the energy total is what drains the bank, and people tend to use more than they expect when power is available.

## Using the calculator and avoiding common errors

Enter the table into the [load calculator](load-calculator.html) to total the rows, split essential and non-essential circuits and test what-if changes such as replacing the water pump or adding an electric vehicle. Keep the worksheet with the design so you can revisit it when the household changes.

The errors worth checking before you commit to a size:

1. **Sizing backup for the whole house by habit.** Work out what actually needs to run, and label the backup circuits in the consumer unit.
2. **Forgetting 24-hour loads and idle draw.** Routers, fridges, alarms, garage doors and inverter self-consumption are easy to miss and hard to live without.
3. **Using nameplate power for everything.** Especially for fridges, TVs, laptops and pumps.
4. **Mixing Wh and kWh.** Convert once, at the end of each row.
5. **Ignoring motor starting.** A pump that trips the inverter on day one means a larger inverter or a soft starter.
6. **Using an old or atypical month.** Use a full year of bills and pick the highest and lowest months for seasonal design.
7. **No margin.** Cabling losses, ageing appliances and a new freezer all add up; 10% to 20% is sensible, more for off-grid.

For the next step, feed the backup figure into the guide on [sizing a battery backup system](solar-battery-backup-sizing.html), or check storage options with the [battery calculator](battery-calculator.html).

## Frequently asked questions

### Should I use my monthly bill or an appliance table?

Use both. The bill gives the annual and seasonal totals to check against your table. The table explains where the energy goes and lets you separate essential backup loads from the rest.

### How do I estimate hours for appliances I do not monitor?

Start with a typical weekday and a weekend day, write down what runs and for how long, and measure the highest-use devices with a plug-in meter for a week. Refine the table rather than guessing a single annual number.

### What duty factor should I use for a refrigerator?

A duty factor of 0.3 to 0.45 is typical for a modern fridge in a temperate kitchen, higher in a hot room or for an older unit. The annual energy label divided by 365 is more accurate if you have it.

### How much design margin is reasonable?

For a grid-tied estimate, 10% is plenty. For off-grid or backup design, 15% to 20% covers ageing appliances, unusual weather and the loads people add after the system is installed.

## Bottom line

A load audit is a table, not a spreadsheet exercise in precision. List every load with realistic watts, hours and duty, remember the always-on watts, and test the total against your bills. Keep the essential-load version separate for backup and the worst-month version for off-grid. Once the daily kWh number is sound, take it to the [load calculator](load-calculator.html) and use it to size the array, battery and inverter from the same set of assumptions.
