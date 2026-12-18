---
order: 23
title: "Hybrid Inverter Battery Sizing: Backup Loads and Surge"
description: "Size a hybrid inverter battery from backup loads, motor surge, battery voltage and BMS limits, with a worked essential-loads example and expansion advice."
keywords: "hybrid inverter battery sizing, backup battery sizing, inverter surge power, hybrid inverter backup loads, battery BMS communication, battery backup capacity"
category: Batteries & Storage
image: assets/img/img-600x400-5.jpg
image_alt: "Hybrid solar inverter with a battery connected on the DC side and backup loads on the AC side"
image_caption: "A hybrid inverter's battery must cover both the daily energy of the backup loads and their peak and surge current."
read_time: 7
quick_answer: "Size the battery for **both energy and power**. Add the daily kWh of the essential loads, apply days of autonomy, depth of discharge and efficiency, then check that the battery's continuous and surge current can feed the inverter at its lowest operating voltage. A bank sized only from kWh will trip on a well pump or air-conditioner start; a bank sized only for surge wastes money."
---

## How a hybrid inverter uses the battery

A hybrid inverter is DC-coupled. The PV array feeds an MPPT charge controller that shares an internal DC bus with the battery and the inverter stage. The inverter sends power to the main AC panel and to a separate backup output for essential loads. When the grid fails, an internal transfer relay disconnects the backup output from the grid and the inverter continues running from the battery.

That arrangement has two consequences for sizing. First, the battery sits on the DC bus, so its voltage and communication protocol must match the inverter's approved battery list. Second, the backup output has a hard power limit, and every load on it must be served continuously or sequentially without exceeding it.

Transfer time matters too. Most hybrid inverters quote a backup switchover of roughly 10 to 20 ms, which keeps lights and routers running but is not guaranteed to hold up a desktop computer or older electronics. Some units offer an online "UPS" mode for a small sub-panel; whole-home backup usually needs a moment of thought about what restarts on its own after an outage. Generator changeover, by contrast, takes seconds and uses a different input.

## Continuous power: inverter rating versus battery current

Start with the inverter's continuous backup rating, then work backwards to DC current:

:::formula
I_battery = P_ac ÷ (η_inverter × V_battery,min)
I_battery = P_ac ÷ (0.94 × lowest working battery voltage)
:::

A 5 kW inverter on a 48 V battery draws about 5,000 ÷ (0.94 × 48) ≈ **111 A**. At low state of charge, when a 48 V pack approaches 46 V, the same load needs about **116 A**. The battery's continuous discharge rating and its BMS must allow that current, plus a margin. A 100 Ah LFP pack limited to 0.5C delivers only 50 A, roughly 2.3 kW, so a 5 kW inverter would clip to half its rating.

High-voltage hybrid batteries, typically 80 to 600 V, draw much less current for the same power and suit larger single-phase and three-phase installations. The trade-off is that high-voltage batteries are usually model-specific and more expensive to expand. Low-voltage 48 V systems are modular and widely available, but cable sizes and currents grow quickly.

## Surge loads: motors, pumps and starting current

Motors draw several times their running current for a fraction of a second to a few seconds while the rotor accelerates. Inverter compressors behave similarly. The table gives typical starting multipliers; verify the actual figures on the appliance nameplate or datasheet.

| Load | Typical running power | Starting multiplier | Start duration | Example surge |
| --- | --- | --- | --- | --- |
| Refrigerator or freezer | 100 to 250 W | 3 to 5 times | 0.2 to 0.5 s | 600 W |
| Well or borehole pump | 500 to 1,500 W | 3 to 5 times | 0.5 to 2 s | 3,000 W |
| Air conditioner | 800 to 2,500 W | 2 to 3 times | 0.3 to 1 s | 3,600 W |
| Washing machine | 300 to 600 W | about 2 times | 0.2 to 0.5 s | 1,000 W |
| Lighting and electronics | as rated | 1 times | none | as rated |

Two loads starting together can exceed the inverter's surge rating even when each alone is fine. Practical fixes are staggered starts, soft starters or variable-speed drives on large pumps, and keeping the largest motor off the backup output. Check the inverter's surge rating together with its duration, not just the headline number.

## Battery voltage, BMS communication and capacity limits

The battery must match the inverter in three ways:

1. **Voltage window.** A 48 V inverter expects a 48 V nominal battery, not a 51.2 V or 24 V pack outside its setting range. A high-voltage inverter needs its listed high-voltage battery.
2. **Communication.** Most modern hybrid inverters use CAN or RS485 to read the BMS state of charge, charge and discharge current limits, voltage limits and alarms. Closed-loop communication is more accurate than open-loop voltage settings and is usually required for warranty coverage.
3. **Current capability.** Check both continuous and short-duration discharge ratings against the inverter's maximum input current.

There are also capacity limits at both ends. A small battery can trip offline when a large array charges it quickly: a 6 kWp array on a 48 V system can push well over 100 A, so a 5 kWh battery at 0.5C would accept only about 2.5 kW and the inverter would throttle PV production. A rough rule is to keep the charge power below the battery's allowed charge C-rate at the highest expected array output. At the other end, manufacturers cap the number of parallel packs, and the inverter's maximum charge current limits how fast a large bank can recharge from grid or PV.

Expanding later is straightforward if planned up front: leave room in the enclosure, choose a battery family that allows additional parallel modules, and confirm the inverter allows more than one pack. New modules must be the same model and chemistry, connected with equal-length cables to a common busbar. Adding a different brand or a larger capacity module to an existing bank is rarely supported.

## Worked example: essential loads and surge

A single-phase home wants these loads on the backup output:

| Load | Running power | Hours or equivalent per day | Daily energy | Surge |
| --- | --- | --- | --- | --- |
| Refrigerator-freezer | 150 W | 8 h compressor duty | 1.20 kWh | 600 W |
| LED lighting | 60 W | 5 h | 0.30 kWh | 60 W |
| Router and charging | 25 W | 24 h | 0.60 kWh | 25 W |
| Well pump | 750 W | 1.5 h | 1.13 kWh | 3,000 W |
| Washing machine (cold) | 500 W | 0.4 h | 0.20 kWh | 1,000 W |
| Sump pump | 400 W | 0.2 h | 0.08 kWh | 1,600 W |
| **Total** | | | **3.51 kWh/day** | **4,000 W combined** |

The worst case is the well pump starting while the fridge, lights and router are running: about 700 W of background load plus a 3,000 W start, or roughly **3.7 kW** for under a second.

Energy sizing for one day of autonomy at 90% depth of discharge and an 88% combined battery and inverter efficiency gives 3.51 ÷ (0.90 × 0.88) ≈ **4.4 kWh** nominal. That points to a 5 kWh battery, which is too small on power: a typical 100 Ah 48 V module cannot supply 111 A continuously.

Choose a 5 kW hybrid inverter with a 7.5 kW surge rating for 10 seconds, and a 48 V 200 Ah (10.24 kWh) LFP battery rated 150 A continuous and 200 A for 10 seconds. Continuous current at 5 kW is about 111 A, and the worst surge of 3.7 kW needs roughly 82 A, both inside the battery's ratings. The bank then delivers about 10.24 × 0.90 × 0.88 ≈ **8.1 kWh** to the loads, or roughly **2.3 days** of critical use. Energy sizing alone would have undersized the battery; power and current decided it.

## Frequently asked questions

### How long will a 10 kWh battery run a house in a blackout?

With 9 kWh usable and backup loads averaging about 3.5 kWh per day, roughly two and a half days. A whole home averaging 15 kWh per day would last around 14 hours. The answer depends on the load list, not the battery label alone.

### Does the battery have to match the inverter brand?

Not always, but it must be on the inverter's approved battery list or use a supported communication protocol. Unlisted batteries can sometimes run in open-loop voltage mode, with less accurate state of charge and possible warranty exclusions.

### Why does my backup output trip when a pump starts?

Either the inverter's surge rating is too low for the motor's locked-rotor current, or the battery's BMS current limit is lower than the inverter's maximum draw. Check the pump's starting current, the inverter surge rating and duration, and the BMS discharge limit.

### Can I add a second battery later?

Yes, if the manufacturer supports parallel expansion and the inverter's battery count and charge current limits allow it. Add the same model, bring both packs to similar state of charge before connecting, and use equal-length cables. Mixing chemistries, voltages or aged and new modules is not recommended.

## Bottom line

Size a hybrid battery in two passes: energy for the critical loads and autonomy, then power for continuous current and motor starts at the lowest battery voltage. Confirm that the pack's BMS communication is supported and that its charge acceptance can absorb the array's output without throttling. Use the [load calculator](load-calculator.html) to build the essential load list and the [battery calculator](battery-calculator.html) to check usable kWh, then verify the current figures against the inverter and battery datasheets.
