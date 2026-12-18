---
order: 31
title: "Surge Protection for Solar PV: DC SPD, AC SPD and Earthing"
description: "How to choose and place DC and AC surge protective devices for a solar PV system, including Type 1 and Type 2 SPDs, voltage protection levels and bonding."
keywords: "solar surge protection, dc spd, ac spd, pv spd selection, type 1 type 2 spd, solar lightning protection, surge protective device"
category: Cables & Protection
image: assets/img/img-600x400-1.jpg
image_alt: "DIN-rail surge protective devices and earthing bar inside a PV combiner and distribution enclosure"
image_caption: "A surge protective device protects only when it is correctly rated, close to the equipment and connected to a low-impedance earth."
read_time: 8
quick_answer: "Fit **Type 2 DC SPDs** on the PV side and **Type 2 AC SPDs** on the inverter's AC side in most installations, keeping their connecting leads short and bonding SPD earth to the same equipotential earth as the inverter and array frames. Use **Type 1** devices where a direct lightning strike or overhead line exposure is assessed. Match SPD voltage ratings to the system's maximum DC voltage and check the equipment's impulse withstand."
---

## What the SPD is protecting against

A surge protective device produces a short, low-impedance path to earth when voltage rises above its protection level. In a solar installation it guards the inverter's power electronics, the battery management system in hybrid systems, and connected household equipment. It does not protect against a direct lightning strike to the array; that needs a lightning protection system with air terminations and a proper down-conductor network. An SPD limits the *conducted transient overvoltage* arriving on cables from distant lightning activity, from switching of nearby loads and from grid-side disturbances.

Two routes bring surges to the equipment. On the DC side, a distant lightning strike raises ground potentials and drives currents along the array's long wire loops, and switching of the DC isolator or inverter charging can create high-frequency transients. On the AC side, lightning hits the distribution network and travels into the service panel. Protecting only one side leaves a path for the other. The inverter sits between the two, with a much lower withstand voltage than the big transformer that fed the grid for decades.

## DC SPD selection

A PV DC SPD is rated by its **maximum continuous operating voltage (Ucpv)** matched to the array's maximum open-circuit voltage at the coldest expected cell temperature, its **voltage protection level (Up)** compared with the inverter's maximum DC input surge withstand, its configuration (Y or YN — common-mode and differential-mode paths are not the same), and its **nominal discharge current** and **short-circuit current rating (Iscpv)**. The short-circuit current rating must exceed the array's prospective fault current, so the SPD fails safely if it itself shorts.

Modern modular DIN-rail plug-in SPDs include a remote indication contact or a window that changes colour at end of life. They are fitted inside the combiner box or a separate DC enclosure, close to the inverter or the point where the long array strings enter the building. The leads from the string positive and negative to the SPD should be as short and straight as possible — ideally under 0.5 m — and twisted together or bundled to minimise the loop area. A long, looped connection can add enough inductive voltage to make a 1500 V SPD let through far more than its datasheet protection level.

:::warning Do not confuse Ucpv with the nominal system voltage
A 1000 VDC inverter with a 10-module string at −10°C may see over 500 V open circuit, while a 600 VDC-rated SPD on a large string array may be under-rated. Always calculate the maximum string open-circuit voltage at the site's lowest expected temperature using the module's Voc temperature coefficient before choosing Ucpv. If the array is split across two strings of different length, check the longest string.
:::

Typical SPD placement checklist:

| Location | Device | Key rating to verify | Keep in mind |
| --- | --- | --- | --- |
| DC combiner or inverter DC entry | Type 2 DC SPD | Ucpv above cold-temperature string Voc; Iscpv above array fault current | Short leads, paired conductors, visible status window |
| Inverter AC side or main board | Type 2 AC SPD (Type 1+2 if assessed) | Voltage protection level below inverter withstand; correct pole configuration | Dedicated backup fuse or breaker |
| Signal and monitoring cables | Signal SPD | Line voltage and connector type | Bond to same earth reference as power SPDs |
| Mounting rails and module frames | Equipotential bonding conductor | Corrosion-resistant lugs or listed washers | Single low-impedance path to earth bar |

## AC SPD selection

On the AC side, put an SPD in the inverter AC isolator enclosure or at the main distribution board, as close to the inverter as the circuit route allows. Type 2 devices are the workhorse for residential and commercial inverters; Type 1 devices, often Type 1+2 combined, are chosen where the building has an external lightning protection system or a bare overhead supply and a risk assessment calls for them. The SPD is connected on the load side of the main switch so that it remains protected by the supply's overcurrent device, and it should have a dedicated backup fuse or breaker per the manufacturer's instructions — not just the circuit's normal breaker.

For single-phase inverters expect a 2-pole (L-N, or L-N and N-PE for TT systems) device; for three-phase inverters, a 4-pole device or 3+1 configuration. The voltage protection level must be lower than the inverter's withstand category, with margin for lead inductance. An SPD that is switched off whenever the DC isolator or AC breaker is opened is not protecting anything during the period when the system is most vulnerable — during commissioning and after maintenance — so position it on the supply side of the isolator where permitted, or clearly document the switching state.

## Earthing and equipotential bonding

An SPD's protection level is measured relative to earth. If the array frame, rail, inverter enclosure and distribution board earth are at different potentials during a surge, the SPD lets the transient pass through the connected electronics instead of shunting it safely. Bond metal mounting rails and module frames to the protective earth with corroded-resistant bonding lugs or listed toothed washers and a dedicated bonding conductor, and connect the DC and AC SPD earth bars to the main earthing terminal with a short, low-inductance conductor. Bonding every metal part to a single earth reference is why [earthing and bonding of mounting structures](solar-earthing-bonding-guide.html) matters as much as the SPD itself.

Keep the SPD's earth lead separate from data and communication cables. Where the inverter has an RS485 or Ethernet connection to a router in the house, fit signal-line surge protectors on those cables too; a communication port is a cheap and common point of failure in a storm.

## Inspection and replacement

Check the SPD status windows at every service visit and after any nearby storm or visible lightning activity. A spent SPD usually shows a red or dark indicator, and may trip its backup fuse. De-energise the DC array and AC circuit before touching a plug-in cartridge, because the module behind it can still be live. Replace with the same model or an equivalent with equal or lower Ucpv, equal or lower Up and adequate Iscpv. Do not "upgrade" the backup fuse above the manufacturer's maximum rating.

If the array is on a roof with unobstructed exposure and the local storm density is high, a lightning risk assessment by a qualified engineer may recommend additional measures beyond SPDs. Surge protection is one layer of a coordinated approach that also includes correct cable routing, short loops, low-impedance earthing and separation between power and signal paths.

## Frequently asked questions

### Do I need a DC SPD and an AC SPD?

Yes, in most installations with a string or hybrid inverter. They protect different circuits. A DC SPD limits surges arriving along the array cables; an AC SPD limits surges arriving from the grid. The inverter electronics sit between both, and without either device a transient can enter one side and exit the other through the sensitive components.

### Type 1 or Type 2 SPD for a rooftop PV system?

Type 2 is the baseline for typical rooftop installations without an external lightning protection system. Type 1 is selected where the site has an external lightning protection system or a direct overhead line exposure and the risk assessment shows a need. Many manufacturers offer combined Type 1+2 units. Selection follows the applicable standard and local risk assessment, not guesswork.

### How long should an SPD last?

An SPD has no wear-out mechanism except the surges it absorbs. Under normal conditions it can last the life of the installation. In high-exposure areas, a replaceable cartridge may need renewal after a large event or several years of smaller transients. Inspect the status indicator annually and after storms.

### Can a DC SPD be installed inside a normal plastic enclosure?

Only in an enclosure suitable for the location, with adequate IP rating, UV resistance where outdoors, and sufficient space and heat dissipation for the SPD and its fuse. Many combiner boxes are designed for this. Follow the manufacturer's mounting and clearance instructions; a loose SPD in a damp enclosure becomes a fault source rather than a protection.

## Bottom line

Select DC and AC SPDs against the real maximum system voltages and the equipment's withstand levels, place them close to the inverter or array entry point with short earthing leads, bond all metal parts to a single equipotential earth and inspect the status indicators during routine service. The basic [cable sizing guide](solar-cable-sizing-guide.html) and [string sizing guide](solar-string-sizing-guide.html) cover the circuits these SPDs protect, and the [earthing and bonding guide](solar-earthing-bonding-guide.html) explains the earth system they depend on.
