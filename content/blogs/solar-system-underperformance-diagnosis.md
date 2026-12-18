---
order: 50
title: "Solar Output Dropped: A Step-by-Step Diagnosis Checklist"
description: "Output down? Work from monitoring data to weather, soiling, shading and string faults before calling anyone, with a decision table for each symptom."
keywords: "solar output dropped, solar system underperformance, solar troubleshooting checklist, string current mismatch, solar performance diagnosis, inverter fault finding"
category: Maintenance & Troubleshooting
image: assets/img/img-600x400-2.jpg
image_alt: "Solar monitoring graph showing a sudden drop in daily yield against the previous week"
image_caption: "A drop is only a fault if weather, season and soiling cannot explain it. Start with the data."
read_time: 8
quick_answer: "Check monitoring and alarms first, then normalise for weather and season, then look for soiling, snow, new shading and tripped breakers. If the loss persists, compare string currents and voltages at the inverter. Escalate anything involving DC connectors, insulation faults or a hot component to a qualified technician."
---

## Start with the data, not the roof

A production drop is a symptom, not a diagnosis. Before climbing anywhere, establish what changed and when. Pull daily yield for the last 30 days and compare it with the same period last year, with the previous month, and with the site's commissioning baseline.

Three questions narrow the search quickly:

1. **Is the drop sudden or gradual?** A step change points to an event: a trip, a disconnected string, a new obstruction, a failed component. A slow decline points to soiling, shading growth, degradation or a developing connection fault.
2. **Is it the whole system or one part?** A single string, MPPT or module is a different problem from a site-wide loss.
3. **Does it match the weather?** A cloudy week explains a 40% drop with no fault at all.

Write the answers down before touching anything. The pattern usually eliminates most of the checklist on its own, and it becomes the evidence you need if a warranty claim follows.

## Rule out weather and season

Solar yield is dominated by irradiance and temperature, and both move constantly. A 20% month-on-month drop in autumn is normal. A 20% drop in June is not.

Normalise before judging. Performance ratio is the right tool: divide actual AC energy by the product of plane-of-array irradiance and array kWp. If PR is stable and energy is down, the weather is responsible. If PR has fallen, something in the system changed.

:::formula
E_expected (kWh) = P_STC (kWp) × H_POA (kWh/m²) × PR
Example: 6 kWp × 4.8 kWh/m² × 0.80 = 23.0 kWh
:::

Also account for temperature. A heatwave raises cell temperature and pulls PR down by several points without any fault. Cool, windy spring days can push PR above the annual average. Compare like with like: same month, similar irradiance, similar module temperature.

If the site has no irradiance sensor, use a nearby weather station or satellite-derived irradiance, and accept a wider margin of error. A 5% discrepancy is inside the noise. A 15% discrepancy is not.

## Check the simple physical causes

Most call-outs end here. Work through the list in order of effort, not in order of likelihood.

- **Snow or ice cover.** Complete cover gives zero output. Partial cover is worse than it looks, because one covered module can pull down a whole string.
- **Soiling.** Dust, pollen, bird droppings and agricultural spray all reduce yield. Compare a cleaned test module with a dirty neighbour to quantify it. The [cleaning guide](solar-soiling-cleaning-frequency.html) covers frequency and method.
- **New shading.** A tree that grew, a new building, a satellite dish, a stack of pallets or a parked van can all create a hard shadow that did not exist at commissioning. Check the array at several times of day, not just at noon.
- **Tripped breaker or isolator.** A tripped AC breaker or an isolator knocked off during other work produces a total outage. Check the inverter display before anything else.
- **Inverter status.** A red light, a fault code or a blank screen tells you where to look next. Record the code before resetting anything.
- **Visible damage.** Cracked glass, burnt connectors, drooping cable, animal nests, storm debris. Look from the ground with binoculars before going on the roof.

:::warning Stay off the roof for anything electrical
A visual check from the ground is safe. Do not open the inverter, pull DC connectors or probe wiring while the array is illuminated. DC arcs do not self-extinguish, and a module cannot be switched off at the source.
:::

## Compare strings, inverter and battery

If the simple causes are ruled out, move to the electrical comparison. Most inverters report per-string or per-MPPT current and voltage. Compare them under the same irradiance, at the same moment.

- **One string at zero.** Open circuit, blown fuse, disconnected connector or a failed module. Check the fuse first if the combiner has one.
- **One string at half current.** A parallel sub-string is out, or half the string is shaded or faulty. Compare voltages: a large voltage difference suggests a different string length or an open section.
- **All strings low but equal.** Look upstream: soiling, irradiance, inverter clipping, grid limits or a site-wide shading change.
- **Voltage normal, current low.** Often soiling, shading or a bad connection. Voltage normal with current very low on one string points to an open circuit.
- **Voltage low, current normal.** A shorted module or a string with fewer modules than expected.

Then check the inverter's own limits. A unit derating from heat or high grid voltage will cap output without any string fault. The [inverter derating guide](solar-inverter-derating-troubleshooting.html) explains how to tell that pattern apart from a real loss.

Where a battery is installed, add state of charge and charge/discharge limits to the comparison. A battery held at a low charge limit will force export or curtailment, and the array may be producing perfectly while the site appears to underperform. Check whether the inverter is limiting charge current for temperature, tariff or a firmware setting.

## When to escalate

| Symptom | Likely cause | First check |
| --- | --- | --- |
| Zero output, inverter dark | AC breaker, isolator, supply failure | Breaker panel, inverter display |
| One string at zero, others normal | Blown fuse, open connector, broken cable | Combiner fuses, connector condition |
| Gradual loss over months | Soiling, shading growth, degradation, PID | Cleaning test, shade survey, PR trend |
| Output capped at a fixed value | Clipping, export limit, derating | DC/AC ratio, grid voltage, event log |
| R_iso or insulation alarm | Water ingress, cable damage | Stop, isolate, call an electrician |
| Burnt smell or discoloured connector | Loose joint, arc damage | Isolate AC and DC, call a technician |
| Battery not charging from solar | Charge limit, BMS fault, setting | Battery status, inverter charge settings |
| Output fine but bills high | Metering, tariff, load growth | Meter readings, consumption data |

Escalate immediately for anything involving smell, smoke, scorch marks, exposed conductors, water inside equipment or a repeated insulation alarm. Those are not diagnostic puzzles; they are hazards.

For everything else, a technician with a clamp meter, an I-V curve tracer and a thermal camera can confirm in an hour what would take a day of guesswork. If you are unsure whether the problem is safe to investigate, [contact the team](contact.html) with the monitoring data and the timeline, and describe what you have already checked.

## Frequently asked questions

### How much output loss is normal?

Seasonal variation of 30% to 50% between midsummer and midwinter is normal at high latitudes. Day-to-day variation is larger still. Within a month, a well-functioning system should stay within a few percent of its weather-normalised expectation.

### My system dropped 30% overnight. What should I check first?

The inverter display and the AC breaker. A total overnight drop with no weather explanation is usually a trip, an isolator left off, or a communication failure in the monitoring rather than a real production loss.

### Can a dirty array cause a 20% loss?

In dusty or agricultural locations, yes. In a temperate city with regular rain, 2% to 6% is more typical. Clean a test section and compare before scheduling a full wash.

### Should I reset the inverter when output drops?

Only after recording the fault code and checking the obvious external causes. Repeated resets hide the pattern and can mask a fault that needs proper diagnosis. Never reset a unit that shows an insulation, residual current or overtemperature alarm without investigating.

## Bottom line

Work in order: data, weather, physical causes, electrical comparison, escalation. Most drops are explained before the roof is involved, and the ones that are not usually show up as a string imbalance or an inverter limit. Keep the monitoring history, write down what you checked, and hand the electrical work to someone qualified. For the metrics to record along the way, see [what to track in solar monitoring](solar-system-monitoring-metrics.html).
