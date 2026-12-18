---
order: 1
title: "Solar Panel Degradation Rate: What 0.5% per Year Means"
description: "How solar panel degradation works, typical annual rates, linear vs compounded loss, and how to model 25 years of output in your design and payback calculations."
keywords: "solar panel degradation rate, solar panel degradation per year, pv degradation, solar panel lifespan output, 25 year solar output"
category: Design & Sizing
image: assets/img/img-600x400-1.jpg
image_alt: "Rooftop solar array showing the long-term output of modules over 25 years"
image_caption: "Degradation is a slow, measurable loss of module power. Good design and monitoring keep it close to the lower end of the typical range."
read_time: 7
quick_answer: "Most modern crystalline silicon panels degrade at roughly **0.4% to 0.7% per year**, so a system typically keeps about **82% to 90% of its original output after 25 years**. Use **0.5% per year** for early planning, check the module datasheet warranty curve, and model degradation explicitly when comparing lifetime energy or payback."
---

## What solar panel degradation actually is

A solar module's power rating falls slowly with age. There is no single cause. Instead, several small mechanisms add up: light-induced degradation in the first weeks, slow deterioration of the cell's surface passivation, interaction with moisture and oxygen, thermal cycling of solder joints, yellowing or delamination of encapsulants, and gradual cover-glass soiling that cannot be fully washed off.

Manufacturers separate this into two phases. The first is a small initial drop during the first weeks or months of operation, typically well under 2% for good quality modules. The second is a steadier linear or slightly curved decline over decades. Datasheets usually express the second phase as a **warranty curve**: for example, no more than 2% loss in year one and no more than 0.55% per year thereafter. That is a contractual ceiling, not a guarantee of average real-world performance.

## Typical degradation rates

Use these ranges as planning benchmarks, then replace them with the actual datasheet figure for your chosen module.

| Module technology | Typical annual degradation | Typical output retained at year 25 |
| --- | --- | --- |
| Monocrystalline PERC | 0.45% to 0.60% | 85% to 89% |
| N-type TOPCon | 0.35% to 0.50% | 87% to 92% |
| HJT (heterojunction) | 0.25% to 0.40% | 89% to 94% |
| Older polycrystalline | 0.60% to 0.85% | 78% to 84% |
| Thin-film (varies widely) | 0.5% to 1.0% | 75% to 87% |

These are indicative industry ranges. A cheap module can perform well, and a premium module can degrade faster than expected if it runs hot, gets microcracked during installation, or sits in a harsh coastal environment. The datasheet warranty tells you what the manufacturer is willing to back; your design and installation quality decide where you land inside the range.

## Linear vs compounded degradation

Designers often approximate degradation as a fixed percentage of the original rating lost each year: 0.5% of year-one output every year. That is a **linear** model. The physical process is closer to a percentage of the remaining output, which is **compound**. The difference is small over 25 years but worth knowing.

:::formula
Linear: P(n) = P₁ × (1 − d × (n − 1))
Compounded: P(n) = P₁ × (1 − d)^(n − 1)
where d is the annual degradation rate and n is the operating year
:::

For d = 0.5% and P₁ = 10 kWp:

| Year | Linear model | Compounded model | Difference |
| --- | --- | --- | --- |
| 1 | 10.00 kWp | 10.00 kWp | 0 |
| 10 | 9.55 kWp | 9.56 kWp | 0.01 kWp |
| 20 | 9.05 kWp | 9.09 kWp | 0.04 kWp |
| 25 | 8.80 kWp | 8.82 kWp | 0.02 kWp |

At 0.5% per year the two models barely differ. At 0.8% per year the gap grows to roughly 0.15% of original output by year 25. For most residential and commercial yield studies, a linear year-over-year loss is a reasonable simplification. For lifetime revenue models or performance guarantees, use the compounded form and state which one you chose.

## Worked example: lifetime energy from a 10 kWp array

Suppose a 10 kWp rooftop system produces **15,000 kWh in year one** at its location. We will use 0.5% per year linear degradation and ignore other year-to-year changes.

- Year 1 output: 15,000 kWh.
- Year 10 output: 15,000 × (1 − 0.005 × 9) = **14,325 kWh**.
- Year 25 output: 15,000 × (1 − 0.005 × 24) = **13,200 kWh**.
- Average output across 25 years: roughly **14,100 kWh per year**, or about 94% of the year-one figure.
- Total 25-year production: about **352,500 kWh**.

That total is what you multiply by the value of solar energy to estimate lifetime savings. If you forgot degradation and simply multiplied 15,000 kWh by 25, you would get 375,000 kWh — an overestimate of about 6.4%. Over a 30-year horizon the overestimate grows to roughly 7.5% at 0.5% annual loss.

:::tip Read the right number off the datasheet
Many datasheets mix two different numbers: **first-year degradation** (for example ≤2%) and **annual degradation after year one** (for example 0.55%). Do not apply the 2% figure every year. Model year one separately if you want to be precise, then apply the annual rate from year two onward.
:::

## Why real systems sometimes degrade faster

A warranty curve assumes the module is installed and operated within its ratings. Field degradation can exceed it when:

- **Thermal stress is high.** Roof-mounted modules with little rear ventilation in hot climates run hotter, accelerating encapsulant and interconnect ageing. Keep at least the manufacturer's minimum clearance and avoid trapping heat under the array.
- **Installers damage cells.** Standing on modules, dropping them, or clamping outside the allowed zones creates microcracks. Those cracks can grow under thermal cycling and cut output. Follow the clamp placement guide and handle modules in pairs.
- **Humidity and salt reach the cells.** Damaged backsheets, poorly sealed junction boxes and cut cable insulation let moisture in. In coastal or humid locations, specify modules with proven encapsulant and backsheet construction and inspect after major storms.
- **System voltage stresses the modules.** Potential induced degradation (PID) is a voltage-driven loss that shows up more often in large ungrounded strings with demanding climates. It is covered separately in the PID article.
- **Soiling is confused with degradation.** Dirty glass can cut output by several percent between cleanings, and the loss recovers when the array is washed. Always compare module performance in a similar soiling state before blaming the modules.

## How to measure degradation on an existing system

You do not need a laboratory. A reasonable field estimate compares a clean array's output under stable irradiance with its expected output from the datasheet and a current weather source.

1. **Normalise to measured irradiance.** Record AC or DC power alongside plane-of-array irradiance in kW/m². Divide power by irradiance to get an effective kWp reading, then correct for module temperature using the temperature coefficient.
2. **Clean first.** Wash a test section and measure immediately. Soiling loss is reversible and should not be treated as permanent degradation.
3. **Compare with year-one data if available.** Use the same season, similar sun angle and similar module temperature. Comparing a December reading with a July commissioning log is meaningless.
4. **Use a trend, not a single point.** A yearly clean-and-test record of the whole array gives a cleaner signal than one noisy afternoon. Monitoring software that reports performance ratio over time is even better.

If the measured loss is more than about 0.8% per year beyond early-year degradation, look for a system problem before concluding the modules are tired: string mismatch, shading growth, inverter clipping, hot spots or loose connectors. See the guide on [diagnosing underperformance](solar-system-underperformance-diagnosis.html) for a step-by-step method.

## Where degradation fits in design and payback

Degradation should appear in three places:

1. **PV sizing.** Size the array using its expected year-one output, then check that the later-year output still covers the load or revenue assumption you care about. The free [PV array sizing calculator](pv-sizing-calculator.html) gives you the year-one estimate to start from.
2. **Payback and lifetime value.** Apply the degradation curve to yearly energy, alongside any tariff inflation and O&M costs. Use a spreadsheet or a simple annual table rather than a flat average.
3. **Replacement planning.** Inverters commonly need replacement or major service before modules reach year 25. Add that cost to the lifecycle model. Modules are usually expected to keep operating well past 25 years, but at reduced output.

For non-compounding design comparisons, a useful shortcut is the **lifetime capacity factor**: the average fraction of year-one output delivered over N years is approximately 1 − d × (N − 1) / 2. For 25 years and d = 0.5%, that is 94%, matching the worked example.

:::warning Do not confuse power warranty with expected output
A 25-year warranty that guarantees 84% of nominal power is not a prediction that the system will produce 84% of its year-one energy. It is a minimum power threshold under test conditions. The energy produced also depends on irradiance, temperature, soiling, inverter losses and availability, all of which are captured by the performance ratio.
:::

## Frequently asked questions

### How much do solar panels degrade in 25 years?

At a typical 0.5% per year, a panel loses about 12% of its initial output over 25 years and retains around 88%. Premium or modern N-type modules may retain 90% or more, while older or poorly installed modules can fall below 80%.

### Do solar panels degrade faster in hot climates?

Heat accelerates the underlying ageing mechanisms, so yes, modules in consistently hot locations tend to sit at the upper end of the degradation range. Good rear ventilation and choosing modules with suitable temperature coefficients reduce the effect.

### Is degradation covered by warranty?

Most module warranties cover power output below a specified curve for 25 to 30 years, plus a separate product warranty for defects. Keep your commissioning records and annual performance data; a claim is much easier to support with normalised measurements over time.

### Does cleaning reset degradation?

No. Cleaning removes reversible soiling and can recover several percent of output, but it does not repair the cell-level changes that cause permanent degradation. Always clean before measuring to avoid mixing the two effects.

## Bottom line

Plan with a realistic annual degradation rate from the actual module datasheet, typically 0.4% to 0.7% per year for modern crystalline silicon. Use a linear approximation for simple estimates and compound loss for detailed lifetime models, and keep soiling, hot spots and installation damage out of the degradation bucket. If you want to see how degradation changes the array you need in year one, [size the PV array first](pv-sizing-calculator.html), then apply the yearly loss to the production estimate.
