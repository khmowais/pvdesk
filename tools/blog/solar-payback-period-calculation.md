---
order: 40
title: "Solar Payback Period Calculation with Tariffs and Degradation"
description: "Calculate solar payback with self-consumption, export tariffs, degradation, O&M and inverter replacement: a clearly labelled worked example, cash-flow table and sensitivity."
keywords: "solar payback period, solar payback calculation, solar panel payback, solar lcoe, solar cash flow, solar self consumption, solar roi"
category: System Planning
image: img/img-600x400-4.jpg
image_alt: "Household electricity meter and a spreadsheet showing solar payback cash flows"
image_caption: "Payback depends on how much of the output you use on site, the tariffs that apply, and the costs that arrive after the panels are on the roof."
read_time: 8
quick_answer: "Simple payback is **net system cost divided by first-year savings**. Savings equal self-consumed kWh × retail tariff plus exported kWh × export tariff. For a 5 kWp array producing 5,800 kWh in year one, with 45% self-consumed and clearly labelled illustrative tariffs, savings are about **1,038 per year** against a net cost of **7,500**, a simple payback of **7.2 years** before accounting for degradation and maintenance."
---

## Simple payback and what it leaves out

The simplest payback calculation is:

:::formula
Simple payback (years) = net system cost / first-year savings
First-year savings = self-consumed kWh × retail tariff + exported kWh × export tariff
:::

Net system cost is the price after any grants, tax credits or rebates, including installation, mounting, cabling and metering changes. First-year savings come from two streams, and they behave differently:

- **Self-consumption** replaces electricity you would have bought at the full retail tariff, which is usually the higher value. It is higher when the array faces the load profile: daytime occupancy, heat pumps, EVs or a battery.
- **Export** earns only the export tariff, which in many markets is lower than retail and can change with policy. If the grid connection has no export payment, exported energy has no direct value and sizing should focus on self-consumption.

Simple payback ignores everything after year one. That is why it is a screening number, not an investment appraisal. It ignores panel degradation, inverter replacement, cleaning and insurance, rising tariffs, and the time value of money. A more honest figure adjusts for those and is what the rest of this article works through.

All numbers below are **illustrative assumptions**, not a quote or a forecast for any market. Prices and tariffs vary widely by country, utility and time.

## Worked example with labelled assumptions

**Assumptions.** A 5 kWp rooftop array; year-one production 5,800 kWh (specific yield 1,160 kWh per kWp); 45% self-consumed, 55% exported; retail tariff 0.30 per kWh; export tariff 0.08 per kWh; net cost after incentives 7,500; module degradation 0.5% per year, linear; O&M 75 per year (1% of net cost); tariffs held flat in the base case.

1. **Blended value per kWh.** 0.45 × 0.30 + 0.55 × 0.08 = 0.135 + 0.044 = **0.179 per kWh**.
2. **Year-one savings.** 5,800 × 0.179 = **1,038**.
3. **Simple payback.** 7,500 / 1,038 = **7.2 years**.
4. **With O&M and degradation.** Savings fall each year as production falls, and 75 per year goes out. The net cash flow turns positive in year 8, giving a payback of **7.9 years**.

The 0.7-year gap is modest here, but it grows when maintenance or inverter costs are higher. The [degradation guide](solar-panel-degradation-rate-guide.html) explains how the 0.5% figure is derived and when a compounded curve is more appropriate.

## Cumulative cash flow through ten years

Using 0.5% annual production decline, flat tariffs and 75 per year O&M:

| Year | Production kWh | Energy value | O&M | Net cash flow | Cumulative |
| --- | --- | --- | --- | --- | --- |
| 1 | 5,800 | 1,038 | 75 | 963 | −6,537 |
| 2 | 5,771 | 1,033 | 75 | 958 | −5,579 |
| 3 | 5,742 | 1,028 | 75 | 953 | −4,626 |
| 4 | 5,713 | 1,023 | 75 | 948 | −3,678 |
| 5 | 5,685 | 1,018 | 75 | 943 | −2,736 |
| 6 | 5,656 | 1,012 | 75 | 938 | −1,798 |
| 7 | 5,628 | 1,007 | 75 | 932 | −866 |
| 8 | 5,600 | 1,002 | 75 | 927 | 62 |
| 9 | 5,572 | 997 | 75 | 922 | 984 |
| 10 | 5,544 | 992 | 75 | 917 | 1,901 |

The cumulative column crosses zero between years 7 and 8, matching the 7.9-year result. By year 10 the system has returned about 1,900 on a 7,500 outlay, before any inverter replacement. Note that the cash flow is not the same as profit: the 7,500 is spent at the start, and the cumulative figures show when that capital comes back.

## Degradation, inverter replacement, O&M and discounting

**Degradation** is already in the table. It is a small effect on payback because 0.5% per year takes 12 years to reach a 6% loss, but it matters more over a 25-year life and when comparing module warranties. Use the module datasheet's annual rate rather than a generic figure.

**Inverter replacement** is the big omission from most simple paybacks. A string inverter commonly needs replacement or major repair around year 10 to 15. In this example, allow **900 in year 12** as an illustrative cost. It does not change the 7.9-year payback, but it removes a year's savings and pushes the break-even point for total lifetime profit back.

**O&M** covers cleaning where needed, occasional connector or isolator repair, monitoring, insurance and the cost of getting someone on the roof. It is not normally zero, and on a remote or steep roof it can be significant.

**Discounting** recognises that money received in year 10 is worth less than money saved today. A discounted payback applies a discount rate, often a real rate of 3% to 6% for household decisions, to each year's net cash flow. At a 5% real rate, the 7.9-year undiscounted payback becomes roughly 9 years. The ranking of options is usually unchanged, but the absolute time to break even is longer.

For electricity systems, two more summary metrics are often quoted:

- **IRR (internal rate of return).** The discount rate at which the 25-year net cash flows have a present value of zero. It lets you compare solar with other uses of the same money, but it assumes reinvestment at the same rate and is sensitive to the terminal-year assumption.
- **LCOE (levelised cost of electricity).** Total lifecycle cost divided by lifetime energy. Using the assumptions above, a simplified undiscounted LCOE is (7,500 + 75 × 25 + 900) / (5,800 × 23.6 years-equivalent) ≈ 10,275 / 136,900 ≈ **0.075 per kWh**. A discounted LCOE would be higher. Compare it with the retail tariff you would otherwise pay, not with the export tariff.

## Sensitivity and practical use

Payback is far more sensitive to tariffs and self-consumption than to degradation. Recalculating the simple payback from the base case shows which assumptions deserve the most care.

| Change from base case | Year-one savings | Simple payback |
| --- | --- | --- |
| Base case | 1,038 | 7.2 years |
| Retail tariff 20% lower (0.24) | 882 | 8.5 years |
| Export tariff halved (0.04) | 911 | 8.2 years |
| Self-consumption rises to 65% | 1,293 | 5.8 years |
| Net cost 15% higher (8,625) | 1,038 | 8.3 years |
| Year-one production 10% lower | 934 | 8.0 years |

The first two rows are market risk you do not control. The third is designable: shifting daytime loads, adding a diverter for hot water or charging an EV at midday increases the share of output used on site, and it moves payback more than a small change in panel efficiency. The last two rows are the reasons to get accurate quotes, a real yield estimate and a proper shading survey before signing.

:::warning Keep assumptions visible
Write the tariff, self-consumption share, yield, degradation rate and cost assumptions into the same spreadsheet as the payback result. A payback figure quoted without its assumptions cannot be compared with another quote, and it ages badly when tariffs change.
:::

To get the year-one production figure for your own roof, start with the [PV sizing calculator](pv-sizing-calculator.html) and the method in [converting daily kWh into kWp](solar-system-size-kwh-to-kwp.html).

## Frequently asked questions

### What is a good solar payback period?

It depends on the tariff you avoid and the cost of capital. In markets with high retail tariffs and good sunshine, 5 to 8 years is common; with low tariffs, high equipment costs or poor orientation, 10 to 15 years is realistic. Compare it with the warranty life of the modules, not just the inverter.

### Should I include a battery in the payback calculation?

Only if you are buying it for backup or resilience, or if the tariff spread between import and export is large. Batteries add cost and round-trip losses, and they mostly shift self-consumption rather than create new savings. Model the battery as a separate investment.

### Why is my calculated payback shorter than the installer's?

Installers often quote simple payback on optimistic yield, high self-consumption and rising tariffs. Check whether they included inverter replacement, O&M and degradation, and whether their export tariff still applies to new systems.

### Does rising electricity price shorten payback?

Yes. If the retail tariff rises 3% per year and the export tariff stays flat, savings grow each year after degradation, and the payback in the example shortens to roughly 7 years including O&M. Whether that assumption is prudent depends on the market.

## Bottom line

Calculate simple payback as net cost divided by first-year savings from self-consumption plus export, then adjust for degradation, maintenance and inverter replacement to get a realistic break-even. In the illustrative example, 7,500 against 1,038 per year gives 7.2 years simple and 7.9 years adjusted. The biggest levers are the retail tariff and the share of production used on site, so get those right before trusting the result.
