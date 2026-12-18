---
order: 3
title: "How to Size a Solar Inverter for a PV Array"
description: "Match a PV array to an inverter using AC power, DC voltage limits, MPPT window and per-MPPT current, with a worked 11 kWp example and topology comparison."
keywords: "solar inverter sizing, inverter dc ac ratio, mppt voltage window, string inverter sizing, max dc input voltage, solar inverter selection"
category: Design & Sizing
image: assets/img/img-600x400-3.jpg
image_alt: "Wall-mounted string inverter with DC isolator and cable entries below a residential solar array"
image_caption: "The inverter is the only component that sees every kilowatt-hour the array produces, so its limits define the whole array layout."
read_time: 8
quick_answer: "Size the inverter on **AC continuous power** first, then check four DC limits: maximum DC input power, maximum DC voltage at the coldest expected cell temperature, the MPPT window at the hottest, and current per MPPT. Most arrays land at a **DC/AC ratio of 1.1 to 1.3**, set by the [string sizing](solar-string-sizing-guide.html) rules."
---

## Start with AC power, not module count

Inverter sizing goes wrong when it starts from the module count. Begin on the AC side, because that is what the inverter is rated to deliver.

- **Grid-tied residential:** cover the array's realistic peak output, not the theoretical kWp. A 10 kWp array rarely exceeds 8.5 kW, so an 8 kW unit is normal.
- **Commercial with export limits:** the inverter is often capped by the connection agreement rather than the array.
- **Off-grid:** size for the largest simultaneous load plus motor starting surge, then add 20% to 30% margin.
- **Hybrid with battery:** the inverter must carry backup loads and charge the battery, so the AC rating follows the load schedule, not the PV array.

Once the AC rating is fixed, the DC side becomes a set of compatibility checks.

## The four DC limits that decide the string layout

These four limits, plus the number of MPPTs, decide how many modules go in series and how many strings run in parallel.

| Limit | Where it comes from | Condition to check |
| --- | --- | --- |
| Maximum DC input power | Inverter datasheet, often 1.3–1.5 × AC rating | Sum of module kWp |
| Maximum DC voltage | Absolute limit, often 1000 V or 1100 V | String Voc at the coldest expected cell temperature |
| MPPT voltage window | Lower and upper tracking limits | String Vmp at the hottest expected cell temperature |
| Maximum current per MPPT | Datasheet, with a separate Isc limit | Sum of parallel string Imp and Isc |

The number of MPPTs matters as much as the current rating. Two orientations, or one shaded string and one clear string, need separate trackers or the weaker string pulls the stronger one down.

:::warning Cold weather sets the maximum string length
Module voltage rises as temperature falls. A string that sits under 1000 V in summer can exceed it on a clear winter morning and destroy the inverter input stage. Use the coldest expected cell temperature for the site, not the annual average.
:::

## Worked example: 11 kWp on a 10 kW inverter

Take twenty 550 W modules, giving 11.0 kWp, with Voc 49.6 V, Vmp 41.8 V, Isc 14.0 A, Imp 13.2 A, Voc coefficient −0.25%/°C and Vmp coefficient −0.35%/°C.

The inverter is rated 10 kW AC, 15 kW maximum DC input, 1000 V maximum DC voltage, 200 V to 850 V MPPT window, 16 A and 24 A Isc per MPPT, with two MPPTs.

Cold check at −10 °C, a 35 °C drop from 25 °C:

:::formula
Voc(cold) = 49.6 × (1 + (−0.0025 × −35)) = 49.6 × 1.0875 = 53.9 V
18 modules in series: 18 × 53.9 = 970 V (inside 1000 V)
19 modules in series: 19 × 53.9 = 1025 V (over the limit)
:::

Hot check at 65 °C cell temperature, a 40 °C rise:

:::formula
Vmp(hot) = 41.8 × (1 + (−0.0035 × 40)) = 41.8 × 0.86 = 35.9 V
10 modules in series: 10 × 35.9 = 359 V (above the 200 V minimum)
:::

Twenty modules cannot split into 18 plus 2, since a two-module string would sit at 72 V in hot weather, far below the 200 V minimum. The layout is two strings of ten, one per MPPT, each carrying 13.2 A against a 16 A limit.

| Check | Datasheet limit | Array value | Result |
| --- | --- | --- | --- |
| Maximum DC power | 15.0 kW | 11.0 kWp | Pass |
| Maximum DC voltage | 1000 V | 539 V cold Voc | Pass |
| MPPT window | 200–850 V | 359–539 V | Pass |
| Current per MPPT | 16 A | 13.2 A | Pass |

The DC/AC ratio is 11.0 ÷ 10 = 1.1, comfortably conservative. Four more modules could go on a second MPPT, but not on an existing tracker.

## String, central, microinverter or hybrid

Topology changes what "sizing" means, because the conversion stage moves.

| Topology | Typical size | Strengths | Weak points |
| --- | --- | --- | --- |
| String inverter | 1–30 kW | One unit to service, high efficiency, low cost | Single point of failure, string-level tracking only |
| Central inverter | 100 kW to several MW | Low cost per kW, easy maintenance access | Long DC runs, one failure stops a whole block |
| Microinverter | 0.25–2 kW per unit | Per-module tracking, no high-voltage DC on the roof | More electronics, higher cost, more devices to monitor |

Microinverters suit roofs where shade is irregular or capacity is added in stages. Central inverters suit utility-scale blocks, and hybrid units suit sites with a DC-coupled battery. String inverters cover most residential and small commercial work because they are simple and repairable.

## Oversizing, part-load efficiency and heat

Efficiency is not flat across the load range. It rises from zero, peaks around 30% to 60% of rated output and flattens near full load. A lightly loaded inverter runs slightly less efficiently, but the difference is a few tenths of a percent, not a reason to downsize.

What matters more:

1. **Thermal derating.** Most inverters reduce output above roughly 40 °C to 45 °C ambient. Check the derating curve and mount the unit out of direct sun with the specified clearance.
2. **Altitude.** Above about 2000 m, thinner air reduces cooling capacity and some manufacturers derate.
3. **Standby and night consumption.** A few watts overnight adds up over 4000 dark hours a year.
4. **Grid code behaviour.** Voltage ride-through, reactive power and export limiting may reduce available AC output, changing the effective ratio.

## Frequently asked questions

### Can the inverter be smaller than my peak household load?

Yes for grid-tied systems: the grid supplies the difference, so the inverter only needs to cover generation. For off-grid or backup operation it must cover the loads directly, and peak load plus surge governs.

### What happens if the array exceeds the maximum DC input power?

The inverter limits its DC draw, so nothing fails immediately, but the warranty may be void and the safety certification no longer covers the configuration. Do not exceed the datasheet figure.

### Do I need one MPPT per roof orientation?

Not always, but it is the cleanest solution. Two orientations on one tracker lose a few percent because it settles between the two maximum power points. Beyond about 30° of difference, separate MPPTs are worth the cost.

### How much clearance does an inverter need?

Follow the installation manual, which usually specifies 200 mm to 300 mm above and below for convection. Units in enclosed garages often need more because ambient temperature rises.

## Bottom line

Fix the AC rating from the load or connection limit, then let the DC limits shape the array. Check cold Voc against maximum DC voltage, hot Vmp against the MPPT floor, and current against the per-MPPT rating. Run the numbers through the [PV sizing calculator](pv-sizing-calculator.html), then confirm the string layout with the [string sizing guide](solar-string-sizing-guide.html).
