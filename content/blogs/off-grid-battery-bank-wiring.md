---
order: 25
title: "Wiring a Battery Bank: Series, Parallel and Busbar Practice"
description: "Wire a solar battery bank correctly: series and parallel maths, 4S2P layouts, equal-length cables, busbars, per-string fusing, torque and commissioning checks."
keywords: "battery bank wiring, series parallel batteries, 48V battery bank, battery busbar, battery fuse sizing, off-grid battery wiring"
category: Batteries & Storage
image: assets/img/img-600x400-1.jpg
image_alt: "Off-grid battery bank with busbars, equal-length cables and per-string fuses"
image_caption: "Equal cable lengths and a common busbar keep parallel strings sharing current evenly as they age."
read_time: 7
quick_answer: "Wire batteries in **series to raise voltage** and in **parallel to raise capacity**. Four 12.8 V 100 Ah modules in series make 51.2 V 100 Ah; two such strings in parallel make 51.2 V 200 Ah, or 10.24 kWh. Use equal-length cables or busbars, fuse every parallel string, torque terminals to the manufacturer's figure and never mix ages or chemistries."
---

## Series raises voltage, parallel raises capacity

A battery bank is built from modules connected in two ways:

- **Series:** voltages add, capacity in amp-hours stays the same, energy adds. Four 12.8 V 100 Ah modules become 51.2 V 100 Ah, or 5.12 kWh.
- **Parallel:** capacity adds, voltage stays the same, energy adds. Two 12.8 V 100 Ah modules become 12.8 V 200 Ah, or 2.56 kWh.

The energy check is a useful habit: each 12.8 V 100 Ah module holds 12.8 × 100 = 1,280 Wh, and every layout made from eight modules must total 8 × 1.28 = 10.24 kWh regardless of how they are wired. If your arithmetic does not match, a connection is wrong.

Most LFP modules of this size allow up to four in series, giving a 51.2 V nominal pack for a 48 V inverter. The BMS is usually built for a fixed series count, so check the datasheet before adding a fifth module in series.

## Worked bank layouts from 12.8 V modules

Using eight 12.8 V 100 Ah modules:

| Layout | Voltage | Capacity | Energy | Suitable system | Comment |
| --- | --- | --- | --- | --- | --- |
| 4S2P | 51.2 V | 200 Ah | 10.24 kWh | 48 V inverter | Common off-grid choice |
| 2S4P | 25.6 V | 400 Ah | 10.24 kWh | 24 V inverter | Double the current for the same power |
| 8S1P | 102.4 V | 100 Ah | 10.24 kWh | 96 V inverter | Only if the inverter window allows it |
| 1S8P | 12.8 V | 800 Ah | 10.24 kWh | 12 V inverter | Very high currents, rarely sensible |
| 4S3P | 51.2 V | 300 Ah | 15.36 kWh | 48 V inverter | Twelve modules, more autonomy |

The 4S2P arrangement is the usual starting point for a 48 V off-grid home. It keeps current moderate: a 5 kW load draws about 110 A, which is 0.55C for a 200 Ah bank. The same 5 kW on a 12.8 V bank would draw over 400 A, requiring very large cables and a battery that can supply it.

## Equal-length cables and busbars

Parallel strings share current according to their total resistance. If one string has shorter or thicker cables, it carries more current, charges and discharges deeper, and ages faster. Over months the strings drift apart in state of charge, and the weaker string is worked harder still.

:::formula
Series: V_total = V_module × N_series, Ah stays the same
Parallel: Ah_total = Ah_module × N_parallel, V stays the same
Energy: kWh = V_nominal × Ah_total ÷ 1000
:::

The practical fix is a common busbar for the positive and negative terminals, with every string using the same cable size and length. A diagonal take-off from the two ends of a terminal bar achieves a similar result on a small bank: positive from one end, negative from the other. A busbar is easier to inspect and expand.

Size the busbar for the total current with margin, and support it mechanically so cable weight does not load the terminals. Cover exposed bar with an insulating shield. For a 48 V 200 Ah bank feeding a 5 kW inverter, the main cable might carry 120 to 150 A continuously, so the busbar, lugs and main fuse should be rated above that, after ambient temperature derating. The [cable sizing guide](solar-cable-sizing-guide.html) covers conductor and voltage drop checks in detail.

## Fusing, disconnection and isolation

Each parallel string needs its own fuse or DC-rated breaker close to the battery positive terminal. If one string develops an internal short, the other strings will feed it with large current; the string fuse limits that current and protects the cable.

Choose the fuse above the string's maximum expected continuous current but below the cable's ampacity, and confirm it can interrupt the battery's prospective short-circuit current. Lithium banks can deliver very high fault current, so use DC-rated fuses with a suitable interrupting rating rather than an AC fuse or a generic automotive blade fuse. The main bank fuse or breaker protects the cable to the inverter, and a DC isolator allows the inverter to be serviced.

Points that are often missed:

- Fuse the positive conductor unless the installation standard or manufacturer requires otherwise.
- Use a DC-rated device; AC breakers may not extinguish a DC arc.
- Do not use a load-break switch as a substitute for a fuse.
- Label each string so a blown fuse can be traced.
- Provide a means to isolate each string for maintenance without dismantling the bank.

## Torque, balancing and commissioning checks

Loose terminals are a common cause of overheating and fire. Use a calibrated torque wrench and the manufacturer's figure, not a guess. Re-check after the first high-current cycle and at annual service. Clean contact surfaces, and use the specified antioxidant only where the manufacturer calls for it.

Before paralleling, bring every module to a similar voltage, ideally within about 0.05 V or the figure the manufacturer states. A large voltage difference causes a surge of current between packs when the fuse is inserted. Many installers charge each module individually, then connect the bank through a pre-charge resistor before closing the main disconnect.

Never mix lead-acid and lithium, different lithium chemistries, different nominal voltages or modules of very different age in one bank. The BMS cannot balance around mismatched capacity, and the older modules will be overworked.

Commissioning checks:

1. Verify polarity at every terminal before connecting.
2. Measure insulation resistance to earth where the inverter requires it.
3. Confirm all torque values and record them.
4. Measure string voltages and compare them before closing fuses.
5. Apply a load and check terminal and busbar temperatures with a thermal camera.
6. Measure voltage drop from battery to inverter at full load.
7. Record settings, serial numbers and commissioning date.

## Frequently asked questions

### Can I connect batteries of different capacities in parallel?

Only if the manufacturer explicitly allows it, and even then the smaller module carries a disproportionate share of current. For a DIY bank, use identical modules. If you need more capacity, add a whole new string of the same type rather than mixing a large and small module.

### Should I fuse the negative as well as the positive?

Most standards and manufacturers require overcurrent protection in the positive conductor for a floating battery bank. Some installations or local rules call for both poles to be switched or protected. Follow the battery and inverter instructions and the local wiring code for your country.

### How many batteries can I connect in series?

The BMS and manufacturer set the limit. Many 12.8 V LFP modules allow four in series for 51.2 V; some allow more with an external BMS. Exceeding the series limit can overstress the BMS's balancing circuit and void the warranty.

### Do battery cables need to be the same length?

Yes for parallel strings. Equal length and size make resistance similar, so current divides evenly. Within a series string, length does not affect sharing, but keep all cables short and adequately sized.

## Bottom line

Build the bank from identical modules, decide the series count from the inverter's voltage window, then parallel strings only with equal-length cables and a common busbar. Fuse every string, torque every terminal and commission with measurements rather than assumptions. Start from the [battery bank sizing guide](battery-bank-sizing-guide.html) to get the kWh and amp-hours right, then use the [cable sizing guide](solar-cable-sizing-guide.html) to choose conductors and protection.
