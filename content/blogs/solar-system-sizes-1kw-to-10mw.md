---
order: -3
title: "Solar System Sizes: From 1 kW at Home to 10 MW Power Plants"
description: "Understand kW and kWh and the solar size ladder from a 1 kW rooftop to a 10 MW plant: panel counts, daily units and how to estimate the size you need."
keywords: "solar system size, 1 kw solar system, 10 mw solar plant, solar panel count per kw, kw vs kwh, solar system sizing from bill, solar plant scale"
category: System Planning
image: assets/img/blog/solar-system-sizes-cover.png
image_alt: "Diagram showing how a solar cell becomes a module, string, array, inverter and transformer in a utility-scale power plant"
image_caption: "The same building blocks scale from one cell to a power plant; what changes is voltage, protection, civil works and grid connection."
read_time: 9
quick_answer: "A rough rule for many sunny regions is **4 to 5 units (kWh) per kW of solar per day**. A typical home needs about 5 to 10 kW, a school or small factory around 100 kW, a large factory 1 MW or more, and a power plant 10 MW upwards. Divide your monthly units by 30 and then by about 4.5 to get a starting size in kW, then confirm with a proper design and your local net-metering rules."
published: 2026-12-18
legacy: false
---

## kW and kWh: the simple difference

Two units are easy to mix up:

- **kW (kilowatt)** is power. It describes how fast electricity is produced or used at a moment, like the speed of a car.
- **kWh (kilowatt-hour)** is energy. It describes how much has been produced or used over time, like the distance covered. Your electricity bill counts units, and one unit is one kWh.

Worked example: a 1,000 W heater running for one hour uses **1 kWh (1 unit)**.

So a 580 W panel is a power rating, while “2 units per day” is energy output. Systems are named by their power capacity in kW or MW, and their daily output is measured in kWh or “units”.

## The solar size ladder

As a rough planning guide, 1 kW of solar can generate about **4 to 5 units per day** in many sunny regions. The actual figure depends on location, season, tilt, dust, shade, temperature and system losses.

| System size | Typical user | Approx. panels at 580 W each | Approx. panel area | Rough daily output (units) |
| --- | --- | --- | --- | --- |
| **1 kW** | Small home: a few fans, lights, TV | 2 | 5–6 m² | 4–5 |
| **5 kW** | Average home with fridge and a few ACs | 9 | 25–30 m² | 20–25 |
| **10 kW** | Large home or small shop | 18 | 50–55 m² | 40–50 |
| **100 kW** | School, hospital or small factory | 173 | About 500 m² | 400–500 |
| **1 MW** | Factory, mall or university | About 1,725 | About 4–6 acres on the ground | 4,000–5,000 |
| **10 MW** | Large industry or power plant | About 17,250 | About 40–60 acres | 40,000–50,000 |

Panel counts are rounded up to whole modules and are based on 580 W panels; wattage and layout change the exact numbers. Rooftop arrays are denser than ground-mounted plants, where row spacing, roads, inverters and substations consume land.

![From a single cell to a power plant](assets/img/blog/pdf/cell-to-power-plant.png "Figure 1: Each part builds on the last: cell, module, string, array, inverter and transformer. The DC side runs from the panels to the inverter; the AC side runs from the inverter to the grid.")

## What changes as the system gets bigger

### Small systems: about 1 kW to 10 kW

These are mostly rooftop homes and small shops. Typically one inverter, one connection to the home distribution board, and either single-phase or three-phase supply. Wiring is at 230 V or 400 V depending on the country and design. Installation can often be completed in one to three days. Safety and quality depend on correct string voltage, proper DC and AC protection, a sound mounting structure and a clean earthing arrangement.

### Commercial systems: about 10 kW to 500 kW

Schools, hospitals, warehouses and factories usually need many strings of panels, multiple larger inverters, a three-phase connection, and more careful protection: breakers, surge protection and isolators. An electrical drawing set — including a single-line diagram (SLD) — becomes important for construction and approval.

### Industrial systems: about 500 kW to 5 MW

Many inverters, combiner boxes and a transformer step the voltage up, often to 11 kV or another medium-voltage level required by the utility. Medium-voltage switchgear, monitoring (SCADA) and utility approvals become essential. Civil work also grows in importance: foundations, cable trenches, access roads and drainage can be a large part of the project cost.

### Utility-scale: 5 MW to 10 MW and above

These plants cover large land areas with thousands of panels. They use central inverters or many string inverters, transformers, a substation, protection and control systems, fencing and roads. Detailed studies of shading, energy yield and grid impact are routine. The plant delivers power at medium or high voltage according to the utility's rules.

## How to estimate the right size for a home or shop

A bill-based estimate is a good starting point, not a final design.

1. Collect your electricity bills for the last 12 months and find the average monthly units (kWh).
2. Divide monthly units by about 30 to get daily units.
3. Divide daily units by about 4.5 to get a rough system size in kW.
4. Check available roof or land area, budget and the net-metering or net-billing rules in your country.

**Worked example:** a home using 600 units per month uses about 600 ÷ 30 = 20 units per day. Dividing 20 by 4.5 gives about 4.4 kW, so a **5 kW system** is a sensible starting point.

Why 4.5? It sits in the middle of the 4–5 units/kW/day planning range. A site with poor winter sun, heavy dust or significant shade will produce less and may need a larger array or a different design. A site with excellent sun and low losses may sit higher.

:::tip Treat the estimate as a starting range
The 4–5 units per kW per day figure is a planning shortcut, not a guarantee. An accurate forecast uses local peak sun hours, a performance ratio and system simulation. Check with an engineer before ordering equipment.
:::

## What size does each load typically need?

- **Lights, fans, TV and phone charging:** a small 1 kW to 2 kW system can cover a modest daytime load.
- **A family home with fridge, washing machine and AC:** 5 kW to 10 kW is common; actual size follows the appliance list and operating hours.
- **A shop or clinic with cold storage and a computer room:** 10 kW to 30 kW may be needed, with load and backup requirements confirmed by an energy audit.
- **Industrial rooftops:** hundreds of kW are possible when the roof area is large and structurally suitable.

Use the free [Solar Load Calculator](load-calculator.html) to build a load list, and the [PV Array Sizing Calculator](pv-sizing-calculator.html) to turn a daily energy target into kWp, panel count and roof area.

## What actually changes at large scale

The physics stays the same: panels make DC and an inverter makes AC. What grows is complexity:

- String voltages might reach 1,000 V or 1,500 V DC instead of a few hundred volts at home.
- Protection includes DC fuses and combiners, surge protection, insulation monitoring and arc-fault protection where required.
- The earthing system must cover the mounting structure, inverter and transformer correctly.
- Metering and monitoring need to measure generation and export accurately.
- A utility connection study, permits and a competent contractor become critical.

## Common mistakes when choosing a size

- Choosing by price alone, without checking actual consumption from bills.
- Ignoring shading from trees, water tanks, nearby buildings or future construction.
- Forgetting that heat, dust and wiring losses reduce real output.
- Oversizing a system for a connection limit or transformer capacity that cannot accept the export.
- Assuming a battery solves every outage without checking inverter and load requirements.

## Frequently asked questions

### Is a 10 kW solar system big or small?

For most homes it is large; for a small shop, clinic or large family home it can be appropriate. It needs roughly 18 panels of 580 W each and around 50–55 m² of suitable area (more with row spacing and access).

### How many units does a 1 MW solar plant produce per day?

A rough estimate is 4,000–5,000 units (kWh) per day in many sunny regions. Seasonal variation, soiling, temperature and design quality matter; the true figure comes from a site-specific yield study.

### Is kW the same as kWh?

No. kW is power (the rate at that moment); kWh is energy (power multiplied by time). A 5 kW system running for four equivalent peak hours produces about 20 kWh of energy.

### Why does a power plant need a transformer?

For utility-scale projects, a transformer raises the inverter output voltage to the utility connection or transmission voltage. This reduces current over long distances and enables the plant to connect at the required voltage level.

## Bottom line

Solar systems scale from two panels to tens of thousands. The sizing principle stays the same everywhere: understand the load in kWh, estimate local generation per kW, and leave margin for real-world losses. To start, check your bill, use the [calculators](calculators.html), and confirm the final size with a qualified engineer.
