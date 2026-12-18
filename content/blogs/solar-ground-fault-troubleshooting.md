---
order: 48
title: "Solar Array Ground Fault and Insulation Fault Finding"
description: "Insulation faults trip solar inverters and are easy to misdiagnose. Find the damaged string safely with isolation, Riso testing and a logical split."
keywords: "solar ground fault, pv insulation resistance, riso fault inverter, solar dc earth fault, megger test solar, solar cable damage"
category: Maintenance & Troubleshooting
image: assets/img/img-600x400-6.jpg
image_alt: "Technician testing solar string insulation resistance with the inverter isolated"
image_caption: "An insulation fault is a path to earth. Finding it means splitting the array until the faulty section is isolated."
read_time: 8
quick_answer: "A ground or insulation fault means DC current has found a path to earth through damaged cable, water or a failed component. The inverter reports it as a low R_iso value or a residual current trip. Only a qualified electrician should test it: the array stays live in daylight and a DC fault can arc."
---

## What an insulation fault is

Every PV array has an insulation system: the cable jacket, module backsheet, junction box potting, connector seals and the frame. In a healthy array, the resistance between the live DC conductors and earth is very high, typically tens or hundreds of megohms. An insulation fault is a reduction in that resistance, which lets a small current leak to earth.

The current may be microamps, or it may be amps if a conductor is touching the frame or a wet junction box. Either way, the fault compromises the safety of the installation and often trips the inverter before it becomes dangerous.

Two different measurements get confused:

- **Insulation resistance (R_iso)** is a passive measurement of the leakage path, expressed in MΩ. Inverters measure it at startup and periodically during operation.
- **Residual current** is the operating current imbalance between the positive and negative conductors, measured in mA. A residual current device or the inverter's own monitoring trips on it.

A fault can be a hard short to earth, a soft moisture path that appears only in rain, or an intermittent connection that shows up when the array warms up and expands.

## How the inverter detects it

Before connecting to the grid, most inverters run an insulation test: they apply a voltage between the array and earth and measure the resulting current. If the calculated resistance is below the configured threshold, the inverter refuses to start and displays an R_iso fault.

Thresholds vary by model and grid code. A common commissioning criterion for arrays up to 1,000 V is at least 1 MΩ, and many inverters alarm below a figure in that region. Treat the manufacturer's value as the reference and the standard for your jurisdiction as the requirement.

:::formula
R_iso = V_test ÷ I_leak
Example: 500 V test voltage ÷ 250 µA leakage = 2 MΩ
:::

A reading that is low but not zero usually means moisture or partial damage. A reading close to zero means a solid connection between a live conductor and earth, which needs immediate isolation.

:::warning DC faults do not self-clear
A PV array cannot be switched off while it is illuminated. There is no safe way to "just have a look" at a suspected DC fault without isolating and proving dead. Work on the DC side only with a qualified electrician using DC-rated test equipment and arc-rated protective clothing.
:::

## Common causes

| Cause | Typical sign | Where to look |
| --- | --- | --- |
| Water in a junction box or connector | Fault appears after rain, clears when dry | Connector pairs, module junction boxes |
| Rodent damage | Chewed insulation, fault on one string | Cable runs near ground, under arrays, in loft spaces |
| Pinched or abraded cable | Fault after installation or roof work | Cable clips, roof edges, metal penetrations |
| Damaged backsheet | Cracked or burnt patch, low R_iso | Module rear, especially near frames |
| Failed connector | Discoloured or melted housing | MC4 pairs, combiner box entries |
| Damaged module glass | Crack with water ingress | Impact points, hail damage |
| Moisture in the inverter DC compartment | Fault in humid weather | Glands, cable entries, breathers |
| Cable UV degradation | Brittle jacket, cracks near supports | Exposed runs without conduit |

The pattern in time is as useful as the location. A fault that appears only during rain points to water ingress. One that appears in the early morning points to condensation. One that follows a storm points to mechanical damage. One that appears after a roof repair points to a screw or a clamp.

## Safe isolation before any testing

The sequence matters more than the instrument.

1. **Notify and secure the area.** Keep others away from the array and the inverter.
2. **Shut down in the correct order.** Usually the inverter is switched off at the AC isolator first, then the DC isolator, following the manufacturer's procedure.
3. **Wait for the discharge time.** Inverter capacitors hold charge after shutdown; the manual states how long.
4. **Isolate each string.** Open the DC isolators or disconnect the string connectors at the combiner, using insulated tools and DC-rated equipment.
5. **Prove dead.** Measure between positive and negative, positive and earth, negative and earth with a tester rated for the system voltage. Confirm the tester works before and after.
6. **Lock off and tag.** Treat the array as live at all times when modules are illuminated, even with isolators open.

Only after isolation should anyone test insulation resistance. A megger applies a high voltage to the circuit, so the inverter, monitoring hardware and any surge protection must be disconnected first. Test voltage selection follows the system rating and the applicable standard: 250 V, 500 V or 1,000 V DC are common, and the test voltage must never exceed the rating of the components being tested.

## Locating the faulty string and repairing it

Divide and conquer. With all strings isolated, test each string's insulation resistance at the combiner. The faulty string will read far lower than the rest. If the array has only one string, test sections of it by disconnecting module connectors, working from the middle outward.

Then inspect the suspect string physically:

- Look for water staining, corrosion or discolouration at every connector.
- Check cable runs for rodent damage, abrasion against metal, and sharp bends at clips.
- Look at the rear of each module for backsheet damage, burnt spots or delamination.
- Check that connectors are the same brand and type, fully mated, and not carrying water.

A fault that clears after a dry spell is a moisture fault. Drying is not a repair: find the entry point and reseal or replace the component. Re-crimp or replace damaged connectors rather than taping them, and replace cable sections that have lost jacket integrity.

After repair, repeat the insulation test on the whole array and record the value. Then compare it at the next service. A downward trend over a year is a warning, even if the value is still above the threshold.

## Preventing repeat faults

Most repeat faults come from the original installation rather than wear. Cable supported only by zip ties on a sharp roof edge will fail again. Connectors crimped with the wrong tool will corrode again. A junction box that collects water needs a drip loop, not a fresh gasket alone.

Use double-insulated, UV-rated DC cable, support it at regular intervals, and keep it out of standing water. Fit rodent mesh at entry points. Route cable so it does not rest on the roof surface where debris and water collect. Follow the [cable sizing guide](solar-cable-sizing-guide.html) for current capacity and the [connector safety guide](solar-mc4-connector-safety.html) for mating and crimping practice.

Keep an insulation resistance record from commissioning onward. A baseline of 200 MΩ falling to 5 MΩ over three years tells you something is degrading long before the inverter trips.

## Frequently asked questions

### Can I reset the inverter and keep running with an R_iso fault?

No. The inverter is reporting a real leakage path. Resetting may restore production briefly, but the fault remains and can worsen into a shock or fire risk. Isolate the array and have it tested.

### Why does the fault only appear when it rains?

Water is reaching a live part. The usual culprits are a connector that is not fully mated, a cracked junction box, or cable with damaged insulation sitting in a puddle. Dry weather hides the fault without fixing it.

### How is a ground fault different from a residual current trip?

A ground fault is the physical leakage path. A residual current trip is the protection device responding to it. The inverter may report either an R_iso value, a residual current fault, or both, depending on the model and the size of the leakage.

### Is a low insulation reading always a fault?

Not always. Very humid conditions, long cable runs and some inverter measurement methods produce lower readings than a dry laboratory test. Compare against the commissioning value and the manufacturer's threshold, and look for a trend rather than a single number.

## Bottom line

A ground fault is a leakage path to earth, and the safe way to find it is to isolate, prove dead, then split the array until the faulty section is isolated. Water ingress, rodent damage and damaged connectors account for most cases. Fix the cause rather than drying the symptom, and keep insulation resistance readings in the service record so the next fault is easier to place.
