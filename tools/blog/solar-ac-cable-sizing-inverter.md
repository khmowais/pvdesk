---
order: 34
title: "AC Cable Sizing Between Inverter and Consumer Unit"
description: "How to size the AC cable from a solar inverter to the consumer unit: output current, derating factors, voltage drop limits, protection and a 5 kW worked example."
keywords: "inverter ac cable sizing, solar ac cable size, voltage drop solar inverter, ac cable derating, 5kw inverter cable, solar consumer unit"
category: Cables & Protection
image: img/img-600x400-4.jpg
image_alt: "Single-phase inverter AC output cable terminated in a consumer unit"
image_caption: "The AC cable carries the inverter's full output for years, often through a hot roof space. Derating and voltage drop both decide its size."
read_time: 7
quick_answer: "Size the AC cable from the inverter's **maximum continuous AC output current**, not the array's kWp, then apply ambient and grouping derating and keep voltage drop within about **2% to 3%**. A 5 kW single-phase inverter at 230 V draws roughly **21.7 A**, so a 6 mm² cable on a 32 A device is a common result for a run of 20 m to 30 m."
---

## Start with the inverter's AC current

The inverter datasheet gives a maximum continuous AC output current, and that is the number to design around. It is usually slightly above the simple power divided by voltage, because the inverter can run at its rated output plus a small tolerance, and because the grid voltage may sit below nominal.

For a single-phase inverter:

:::formula
I = P / U
A 5 kW inverter at 230 V: I = 5000 / 230 = 21.7 A
:::

For a three-phase inverter the same calculation divides by the line-to-line voltage and by √3. A 10 kW unit at 400 V gives 10,000 / (1.732 × 400) = 14.4 A per phase, assuming balanced output. Unbalanced single-phase loads downstream do not change the inverter's output current, but they do change the current in the final circuits.

Use the datasheet's maximum output current where it is higher than the calculated value. A 5 kW model may declare 22 A or 23 A maximum, and that is the figure the cable and protective device must carry. Never size this cable from the DC array rating: a 6 kWp array on a 5 kW inverter still only exports 5 kW.

## Current-carrying capacity and derating

A tabulated current rating assumes a reference ambient, a particular installation method and a single circuit. Real installations break all three assumptions. The cable's effective capacity is:

:::formula
Iz = It × Ca × Cg × Ci
It = tabulated capacity, Ca = ambient correction, Cg = grouping correction, Ci = thermal insulation correction
:::

The table below gives indicative ambient factors for thermoplastic (70 °C) insulation. Values differ between wiring standards, so use the table published in the code that applies to your project.

| Ambient temperature | Correction factor (PVC, indicative) | Comment |
| --- | --- | --- |
| 25 °C | 1.03 | Rarely applicable in a roof void |
| 30 °C | 1.00 | Reference ambient for many tables |
| 35 °C | 0.94 | Warm plant room |
| 40 °C | 0.87 | Typical summer roof space |
| 45 °C | 0.79 | Poorly ventilated loft |
| 50 °C | 0.71 | Cable in direct sun or hot ceiling |

Grouping matters when the inverter cable shares a conduit or tray with other circuits. Three loaded circuits bunched together commonly attract a factor near 0.80, and cables buried in thermal insulation can be derated far more severely. If the cable runs through a hot loft and then inside an insulated wall, apply both corrections to the same cable, not just the worst one.

## Voltage drop sets the size more often than current

A cable that is safe can still waste energy and push the inverter offline. Grid-tied inverters monitor grid voltage and trip on overvoltage, so a cable with heavy drop raises the voltage at the inverter terminals on sunny afternoons. Many installers target 1% to 2% on the AC run and accept up to 3% only on long supplies.

:::formula
Single phase: ΔV = 2 × I × L × ρ / A
Three phase: ΔV = √3 × I × L × ρ / A
ρ for copper at operating temperature is about 0.0225 Ω·mm²/m
:::

For a 230 V single-phase circuit at 21.7 A, using ρ = 0.0225 Ω·mm²/m:

| Cable | mV/A/m | 15 m run | 25 m run | 40 m run |
| --- | --- | --- | --- | --- |
| 4 mm² | 11.3 | 3.66 V (1.6%) | 6.10 V (2.7%) | 9.77 V (4.2%) |
| 6 mm² | 7.5 | 2.44 V (1.1%) | 4.07 V (1.8%) | 6.51 V (2.8%) |
| 10 mm² | 4.5 | 1.47 V (0.6%) | 2.44 V (1.1%) | 3.91 V (1.7%) |

The table shows why 4 mm² often fails a 2% target beyond about 20 m, even though it can carry the current comfortably. The cost difference between 4 mm² and 6 mm² is small compared with the callout for nuisance overvoltage trips.

## Worked example: 5 kW single-phase inverter, 25 m run

Take a 5 kW inverter with a declared maximum output of 22 A at 230 V, mounted in a garage, with a 25 m cable route to the consumer unit. The cable runs in conduit on a wall for part of the route, passes through a loft at 40 °C, and shares the conduit with two other circuits.

1. **Design current.** 22 A, from the datasheet.
2. **Continuous factor.** Where the local code treats inverter output as a continuous load, apply 1.25: 22 × 1.25 = 27.5 A. In many IEC-based codes the declared maximum current is used directly with the device rating; check which applies.
3. **Derating.** Assume a 40 °C ambient factor of 0.87 and a grouping factor of 0.80: combined 0.70.
4. **Required tabulated capacity.** 27.5 / 0.70 = 39.3 A. A 6 mm² two-core PVC cable clipped direct is typically tabulated around 46 A, giving 46 × 0.70 = 32.2 A after derating, which covers the 27.5 A design current.
5. **Voltage drop.** 6 mm² over 25 m gives 4.07 V, or 1.8% of 230 V, inside a 2% target.
6. **Protective device.** A 32 A MCB or RCBO, rated above the inverter maximum current and below the derated cable capacity.
7. **Result.** 6 mm² cable, 32 A device, 25 m run. A 4 mm² cable would carry the current but fail the voltage drop target at 2.7%.

If the same inverter sat 45 m from the consumer unit, the 6 mm² drop rises to about 7.3 V (3.2%) and 10 mm² becomes the better choice. Long runs are common when the inverter is placed near the array rather than near the meter.

## Protection, isolation and the three-phase case

The AC protective device protects the cable, not the inverter, and must be selected so that the cable's derated capacity is at least the device rating. The inverter also needs a lockable AC isolator within sight or at the equipment, so a service engineer can work safely. Many manufacturers specify the type of residual current device for the AC circuit; that choice is covered in the [RCD and RCBO selection guide](solar-rcd-rcbo-selection.html).

For three-phase inverters, size each phase conductor for the per-phase current and check neutral current where single-phase loads are supplied through the same cable. A four-core cable with a shared neutral is normal for a three-phase inverter, but the neutral must be sized for the largest unbalanced load, not merely copied from the phase size. Protective earth continuity is mandatory and must be verified at commissioning.

:::warning Do not rely on the inverter's internal protection
An inverter's own overcurrent limit is not a substitute for a correctly rated cable and protective device. If the AC cable is undersized, the inverter can operate normally while the cable overheats in a loft that nobody inspects.
:::

## Frequently asked questions

### Can I use a 4 mm² cable for a 5 kW inverter?

It will usually carry the current, but on a 25 m run it drops about 2.7%, which may cause overvoltage trips at the inverter. Use 6 mm² unless the run is short and the local grid voltage is comfortably low.

### Does the AC cable size change if the inverter is three-phase?

Yes. The current per phase is lower for the same power, so a smaller conductor may meet the current requirement, but voltage drop, neutral loading and the protective device still need checking.

### Should the AC cable be in conduit outdoors?

Use UV-rated cable or conduit with drainage and UV resistance. Conduit that fills with water accelerates insulation ageing, and hot conduit in direct sun needs an ambient derating.

### Can the inverter share an existing final circuit?

Only if that circuit's cable, protective device and load budget can accept the inverter's output, and the local rules allow it. A dedicated circuit from the consumer unit is simpler to protect, isolate and label.

## Bottom line

Take the inverter's maximum AC current, apply the ambient and grouping factors that match the real route, then check voltage drop over the actual distance. For a 5 kW single-phase unit at 230 V, 6 mm² on a 32 A device covers most domestic runs; longer or hotter routes push you to 10 mm². Confirm the result against the [AC and DC cable sizing principles](solar-cable-sizing-guide.html) and the device type your inverter manual requires.
