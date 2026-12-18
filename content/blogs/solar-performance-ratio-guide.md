---
order: 5
title: "Solar Performance Ratio: Calculating and Improving PR"
description: "Calculate the performance ratio of a PV system from yield and plane-of-array irradiation, break down the loss stack, and use PR to find real system problems."
keywords: "solar performance ratio, pr calculation pv, performance ratio formula, solar system efficiency, pv yield calculation, performance ratio typical values"
category: Design & Sizing
image: assets/img/img-600x400-5.jpg
image_alt: "Monitoring dashboard showing solar array energy yield against irradiance over a full day"
image_caption: "Performance ratio compares what a system delivered with what the incoming irradiation should have produced at nameplate efficiency."
read_time: 7
quick_answer: "Performance ratio is **actual yield divided by reference yield**, where reference yield is plane-of-array irradiation divided by 1 kW/m². A 10 kWp array delivering 45 kWh on a day with **5.0 peak sun hours** has a PR of **90%**. Well-designed systems typically run **75% to 85%** across a year."
---

## What the performance ratio measures

Performance ratio answers one question: how much of the energy arriving at the array actually reached the meter. It is dimensionless and independent of system size, which makes it the standard way to compare a design against its own promise, or two systems against each other.

The calculation uses two yields, both expressed in kWh per kWp:

:::formula
Final yield = actual energy (kWh) ÷ array rating (kWp)
Reference yield = plane-of-array irradiation (kWh/m²) ÷ 1 kW/m²
Performance ratio = final yield ÷ reference yield
:::

The reference yield is numerically equal to peak sun hours. If the array plane receives 5.0 kWh/m² in a day, the reference yield is 5.0 hours, and a perfect system would produce 5.0 kWh per kWp. Anything less shows up as a PR below 1.0.

Two details decide whether a PR figure is trustworthy. First, the irradiation must be measured in the **plane of the array**, not on a horizontal surface. Second, the energy must come from a meter at the AC output, not from the inverter's internal DC estimate. Get either wrong and the number drifts by several percent without any physical cause.

## The loss stack behind a PR figure

PR captures every loss between incoming sunlight and delivered AC energy, except the irradiance itself. The individual losses multiply rather than add, so a stack of small percentages compounds into a larger total.

| Loss mechanism | Typical share of PR loss | Design lever |
| --- | --- | --- |
| Module temperature | 3–8% | Rear clearance, module choice, tilt, mounting |
| Inverter conversion | 1.5–3% | Efficiency curve, sizing, cooling |
| Soiling | 1–4% | Cleaning schedule, tilt, rainfall |
| Mismatch and DC wiring | 0.5–2% | String design, cable cross-section |
| AC wiring and transformer | 0.5–2% | Cable sizing, transformer selection |
| Shading | 0–10% | Layout, MPPT partitioning, obstructions |
| Availability and downtime | 0.5–3% | Monitoring, spare parts, service response |
| Degradation after year one | 0.3–0.7% per year | Module quality, thermal management |

Temperature is usually the largest single item, and it is also the one most often left out of naive estimates. A hot roof in summer can lose 8% to 12% of nameplate power while the inverter and cabling together lose only 2% to 3%.

:::tip Separate climate from workmanship
A system in a hot climate will always show a lower PR than an identical system in a cool one. If you need to compare installation quality across sites, use a temperature-corrected PR, which normalises module output to 25 °C before dividing. The raw PR then measures the site, and the corrected PR measures the system.
:::

## Worked example: 10 kWp at 5.0 peak sun hours

A 10 kWp array produces 45 kWh on a day when the plane-of-array irradiation is 5.0 kWh/m².

- Final yield: 45 kWh ÷ 10 kWp = **4.5 kWh/kWp**.
- Reference yield: 5.0 kWh/m² ÷ 1 kW/m² = **5.0 h**.
- Performance ratio: 4.5 ÷ 5.0 = **0.90, or 90%**.

Now check whether 90% is plausible by building the same figure from a loss stack: 4% temperature, 2.5% inverter, 1.5% soiling, 0.8% mismatch, 0.7% cabling and 0.5% availability.

:::formula
PR = 0.96 × 0.975 × 0.985 × 0.992 × 0.993 × 0.995 = 0.904
:::

The stack predicts 90.4%, and the measurement gave 90%. That agreement is a good sign that the irradiance sensor and energy meter are consistent. If the measured PR were 78% against a predicted 90%, roughly 12 percentage points of unexplained loss would need a physical cause: a partial shadow, a failed string, a dirty sensor, or a meter in the wrong place.

## Typical PR values and what moves them

Use these ranges as a sanity check, not a target. The climate sets much of the achievable value before the designer touches anything.

| System type | Typical annual PR |
| --- | --- |
| Cool climate, ground mount, regular cleaning | 82–88% |
| Temperate rooftop, residential | 78–85% |
| Hot climate, low tilt, moderate soiling | 72–80% |
| Hot desert utility plant | 75–82% |
| High-latitude site with snow cover | 70–80% |

A PR of 74% in a hot, dusty location may represent excellent engineering, while 84% in a cool climate may hide a failing string. Always compare a system with its own commissioning baseline and with similar systems nearby, rather than with a single industry number.

The largest controllable movers are:

1. **Temperature.** Raising modules 150 mm above the roof instead of 50 mm can cut cell temperature by several degrees and recover a percent or two of annual yield.
2. **Soiling.** In dusty regions, cleaning when the loss reaches 3% to 5% usually costs less than the energy lost by waiting.
3. **Availability.** A inverter that stays offline for a week costs about 2% of annual energy. Remote monitoring and a service agreement protect that share.
4. **Shading growth.** Trees grow. A design that passed at commissioning can lose several percent within a decade, so record the horizon at handover.

## Measuring PR with real monitoring data

A defensible PR measurement needs three things: a plane-of-array irradiance sensor, an AC energy meter, and matching time intervals.

- **Sensor choice.** A calibrated reference cell is cheap and stable; a thermopile pyranometer is more accurate but needs maintenance. Either must be mounted at the array tilt and azimuth, cleaned on schedule, and checked against a second sensor.
- **Meter placement.** Use the revenue meter or a dedicated AC meter. Inverter-reported energy often excludes export limiting and standby behaviour.
- **Interval matching.** Compare daily or monthly totals, never instantaneous readings, because the sensor and meter sample at different moments.
- **Data quality.** Remove intervals with sensor faults, icing, snow cover or known grid outages before averaging, and report the excluded share.

For a rooftop system without an irradiance sensor, PR can still be estimated from satellite irradiance data, but expect 3% to 5% uncertainty. That is fine for annual reporting and too coarse for diagnosing a two-percent loss.

## Frequently asked questions

### What is a good performance ratio for a solar system?

For an annual figure, 80% to 85% is good in a temperate climate and 75% to 80% is good in a hot one. Values above 88% usually mean a cool site, a clean array and a well-partitioned design.

### Does performance ratio include degradation?

Yes, if you measure it in later years. A PR measured in year ten includes accumulated module degradation, so compare it with the year-one baseline and with the warranty curve rather than with the original design estimate.

### Can PR be above 100%?

Occasionally, briefly. Cloud-edge enhancement, a cold clear morning or a miscalibrated sensor can push instantaneous values above 1.0. A sustained annual PR above 100% indicates a measurement problem, not a miracle.

### Why does my PR drop in summer?

Higher ambient temperature raises cell temperature, and module power falls roughly 0.3% to 0.4% per degree above 25 °C. Soiling and inverter derating also peak in summer, so a seasonal dip of 5 to 10 points is normal.

## Bottom line

Calculate PR from plane-of-array irradiation and metered AC energy, then compare the result with a loss stack built from the actual design. Use it to find unexplained losses, not to rank climates against each other. A system that tracks its commissioning PR within a couple of points over the years is behaving well; one that drifts downward needs a physical explanation. For the module-level loss that accumulates slowly and permanently, see the guide to [solar panel degradation](solar-panel-degradation-rate-guide.html), and use the [PV sizing calculator](pv-sizing-calculator.html) to set the yield baseline in the first place.
