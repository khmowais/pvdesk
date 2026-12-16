---
order: 26
title: "Temperature Effects on Solar Batteries and Derating"
description: "How temperature changes solar battery capacity, power and service life, with indicative derating figures for lead-acid, LFP and NMC and a worked cold-weather example."
keywords: "battery temperature derating, solar battery cold weather, battery capacity temperature, lead-acid life temperature, LFP cold charging, battery thermal management"
category: Batteries & Storage
image: img/img-600x400-2.jpg
image_alt: "Insulated battery enclosure protecting a solar battery bank from heat and cold"
image_caption: "Temperature affects usable capacity, charge acceptance and service life; a ventilated insulated enclosure evens out all three."
read_time: 7
quick_answer: "Battery capacity, charge acceptance and life all depend on temperature. **Lead-acid loses capacity fastest in the cold and ages fastest in the heat**; LFP keeps more capacity below freezing but normally cannot be charged below 0°C. Derate capacity to about **85% at 0°C** for LFP and **80% at 0°C** for flooded lead-acid, and keep the bank near 15 to 25°C where practical."
---

## Why battery ratings assume 25°C

Datasheets quote capacity and cycle life at a standard temperature, usually 25°C. Those figures are a reference point, not what the battery delivers in a cold garage or a sun-baked shed. Electrolyte conductivity, ion mobility and reaction rates all slow down with falling temperature, so less energy is available within the cut-off voltage. High temperature speeds up the chemical side reactions that age a cell, even when it is sitting idle.

The two effects pull in opposite directions. Cold reduces usable capacity and can block charging, while heat shortens life. A battery that lives at 40°C may deliver full capacity when new but lose half its service life; a battery at −5°C may last longer yet deliver a fifth less energy each cycle.

## Capacity and power at different temperatures

The table gives indicative discharge capacity as a share of the 25°C rating at a moderate discharge rate of about 0.2C to 0.5C. It is a planning guide only; low C-rate discharge holds up better, high-rate discharge falls away faster, and each manufacturer's curve differs.

| Chemistry | −10°C | 0°C | 25°C | 40°C | Charging below 0°C |
| --- | --- | --- | --- | --- | --- |
| Flooded lead-acid | 65 to 75% | 80 to 85% | 100% | 100 to 105% | Possible with temperature compensation; check limits |
| AGM or gel lead-acid | 70 to 80% | 82 to 88% | 100% | 100 to 105% | Reduced acceptance; check limits |
| LFP (LiFePO4) | 75 to 85% | 85 to 90% | 100% | 100% | Normally blocked by the BMS |
| NMC lithium | 85 to 90% | 90 to 95% | 100% | 100% | Restricted; check datasheet |

Above 25°C the capacity does not rise much for lithium, and the apparent gain for lead-acid comes with faster ageing. Power also falls in the cold: internal resistance rises, so a battery that comfortably supplies a 5 kW inverter at 25°C may hit its voltage cut-off under the same load at −10°C. That matters for backup systems that expect a motor start on a winter night.

## Life versus temperature

For lead-acid batteries, a long-standing rule of thumb is that **service life halves for every 8 to 10°C above 25°C**. A battery rated for 10 years at 25°C might last about 5 years at 35°C and only 2.5 years at 45°C. The relationship comes from the Arrhenius equation, which describes how reaction rates rise with temperature, and it is approximate rather than exact.

:::formula
Life(T) ≈ Life(25°C) ÷ 2^((T − 25) ÷ 10)
Example: 10 years at 25°C → about 5 years at 35°C
:::

LFP and NMC are less temperature-sensitive than lead-acid but still age faster in heat. Calendar ageing roughly doubles for each 10°C rise in many laboratory datasets, and sustained operation above about 40 to 45°C accelerates capacity fade and increases the risk of BMS derating. Below 25°C, life may lengthen, but capacity and charge acceptance fall. Cold also brings a specific risk for LFP: charging below 0°C can plate metallic lithium on the anode, which permanently reduces capacity and can create internal short circuits.

## Placement, ventilation and thermal management

Where and how you install the battery often matters more than the chemistry:

- **Avoid direct sun and hot roof spaces.** A shed or garage that reaches 45°C in summer is a poor battery location unless it is insulated and ventilated.
- **Use thermal mass and insulation.** An insulated cabinet or earth-sheltered battery room smooths daily temperature swings. Insulation alone does not remove heat, so provide ventilation or a controlled heat source.
- **Ventilate for safety, not just cooling.** Flooded lead-acid batteries release hydrogen during charging and must be vented to the outside. LFP packs can vent flammable gases in a fault, so do not seal them in a gas-tight box.
- **Heat only when needed.** A thermostat-controlled heating pad or cabinet heater keeps an LFP bank above 0°C so charging can proceed. A 50 W heater running 10 hours a day uses 0.5 kWh, which must be counted in an off-grid energy budget.
- **Rely on the BMS.** Most lithium batteries block charging below 0°C and reduce current above a high-temperature threshold. Do not bypass these protections; they exist to prevent damage.
- **Keep lead-acid charged in the cold.** A discharged lead-acid battery can freeze and crack its case, while a fully charged one tolerates much lower temperatures.

## Worked example: sizing for a cold battery room

A remote cabin has a 15 kWh nominal LFP bank in an unheated battery room that sits at 0°C through winter. Depth of discharge is set to 90%, and the combined battery-to-load efficiency is about 92% (inverter plus discharge losses). What does the bank deliver at 0°C?

:::formula
Usable AC energy = Nominal kWh × DoD × f_temperature × η
At 0°C: 15 × 0.90 × 0.85 × 0.92 = 10.6 kWh
At 25°C: 15 × 0.90 × 1.00 × 0.92 = 12.4 kWh
:::

The cold costs roughly **1.9 kWh**, or about 15% of the available energy. To guarantee 10 kWh on a 0°C night, the nominal bank would need to be 10 ÷ (0.90 × 0.85 × 0.92) ≈ **14.2 kWh**, which still rounds to a 15 kWh product. If the load peaks at 5 kW, also check the battery's cold discharge current, since voltage sag at 0°C can trip the inverter before the energy is used.

For a lead-acid bank at 0°C, the derating is larger and the practical depth of discharge is lower, so the same 10 kWh might require over 30 kWh of nominal capacity if the battery is cycled deeply in winter. That is one reason LFP has become common in cold off-grid installations.

## Frequently asked questions

### Can a solar battery be too cold to charge?

Yes. LFP batteries are normally charged only above 0°C, and some manufacturers set a higher limit. Charging cold LFP can plate lithium and cause permanent damage. Heating the battery or the enclosure is the usual solution; NMC cells have their own low-temperature charging limits.

### Does a hot battery lose capacity permanently?

High temperature mainly accelerates ageing, so capacity and power fade earlier than they would at 25°C. Short-term capacity is not lost at the moment the battery gets hot, but repeated or sustained heat above the manufacturer's limit shortens the useful life significantly.

### At what temperature should a home battery be installed?

Aim for a space that stays between about 10°C and 30°C for most of the year, with ventilation and no direct sun. In practice this means an insulated garage or utility room rather than an unventilated shed or loft.

### Is it worth heating a battery enclosure?

If winter temperatures regularly fall below 0°C and the battery must charge every day, heating can pay for itself by keeping the bank usable and avoiding charge blockages. In milder climates, insulation alone is often enough.

## Bottom line

Temperature derating is not a rounding error: cold can remove 10 to 20% of usable capacity and block LFP charging, while sustained heat can halve battery life. Size the bank with a temperature factor from the datasheet for the location, then improve the installation with insulation, shading and ventilation. Use the [battery bank sizing guide](battery-bank-sizing-guide.html) for the full calculation and the [LFP vs NMC comparison](lfp-vs-nmc-solar-battery.html) to weigh chemistry against your climate.
