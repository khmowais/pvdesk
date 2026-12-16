---
order: 35
title: "RCD and RCBO Selection for Solar Inverters and Circuits"
description: "Choosing residual current protection for a solar inverter: Type A versus Type B, DC residual current, ratings, selectivity, nuisance tripping and RCBO trade-offs."
keywords: "solar rcd, type b rcd solar, rcbo solar inverter, rcd nuisance tripping solar, dc residual current, inverter rcd selection"
category: Cables & Protection
image: img/img-600x400-5.jpg
image_alt: "Consumer unit with RCBO protective devices and a labelled solar inverter circuit"
image_caption: "Residual current protection for a PV circuit has to match the inverter's DC fault behaviour, not just the cable size."
read_time: 7
quick_answer: "Most grid-tied inverters need residual current protection that can cope with **DC residual current**. Use a **Type B RCD** unless the inverter's manual confirms an integrated DC detection unit and permits a **Type A** device. Size the rating above the inverter's protective conductor current, check selectivity, and investigate repeated tripping instead of fitting a larger RCD."
---

## Why the inverter AC circuit needs residual current protection

An inverter is a power electronic device connected to both a DC array and the AC supply. Inside it, switching devices, filters and capacitors sit between the DC bus and the AC output. A fault in that section can put current onto the protective conductor, the inverter enclosure or the AC wiring.

Residual current devices (RCDs) detect the imbalance between line and neutral currents and disconnect when that imbalance exceeds their rating. They protect people against shock and reduce the risk of fire from small earth faults that never trip an overcurrent device. A solar inverter circuit is unusual because the fault current can contain a DC component that an ordinary RCD cannot see.

The inverter's own DC insulation monitoring and residual current monitoring are the first line of defence on the array side. The AC RCD is the second line, protecting the AC circuit and the people who touch it. Neither replaces correct earthing and bonding, which is why the [earthing guide](solar-earthing-bonding-guide.html) matters alongside this one.

## Type A, Type B and DC residual current

RCDs are classified by the waveform of residual current they can detect. The difference is not cosmetic: a device that cannot see the fault current will not trip.

| RCD type | Detects | Solar relevance |
| --- | --- | --- |
| Type AC | Sinusoidal alternating residual current only | Not suitable where DC residual current can occur |
| Type A | Alternating and pulsating DC residual current | Acceptable only when the inverter limits smooth DC residual current, usually via an integrated unit |
| Type B | Alternating, pulsating and smooth DC residual current | The safe default for transformerless inverters without integrated DC detection |
| Type F | Type A plus mixed-frequency residual current | Sometimes used for equipment with frequency converters, not a substitute for Type B on PV |

A transformerless inverter can, under an internal fault, produce a smooth DC residual current. That DC component can saturate the magnetic core of a Type AC or Type A RCD, effectively blinding it to a real fault. Type B devices use a different sensing principle and remain functional with smooth DC present.

Many modern transformerless inverters include a residual current monitoring unit that detects DC and AC residual current and disconnects the inverter before the external RCD is affected. When the manual states that the unit is present and that a Type A RCD is acceptable, follow that instruction. When the manual is silent, or the inverter is an older or transformer-based model, use Type B. Do not guess from the price of the unit.

:::warning A Type AC RCD is the wrong default for PV
If the inverter can inject smooth DC residual current and the upstream device is Type AC, the device may fail to trip on a genuine earth fault. Check the inverter manual and the local wiring rules before accepting an existing Type AC device on a new inverter circuit.
:::

## Ratings, selectivity and nuisance tripping

The RCD rating has two jobs: it must be above the normal protective conductor current, and it must trip before a fault becomes dangerous. Inverter datasheets usually state a maximum protective conductor current, often a few milliamps but sometimes higher for large units. Cable capacitance to earth, especially on long AC runs in damp conditions, adds to that current.

:::formula
IΔn ≥ 3 × (inverter PE current + cable leakage)
The factor of 3 keeps normal leakage well below the trip threshold and reduces nuisance tripping.
:::

For a single inverter declared at 3 mA protective conductor current, a 30 mA RCD has enough headroom in dry conditions. In wet weather, or with several inverters on one device, the sum can approach the threshold and cause unexplained trips. Splitting circuits across separate RCDs is usually better than fitting one large device.

Rating choice also depends on the protective measure:

- **30 mA** is used for additional protection of socket outlets and final circuits that people plug into, and for locations where the local rules demand it.
- **100 mA or 300 mA** is common for fixed equipment where the aim is fire protection and earth fault disconnection, provided the earth fault loop impedance and disconnection time are met by the overcurrent device as well.
- **Selective (time-delayed)** devices are used upstream of downstream RCDs so that a fault trips only the final circuit. A current ratio of about 3:1 and a deliberate time delay are typical.

If an RCD trips repeatedly, do not simply fit a larger one. Measure the protective conductor current with a suitable clamp meter, check the array's insulation resistance, look for water in connectors and junction boxes, and confirm the inverter's leakage declaration. A rising leakage current is often an early warning of DC insulation failure, which is exactly the fault the protection exists to catch.

## RCBO or RCD plus MCB

Both arrangements can be compliant. The choice is about space, discrimination and maintenance.

| Arrangement | Advantages | Trade-offs |
| --- | --- | --- |
| RCBO (combined device) | One module per circuit, fault trips only that circuit, simpler labelling | Higher cost per way, larger device, replacement is a single unit |
| RCD plus MCB | Cheaper for multiple circuits, easy to see which function tripped | A single earth fault trips every circuit on the RCD, harder to diagnose |
| Shared RCD with several MCBs | Compact and inexpensive | Nuisance trips take out unrelated loads, selectivity is poor |

For a solar inverter, a dedicated RCBO is often the cleanest solution: the PV circuit has its own isolation, its own earth fault protection and its own label. Where a Type B device is required and the consumer unit has no space, a small separate enclosure next to the board is a practical alternative.

The device must also be rated for the fault level at its position and for the supply arrangement. A PV inverter is a second source of supply, so the installation needs a clear isolation procedure covering both AC and DC, and a warning label at the origin of the installation.

## Testing, labelling and handover

Commissioning should include more than pressing the test button.

1. **Visual check.** Confirm the device type, rating, rated residual current and time delay match the design, and that the inverter circuit is identified.
2. **Instrument test.** Use an RCD tester appropriate to the device type. Type B devices need a tester with a DC test function; a Type A tester will not prove correct operation.
3. **Record results.** Note the trip time at the rated residual current and at a higher test current, plus the test date and instrument serial number.
4. **Label.** Mark the consumer unit with a notice that the installation has a PV supply and that both AC and DC must be isolated before work. Label the inverter isolator and the RCD.
5. **Explain to the owner.** Show them the test button and explain that a tripped RCD should be investigated, not repeatedly reset.

Re-test at the intervals required locally, and after any inverter replacement, array extension or consumer unit modification. A Type B RCD that has never been tested with a DC-capable instrument is an assumption, not a verified protective measure.

## Frequently asked questions

### Do all solar inverters need a Type B RCD?

No. Many modern transformerless inverters include DC residual current detection and are declared suitable for Type A protection. The requirement depends on the specific model, so read the manual and follow the local wiring rules.

### Why does my solar RCD trip only in wet weather?

Moisture lowers the insulation resistance of the array and its connectors, increasing leakage current. Water ingress into a junction box, a damaged cable or a failing connector can push leakage above the RCD threshold. Find and repair the fault rather than increasing the rating.

### Can I share one RCD between the inverter and other circuits?

You can, but a fault on either circuit will trip both. A dedicated RCBO gives clearer fault finding and keeps the PV circuit independent, which is worth the small extra cost.

### Does a Type B RCD replace array insulation monitoring?

No. It protects the AC side against residual current, including smooth DC. Array insulation monitoring and DC fault detection remain the inverter's job, and DC switch-disconnectors are still needed for isolation.

## Bottom line

Match the RCD type to the inverter's DC fault behaviour, keep the rating above the real leakage current, and prefer a dedicated RCBO for the PV circuit. Test Type B devices with a DC-capable instrument, label the dual supply clearly, and treat repeated tripping as a fault to find. Once the protection is right, confirm the cable behind it is sized correctly with the [AC cable sizing guide](solar-ac-cable-sizing-inverter.html) and the general [cable sizing principles](solar-cable-sizing-guide.html).
