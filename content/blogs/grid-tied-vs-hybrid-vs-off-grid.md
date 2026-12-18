---
order: 42
title: "Grid-Tied vs Hybrid vs Off-Grid Solar: Which Fits Your Site?"
description: "Grid-tied, hybrid and off-grid solar differ in components, battery needs, backup capability and grid rules. Compare them before you commit."
keywords: "grid-tied vs hybrid solar, off-grid solar system, hybrid inverter battery, solar backup power, net metering rules, solar system comparison"
category: System Planning
image: assets/img/img-600x400-6.jpg
image_alt: "Three solar installations showing grid-tied, hybrid and off-grid system layouts"
image_caption: "The array looks similar in all three cases. The difference is what happens between the DC bus and the loads."
read_time: 7
quick_answer: "Choose **grid-tied** when the grid is reliable and you want the lowest cost per kWh. Choose **hybrid** when you need backup or want to store your own generation. Choose **off-grid** only when no connection exists or the connection cost is prohibitive. A grid-tied inverter alone will not run your house during an outage."
---

Every installation shares the same front end: modules, mounting, DC cabling, string protection, an isolator and earthing. The architecture is decided by what sits between the DC bus and the loads, and by what happens when the grid fails.

## How the three architectures differ

**Grid-tied.** A string inverter follows the grid and has no battery. Generation serves site loads or is exported, and anti-islanding disconnects the inverter when grid voltage or frequency leaves the allowed window.

**Hybrid.** A hybrid inverter keeps the grid connection, adds a battery and usually a backup output. The battery charges from solar, grid or both, and during an outage the inverter islands and supplies the backup circuits.

**Off-grid.** A charge controller feeds a battery bank and a stand-alone inverter supplies the load. Winter production, cloudy spells and surge currents must all be covered by the array, the battery or a generator.

AC-coupled storage is a common retrofit: an existing grid-tied inverter plus a separate battery inverter, behaving like a hybrid system in two boxes.

## Components, batteries and grid interaction

A grid-tied system has no battery, a grid-following inverter and an export path. A hybrid adds storage, a backup output and a transfer arrangement, and can charge from solar, grid or both. An off-grid system carries the largest battery and cannot export.

Local rules decide the rest. Net metering, net billing, feed-in tariffs, zero-export requirements and export caps change the economics, and some change the hardware: an export limiter, a relay or storage may be needed to keep exported power below a fixed figure. Rules vary by country, state and sometimes by transformer, so confirm them with the utility before ordering equipment.

## The outage misconception

The most expensive misunderstanding in residential solar is that a grid-tied system keeps the lights on during a power cut. It does not, deliberately: anti-islanding protects line workers from voltage fed back through a conductor they believe is dead.

A battery on the DC bus does not change that by itself. Backup needs an inverter with a defined backup output, a transfer arrangement and a sub-panel wired to the circuits you want to keep: refrigeration, lighting, router, a few sockets, perhaps a well pump. Heating, air conditioning and an EV charger normally stay off that list.

:::warning Backup power is limited by the inverter, not just the battery
A 5 kW hybrid inverter cannot deliver 7 kW to the backup output, even with a 20 kWh battery behind it. Check surge ratings against the starting current of pumps and compressors.
:::

## Cost, efficiency and complexity

Batteries dominate the cost difference. Grid-tied is cheapest per installed kilowatt: fewest components, no storage losses. Hybrid adds the battery, a more capable inverter and usually a backup panel. Off-grid often costs most per kWh delivered, because array and battery are sized for the worst week rather than the annual average.

Efficiency follows the same order. A grid-tied inverter converts at roughly 96% to 98%. A DC-coupled lithium battery adds 5% to 12% round-trip loss on the stored share, and off-grid carries that loss on nearly every kilowatt-hour plus inverter standby consumption.

Complexity is a running cost too: hybrid and off-grid systems have more settings, more failure points and more maintenance.

## Matching the architecture to your site

| Site situation | Best fit | Why |
| --- | --- | --- |
| Reliable grid, daytime load, workable export tariff | Grid-tied | Lowest cost per kWh, no storage losses |
| Reliable grid, evening load, short outages | Hybrid | Shifts midday yield to evening, keeps critical loads alive |
| Weak grid, long or daily outages | Hybrid with generator support | Battery covers most events, generator the long ones |
| No connection within reach, modest load | Off-grid | The only practical option, but size for the worst season |
| Seasonal cabin or irrigation pump | Off-grid or hybrid | Intermittent load, often far from a connection |

Answer three questions before committing:

1. How many outage hours per year do I see, and how long do they last?
2. Which loads must run during an outage, and what is their surge current?
3. What do the utility's export and connection rules allow today?

Sizing starts with the load. A [load audit](load-calculator.html) gives daily kWh, peak kW and surge figures, and [solar design basics](solar-design-basics.html) covers the rest.

:::formula
Usable battery (kWh) = E_day (kWh) × autonomy (days) ÷ (DoD × η_inverter)
Example: 8 kWh/day × 2 days ÷ (0.8 × 0.9) = 22.2 kWh
:::

That is usable capacity, not nameplate. For autonomy and temperature derating, see [off-grid system sizing](off-grid-solar-system-sizing.html).

## Frequently asked questions

### Can I add a battery to a grid-tied system later?

Sometimes. A hybrid-ready inverter with a battery input makes it straightforward. With a standard string inverter you either replace it or add an AC-coupled battery inverter. Check the model and firmware support first.

### Does a hybrid system always provide backup?

No. Some hybrid inverters shift self-consumption and export but have no backup output or cannot form a grid island. The datasheet must state a backup mode with a defined transfer time, and the backup circuits need a separate panel.

### Is off-grid cheaper than a grid connection?

In remote locations the connection quote can exceed a full off-grid system, especially where a long service drop, transformer or trenching is required. Near existing infrastructure, a connection is almost always cheaper and more reliable than winter-sized storage.

### Can I export from a hybrid system?

Usually yes, if the utility allows it and the inverter is configured and approved for export. Many hybrid systems default to zero or limited export because of local rules. Confirm the setting with your installer.

## Bottom line

Match the architecture to the grid you actually have, the loads you cannot lose and the rules your utility enforces. Grid-tied is simplest and cheapest where the grid is dependable. Hybrid earns its cost when backup matters. Off-grid is a sizing problem first, and it starts from a real load audit.
