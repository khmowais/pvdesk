---
order: 0
title: "What Does a Solar Inverter Do? Functions, Types and Backup"
description: "Learn what a solar inverter does: DC to AC conversion, MPPT, grid protection and monitoring, plus string, hybrid and micro types and blackout behaviour."
keywords: "what does a solar inverter do, solar inverter functions, mppt explained, string inverter vs hybrid inverter, microinverter, solar inverter types, why solar stops in blackout"
category: Solar Basics
image: assets/img/blog/what-does-a-solar-inverter-do-cover.png
image_alt: "Diagram of a solar inverter receiving DC from solar panels and supplying AC to a main board, home loads, battery and grid"
image_caption: "The inverter turns DC from the panels into AC for the home and grid, tracks the maximum power point and protects the system."
read_time: 9
quick_answer: "A solar inverter converts the **DC electricity** from solar panels into **AC electricity** for home loads and grid export. It also tracks the array's maximum power point (MPPT), synchronises with the grid, protects the system and reports performance. Common types are string, central, micro, hybrid and off-grid inverters. A grid-tied inverter shuts down during a blackout by safety design; only a hybrid inverter with a battery and backup output can supply selected loads during an outage."
published: 2026-12-18
legacy: false
---

## What is a solar inverter?

Solar panels make **DC power**, but homes and businesses use **AC**. The inverter is the device that makes the change. It is also the system's smart controller: it tracks operating conditions, checks the grid, protects the equipment and reports how much energy is being produced.

Think of it as a translator and a site manager combined. The panels speak DC; your fan, fridge and TV understand AC. The inverter translates between them while watching the grid, the array and the battery.

## The six main jobs of a solar inverter

1. **Convert DC to AC.** It switches and shapes DC from the array into AC at the correct voltage and frequency for the supply.
2. **Track the maximum power point (MPPT).** The sun's intensity and temperature change all day, shifting the array's best operating voltage. The inverter continuously adjusts the electrical load to stay at the maximum power point.
3. **Synchronise with the grid.** A grid-tied inverter matches the grid's voltage and frequency before it sends power out.
4. **Protect the system.** It stops or limits output when voltage or frequency goes outside limits, when insulation resistance is low or when another fault is detected.
5. **Anti-islanding.** When the grid fails, a grid-tied inverter switches off within a short time. That stops it from energising a line that utility workers may be repairing.
6. **Monitor and report.** Most inverters show current power, daily energy and fault codes on a screen or phone app.

### MPPT in plain words

Imagine driving a car up a hill with changing slopes. To get the best speed for the least fuel, you keep changing gear. MPPT does something similar: it continuously tests the array's current–voltage curve and settles on the point where voltage × current is highest. As clouds pass, heat rises or the sun moves, that point shifts, and the inverter follows it.

## Main inverter types

| Type | Where it is used | Notes |
| --- | --- | --- |
| **String inverter** | Most homes and commercial rooftops | One unit connects several strings; simple, cost-effective and easy to maintain |
| **Central inverter** | Large power plants | Very high power in one unit; requires careful plant design and protection |
| **Microinverter** | Shaded or complex rooftops | One small inverter per panel or pair; per-panel MPPT, but more electronics on the roof |
| **Hybrid inverter** | Homes with batteries and frequent outages | Connects panels, battery and grid; can supply backup loads during a cut |
| **Off-grid inverter** | Remote homes and cabins | Operates with batteries only; sized for loads and starting surges |

## Why does my grid-tied solar system stop in a blackout?

If the grid goes off, a normal on-grid inverter must stop. This is a safety feature, not a fault. During a repair, a line that should be dead could otherwise be fed by rooftop solar panels, putting utility workers at risk.

If you want power during a blackout, the system needs a **hybrid inverter with a battery** and a backup output. The inverter then disconnects from the grid and forms its own local supply for selected circuits. An off-grid inverter does this all the time because it has no grid connection.

:::warning A grid-tied inverter is not a backup generator
Plugging a standard grid-tied inverter into a household socket during an outage is dangerous and will not work. Backup requires a compatible inverter, a battery and a properly wired changeover or backup circuit.
:::

## A day in the life of a 5 kW home system

- **Morning:** Sun rises and irradiance increases. Once the string voltage is high enough and checks pass, the inverter starts exporting after its wake-up delay.
- **Midday:** Panels reach their highest output. Fans, fridge and AC run on solar; surplus charges the battery or goes to the grid.
- **Evening:** Output falls as the sun drops. The home draws from the grid or the battery.
- **Night:** The inverter sleeps, or runs from the battery if it is a hybrid or off-grid model.

## DC/AC ratio and clipping

Designers often connect a little more panel power than the inverter's AC power rating. For example, 6.5 kW of panels with a 5 kW inverter gives a **DC/AC ratio** of 1.3:

:::formula
DC/AC ratio = Array DC power (kWp) ÷ Inverter rated AC power (kW)
Example: 6.5 kWp ÷ 5 kW = 1.30
:::

Why do that? Extra panels produce more power in the morning, evening and low-light conditions, improving total energy yield for the cost of a slightly smaller inverter. At clear midday, when the array makes more than 5 kW, the inverter limits its output to 5 kW. That capping is called **clipping**. Over a year, a ratio around 1.1–1.3 is often a sensible trade-off, depending on location, orientation and why the system is being installed.

The [solar inverter sizing guide](solar-inverter-sizing-guide.html) covers voltage windows, current limits and worked examples.

## Efficiency, heat and service life

Modern grid-tied inverters are typically about **97–99% efficient**, with the best figures near the middle of their load range. That means a small amount of energy is lost as heat, so installation matters:

- Mount the inverter in a **cool, shaded, ventilated** location.
- Keep the manufacturer's clearances around the unit.
- Avoid dusty or corrosive rooms and direct afternoon sun on the enclosure.
- Record alarm codes and clean the airflow paths during service.

A typical inverter life is around **10 to 15 years**, so a system with a 25-year panel life may need at least one inverter replacement. That cost belongs in a lifecycle budget, alongside any battery replacements.

## Tips for choosing an inverter

1. **Match the inverter to the array and the loads.** Confirm AC output size and the array's DC/AC ratio.
2. **Check the MPPT voltage window** against your string voltage at cold and hot cell temperatures.
3. **Confirm maximum DC input voltage** remains safe on a cold morning.
4. **Choose hybrid** if backup during outages matters; otherwise a string inverter is often simpler.
5. **Compare warranty, local service support, monitoring app and protection features.**

## Frequently asked questions

### What is the difference between a solar inverter and a solar charge controller?

A grid-tied inverter converts DC to AC and synchronises with the utility. A charge controller regulates DC charging from panels to a battery; many hybrid inverters include a charge controller function inside, while some off-grid systems use a separate controller.

### Can my solar system run during a power cut?

Only if it is designed for backup: a hybrid inverter with a battery and backup output, or an off-grid system. Standard grid-tied inverters stop during a grid outage for safety.

### Why does my inverter show lower power at noon?

It could be clipping because the array is larger than the inverter's AC rating, or derating due to heat or grid voltage limits. Check the monitoring data and event log before assuming a fault.

### How long does a solar inverter last?

Often around 10–15 years, depending on model, heat management, installation environment and service. Extended warranties are available, but replacement cost should still be planned for.

## Bottom line

The inverter does far more than convert DC to AC. It tracks the array's best operating point, locks onto the grid, protects people and equipment, and gives you the data to understand output. Get the inverter type, voltage window and site location right, keep it cool and shaded, and it will serve the array well.

Read next: [Solar Panel Ratings Explained](solar-panel-ratings-explained.html), [How a Solar System Works](how-a-solar-system-works.html), or use the [PV Array Sizing Calculator](pv-sizing-calculator.html) to estimate a buildable design.
