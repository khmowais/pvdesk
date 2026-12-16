---
order: 38
title: "How to Convert Daily kWh Needs into a Solar System Size"
description: "Turn a daily kWh figure into a solar array size in kWp: the formula, performance ratio, worked example, module count, roof area, DC/AC ratio and seasonal checks."
keywords: "kwh to kwp, solar system size calculator, kwp calculation, daily kwh solar array, performance ratio, solar dc ac ratio, panels needed"
category: System Planning
image: img/img-600x400-2.jpg
image_alt: "Rooftop solar array sized from a daily household electricity consumption figure"
image_caption: "Daily kWh, peak sun hours and performance ratio are the three numbers behind every array size estimate."
read_time: 7
quick_answer: "Divide your **daily energy need in kWh** by the product of **peak sun hours** and the **performance ratio**: kWp = daily kWh / (PSH × PR). For 12 kWh per day at 4.5 peak sun hours and PR 0.78, that gives **12 / 3.51 ≈ 3.42 kWp**, which is about **7 panels of 550 W** and roughly 18 m² of module area."
---

## The formula: from daily kWh to kWp

Three quantities connect a household's energy use to an array size:

- **Daily energy need (kWh per day).** For a grid-tied house, take the annual consumption from bills and divide by 365. For an off-grid or backup design, use the load audit and pick the right season.
- **Peak sun hours (PSH).** The daily solar irradiation on the array plane, measured in kWh/m² per day. Because standard irradiance is 1 kW/m², the number is also the equivalent number of hours at full rated output. It is a property of location, tilt and orientation.
- **Performance ratio (PR).** The fraction of the array's nominal energy that actually reaches the load or meter after temperature, soiling, mismatch, cabling and inverter losses. A well-designed grid-tied system typically lands between 0.75 and 0.85.

The array's nominal rating follows directly:

:::formula
kWp = daily kWh / (PSH × PR)
Panels = kWp / module rating in kW, rounded up to a whole number
:::

The formula assumes the array is oriented and tilted near its optimum and is not heavily shaded. If either condition is false, adjust the PSH for the real plane, not the horizontal weather data. The [irradiance and peak sun hours guide](solar-irradiance-vs-peak-sun-hours.html) explains how to get plane-of-array values from horizontal data.

## Worked example: 12 kWh per day

Suppose a home uses 4,380 kWh per year, which is 4,380 / 365 = 12 kWh per day. The site receives 4.5 peak sun hours on the planned roof plane, and the design uses PR = 0.78.

1. Site yield per kWp: 4.5 × 0.78 = 3.51 kWh per kWp per day.
2. Array size: 12 / 3.51 = 3.419 kWp, rounded to **3.42 kWp**.
3. Cross-check by year: 3.42 × 4.5 × 0.78 × 365 ≈ 4,381 kWh, which matches the annual consumption.
4. Panel count with 550 W modules: 3.42 / 0.55 = 6.22, rounded up to **7 panels**.
5. Installed DC capacity: 7 × 0.55 = **3.85 kWp**.

Rounding up to whole panels is normal, and it means the array is slightly larger than the target. That extra capacity is useful for covering soiling, ageing and the days when consumption is higher than average.

## From kWp to panel count and roof area

A 550 W module is commonly around 1.13 m wide and 2.28 m long, giving an area of 2.58 m². Seven modules therefore need about 18.0 m² of active module area. With gaps between rows, clamps and edge set-backs, allow roughly 22 m² to 26 m² of usable roof.

| Check | Calculation | Result |
| --- | --- | --- |
| Target array | 12 / (4.5 × 0.78) | 3.42 kWp |
| Panels at 550 W | 3.42 / 0.55 = 6.22, round up | 7 panels |
| Installed DC rating | 7 × 0.55 | 3.85 kWp |
| Module area | 7 × 1.13 × 2.28 | 18.0 m² |
| Roof area with spacing and set-backs | about 1.2 to 1.4 × module area | 22 to 25 m² |
| DC/AC ratio with a 3 kW inverter | 3.85 / 3.0 | 1.28 |

If the roof can only hold five modules, the array drops to 2.75 kWp and covers about 10.7 kWh per day at the same site, leaving a shortfall that has to come from the grid, export, or a change in consumption. The reverse situation, a large roof with a small budget, is usually handled by choosing a higher-wattage module and adding panels in stages with a larger inverter.

## Losses, performance ratio and DC/AC ratio

The PR of 0.78 is not a fudge factor. It is the product of several independent losses, each of which can be estimated from the design.

| Loss component | Typical range | Comment |
| --- | --- | --- |
| Module temperature | 4% to 12% | Higher for hot climates and flush-mounted arrays with little rear ventilation |
| Soiling | 1% to 5% | Dust, pollen, bird droppings; depends on rain and cleaning |
| Module mismatch and light-induced loss | 1% to 2% | Larger in partly shaded or mixed-orientation strings |
| DC cabling and connectors | 1% to 2% | Keep DC voltage drop around 1% |
| Inverter conversion | 2% to 4% | Weighted efficiency at the site's annual irradiance profile |
| AC cabling, availability and degradation in year one | 1% to 3% | Includes maintenance downtime and first-year module loss |

For the example, 0.88 × 0.97 × 0.98 × 0.985 × 0.97 × 0.98 ≈ 0.78, where the factors represent 12% temperature loss, 3% soiling, 2% mismatch, 1.5% DC cabling, 3% inverter and 2% AC plus availability. A cool, coastal site with a ventilated array could sit near 0.84, while a hot inland roof with dust could be closer to 0.75.

The DC/AC ratio compares array kWp to inverter AC kW. A ratio of 1.1 to 1.3 is common for fixed, south-facing arrays: the inverter is slightly undersized relative to the array, so it clips a little energy at midday but runs nearer full output for more of the day, which improves conversion efficiency. In this example a 3 kW inverter gives 1.28, a reasonable pairing. East-west arrays and sites with frequent clouds can justify higher ratios; heavily constrained cooling or battery-charge limits argue for lower ones. More detail is in the [DC/AC ratio article](dc-ac-ratio-solar-design.html).

## Seasonal check and grid versus off-grid

A year-round average can hide a winter shortfall. Multiplying the array by monthly peak sun hours shows the spread for the 3.42 kWp target at PR 0.78.

| Month (illustrative) | PSH | Average daily output |
| --- | --- | --- |
| January | 2.5 | 6.7 kWh |
| April | 4.8 | 12.8 kWh |
| July | 6.0 | 16.0 kWh |
| October | 3.5 | 9.3 kWh |

For a grid-tied system, the January shortfall is supplied by the grid and the July surplus is exported, so the annual matching is what matters. For an off-grid system the array must cover the worst month without relying on the grid. Using January PSH of 2.5 and a system PR of about 0.68, which includes battery round-trip losses and charge controller inefficiency:

:::formula
Off-grid array = 12 / (2.5 × 0.68) = 7.06 kWp
:::

That is roughly double the grid-tied figure for the same daily load. Off-grid systems also need storage, a larger inverter for motor starting and a backup source for cloudy weeks. The [off-grid sizing guide](off-grid-solar-system-sizing.html) walks through those steps.

:::warning Match the PSH to the right plane and season
Using the horizontal annual average for a steep east-facing roof, or using the sunniest month for an off-grid cabin, underestimates the array. Use plane-of-array data at the real tilt and orientation, and for off-grid design use the worst month, not the annual mean.
:::

## Frequently asked questions

### Is kWp the same as kW of inverter output?

No. kWp is the DC rating of the modules at standard test conditions. The inverter is rated in AC kW and is usually slightly smaller; their ratio is the DC/AC ratio.

### What PR should I use for a first estimate?

0.78 to 0.80 is a sensible starting point for a well-oriented, unshaded grid-tied array in a temperate climate. Use 0.75 in hot or dusty locations and 0.82 to 0.85 for cool, clean, well-ventilated sites.

### How do I convert monthly kWh from a bill to daily kWh?

Divide the monthly figure by 30.4, or divide the annual figure by 365. Check that the month you pick is representative; December and July can differ by a factor of two or more.

### Why does my 3.42 kWp target need 3.85 kWp of panels?

Panels come in fixed sizes. Rounding 6.22 panels up to 7 adds about 12% more DC capacity, which is generally helpful and only becomes a problem if the inverter's maximum DC input is exceeded or the roof is too small.

## Bottom line

Divide daily kWh by peak sun hours times performance ratio, round up to whole panels, and check the result against roof area, inverter input limits and the worst month. For 12 kWh per day at 4.5 PSH and PR 0.78, expect about 3.42 kWp, or seven 550 W panels. Grid-tied systems can use the annual average; off-grid systems must be sized on the worst month with battery losses included. Run your own numbers in the [PV array sizing calculator](pv-sizing-calculator.html).
