---
order: 43
title: "What to Track in Solar Monitoring: Yield, PR and Alarms"
description: "Track yield, specific yield, performance ratio, self-consumption and battery health so you can spot real faults instead of chasing weather."
keywords: "solar monitoring metrics, specific yield kwh kwp, solar performance ratio, self-consumption solar, inverter fault codes, solar monitoring alarms"
category: System Planning
image: assets/img/img-600x400-1.jpg
image_alt: "Solar monitoring dashboard showing daily yield, performance ratio and inverter status"
image_caption: "A useful dashboard answers three questions: how much was produced, how much should have been produced, and what changed."
read_time: 7
quick_answer: "The four numbers worth reviewing every week are **daily and monthly yield**, **specific yield in kWh/kWp**, **performance ratio** and **self-consumption**. Add battery state of charge, cycle count and inverter fault history where storage is installed. Compare against a weather-normalised baseline set at commissioning, not against last week's weather."
---

Monitoring is only useful when you know what normal looks like, and normal is set on commissioning day.

## Set the baseline at commissioning

Record the date, array kWp, inverter model, firmware, string layout, tilt, azimuth and the first full day of production. Note the irradiance source too: a satellite-fed portal and a rooftop pyranometer disagree by several percent on partly cloudy days, and every performance ratio figure inherits that choice.

Keep the record outside the app, because portals change and subscriptions lapse. A PDF of the first month protects a warranty claim five years later.

## Energy and yield metrics that mean something

A 6 kWp array in Norway and one in Kenya produce very different annual totals, and neither is faulty.

| Metric | Unit | How it is calculated | What a change suggests |
| --- | --- | --- | --- |
| Daily and monthly yield | kWh | Metered AC energy | Weather, soiling, outage |
| Specific yield | kWh/kWp | Yield ÷ array kWp | Site quality, cross-system comparison |
| Performance ratio | ratio or % | Yield ÷ (POA irradiance × kWp) | Losses beyond the solar resource |
| Self-consumption | % | Self-used energy ÷ generation | Load pattern, tariff behaviour |
| Availability | % | Hours producing ÷ hours expected | Faults, grid trips, comms loss |

**Specific yield** is the fairest way to compare two systems of different sizes, or one system across years. A temperate site might deliver roughly 900 to 1,200 kWh/kWp per year and a sunny arid site 1,500 to 1,800. Use your own first year as the reference.

**Performance ratio** removes the weather from the comparison, which makes it the metric to watch for equipment problems.

## Performance ratio and weather normalisation

PR bundles temperature, soiling, mismatch, cabling, conversion and downtime into one number.

:::formula
PR = E_AC (kWh) ÷ (H_POA (kWh/m²) × P_STC (kWp))
Example: 34.1 kWh ÷ (5.2 kWh/m² × 8 kWp) = 0.82
:::

Most well-ventilated systems land between 0.75 and 0.85 over a month. Values above 0.90 deserve a check on the irradiance sensor or the array rating.

Compare a month with the same month last year, or watch the trend rather than absolute energy. A cloudy June at 0.80 is healthy; a sunny June at 0.72 is not.

Heat matters too. Module power falls roughly 0.3% to 0.4% per °C above 25 °C for crystalline silicon, so a heatwave pulls PR down without any fault.

## Self-consumption, battery and inverter signals

For grid-tied systems, self-consumption and import/export show whether the system does the job you bought it for. A house exporting 70% of generation at a low tariff and buying back at a high one has a tariff problem, not an equipment fault.

With a battery, add these to the weekly review:

- **State-of-charge range.** A battery that never passes 60% or never drops below 40% is held in a narrow band by a setting or tariff.
- **Cycle count and throughput.** Compare against the warranty, usually expressed in cycles or total MWh.
- **Round-trip efficiency.** Energy out divided by energy in over a month. A clear downward trend points to cell imbalance, heat or a failing BMS.
- **Backup events.** Frequent short transfers usually mean a weak grid rather than a battery fault.

On the inverter side, log fault codes with timestamps, derating hours, maximum DC voltage and grid voltage. One overvoltage trip is noise; three in a week at the same time of day is a pattern.

## Alarms, thresholds and the monthly log

Default thresholds protect the equipment; they are not tuned to inform the owner. Set alerts on:

1. Zero production during daylight for more than one hour.
2. Performance ratio more than 10 percentage points below baseline for a week.
3. The same inverter fault code three times in seven days.
4. Battery state of charge below the configured reserve.
5. Communication loss longer than 24 hours, often the first sign of a tripped breaker.

Keep a monthly log of month, yield, specific yield, PR and any event. Twelve rows a year shows a trend and takes ten minutes. The [performance ratio guide](solar-performance-ratio-guide.html) explains how to read a drift.

:::note Alarms are not diagnosis
A grid fault alarm means the inverter saw voltage or frequency outside its window. It does not say whether the cause is a loose neutral, a utility tap change or a failing board. Record the timestamp and measured value before resetting anything.
:::

Monitoring data also carries warranty claims. Export raw data rather than a screenshot, with the baseline, PR trend, cleaning dates and string current comparisons. "PR fell from 0.82 to 0.71 between March and August while the array was cleaned in April" is much harder to dismiss than "output is 15% down". The [calculators page](calculators.html) has tools for rebuilding expected figures by hand.

## Frequently asked questions

### How often should I check the monitoring portal?

A weekly glance catches most faults within days, and a monthly review with the five-field log is where trends appear. Daily checking produces alarm fatigue, because weather moves the numbers far more than faults do.

### Why is my performance ratio lower in summer?

Heat. Module temperature in full sun can sit 25 °C to 30 °C above ambient, and the temperature coefficient costs several percent of power. A summer PR of 0.76 against a spring PR of 0.84 is normal for an unventilated roof array.

### What counts as a real production fault?

A sustained gap that weather cannot explain: one string at half the current of its neighbours, a PR drop of more than 10 points for a week, or repeated inverter trips at the same time of day. Single low days are almost always clouds.

### Can I monitor a system without internet access?

Yes. Local logging to an SD card, a logger with a cellular modem, or a Modbus reader on the inverter port all work. Off-grid sites often use a cellular logger with a low data plan and weekly uploads.

## Bottom line

Pick four numbers, set a baseline on commissioning day and review them on a fixed schedule. Yield tells you what happened, specific yield lets you compare systems, performance ratio separates equipment health from weather, and self-consumption shows whether the design matches how the building uses power. Everything else is detail you reach for when one of those four moves.
