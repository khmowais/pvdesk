---
order: 32
title: "Earthing and Bonding of Solar Mounting Structures"
description: "How protective earthing and equipotential bonding work on solar mounting structures: hardware, conductor sizing, earth resistance, lightning separation and testing."
keywords: "solar earthing, solar bonding, equipotential bonding pv, solar mounting earthing, pv grounding, bonding jumper solar"
category: Cables & Protection
image: img/img-600x400-2.jpg
image_alt: "Galvanised solar mounting rails with a copper bonding conductor and earthing lugs"
image_caption: "Bonding conductors connect rails, module frames and enclosures so every metal part sits at the same potential."
read_time: 7
quick_answer: "Bond every metal solar rail, module frame and enclosure to the protective earth with a **listed, low-resistance connection**, using toothed washers or bolted lugs rated for the metals involved. Keep the bonding path continuous to the main earthing terminal, size the conductor from the DC cable and local code, and test continuity before commissioning."
---

## Functional earthing and protective bonding compared

Three separate jobs get bundled under the word "earthing", and mixing them up causes real mistakes on a PV installation.

- **Functional earthing** is a connection the equipment needs in order to work: the reference point for an inverter's EMC filter, or a transformer centre tap. It can carry small currents during normal operation.
- **Protective earthing** is the fault-current path. When an insulation failure connects a live part to metal, this conductor brings the fault back to the source so an overcurrent device or RCD disconnects quickly.
- **Equipotential bonding** joins exposed metalwork that is not meant to carry current, such as rails, module frames, enclosures and trays, so that all of it sits at the same potential.

On a grid-tied system with a transformerless inverter, the DC array is galvanically isolated from the AC side by design. The rails therefore do not need a functional earth to clear array faults; that job is handled by insulation monitoring or by the inverter's residual current detection. What the rails and frames do need is a reliable bond to protective earth, so that a damaged DC cable touching the rail or a surge induced on the metalwork cannot lift the structure above earth potential. Some inverter manuals and some local wiring rules prohibit functional earthing of one array polarity on transformerless inverters, so follow the datasheet and the rules for the site.

## Why rails, frames and enclosures must be bonded

A rooftop array is a large, exposed, touched metal surface. Consider the realistic ways it could become live:

- A string cable chafes against a rail edge and the insulation fails.
- A connector or junction box comes loose and a conductor touches the module frame.
- An inverter, optimiser or other roof-mounted device develops an internal fault to its enclosure.
- A nearby lightning strike couples a voltage spike onto the rail or the cabling.

Without bonding, the fault current has nowhere useful to go. The metalwork sits at a dangerous potential, waiting for a person or a fault to complete the circuit. With a continuous bond, the fault current flows back to the source and the protective device clears the fault. Bonding also holds aluminium frames, galvanised rails and steel roof parts at a common potential, which limits small stray galvanic currents that speed up corrosion at contacts in damp air.

Connect every part of the array that could become live: rails, any splice bars rated as bonding components, module frames, the inverter and DC isolator enclosures, cable trays and the supporting structure. Where rails are anodised or painted, the connection has to bite through the coating to bare metal.

## Hardware, conductor sizes and connection methods

Use hardware that is listed or approved for the purpose. The table below summarises common acceptable methods and the traps to avoid.

| Connection point | Typical listed method | Notes |
| --- | --- | --- |
| Module frame | Bolt-on earthing lug in a manufacturer-marked hole, or listed toothed washer under a clamp bolt | Follow the module installation manual for hole location and torque |
| Rail to rail | Bonding splice bar supplied with the rail system, or a jumper across the joint | A mechanical splice is not a bonding path unless the rail maker states it is |
| Conductor to rail | Lay-in lug rated for aluminium | Use tinned copper in damp or coastal air |
| Enclosure to earth | Earth stud or earth bar with a ring terminal | Fit a toothed washer on painted enclosures so bare metal makes contact |
| Aluminium to copper | Lug or connector rated for aluminium, or a bimetallic connector | Direct copper-to-aluminium contact corrodes in moist air |

Self-tapping screws into thin aluminium, a star washer used with no listed terminal, and clamping a copper wire under a rail foot are common short cuts that pass a casual look and fail a proper inspection. Where copper conductors meet aluminium rails, protect the joint with a compound or connector designed for the pair. The wider topic of rail selection and joint design is covered in the [mounting structures guide](solar-mounting-structures-guide.html).

Bonding conductor size is chosen from the DC conductors it protects and from the local code. The figures below are a common starting logic, not a substitute for the wiring rules that apply to your project.

| DC string conductor | Typical bonding conductor | Comment |
| --- | --- | --- |
| 4 mm² | 4 mm² to 6 mm² | Some codes set a minimum cross-section for exposed array bonding |
| 6 mm² | 6 mm² | Bonding path must also survive mechanical damage and wind vibration |
| 10 mm² | 10 mm² | Larger strings or long runs often justify one step up |
| 16 mm² | 16 mm² | Keep the main earthing conductor to the supply sized by the electrical designer |

## Earth resistance, transformerless inverters and lightning separation

Earth resistance is the resistance between the earth electrode and the mass of earth. It is a different quantity from bonding continuity. A poor electrode can leave rails safely bonded to each other while the whole array rises in potential during a surge. Many utilities and codes specify a maximum electrode resistance for the installation, and some accept an RCD-based protective measure instead. Measure it with a fall-of-potential tester in dry conditions and record the result; a single rod in rocky or sandy soil may need extending, parallel rods or a concrete-encased electrode.

For a transformerless inverter, do not create a functional earth on the DC array unless the manual requires it. Instead, confirm that the inverter's insulation monitoring or residual current monitoring is enabled, and that the AC protective device is the type the manufacturer asks for. Where a building has a lightning protection system, the array bonding and the lightning equipotential bar must be coordinated. The separation distance between them that avoids a dangerous spark is assessed as:

:::formula
s = (ki × kc / km) × l
s = separation distance in metres, l = length along the down or bonding conductor to the nearest bonding point. ki (current sharing) is 0.5 to 1.0, kc (geometry) is 0.25 to 1.0 and km (material) is 1 for air or 0.5 for solid material.
:::

If that distance cannot be achieved, bond the two systems together at the equipotential bar and let the lightning protection designer confirm the arrangement. Separately, surge protective devices at the DC and AC sides limit what reaches the equipment; see the [surge protection guide](solar-surge-protection-guide.html).

## Inspection and testing

Testing is fast and worth doing twice, once when the array is assembled and again after any roof work.

1. **Visual check.** Confirm every joint is present, the correct hardware is used, coatings are penetrated at the contact face and exposed aluminium-to-copper joints are protected after tightening.
2. **Continuity measurement.** Use a low-resistance ohmmeter from the furthest module frame back to the main earthing terminal. A 20 m run of 6 mm² copper adds about 0.0175 × 20 / 6 ≈ 0.06 Ω; a reading far above the expected conductor and joint resistance points to a poor connection.
3. **Earth electrode test.** Where an electrode is part of the protective measure, record its resistance and the condition of the soil at the time.
4. **Record and photograph.** Keep readings, torque values and photos in the handover pack, and re-test if modules, rails or lightning conductors are altered.

:::warning Never bond a live array polarity to earth
On a transformerless inverter, connecting the positive or negative DC conductor to earth can bypass the inverter's insulation monitoring and create a shock or fire risk. Only make such a connection where the manufacturer's manual explicitly calls for it.
:::

## Frequently asked questions

### Is functional earthing required for the array on a transformerless inverter?

Usually no. The DC side is isolated from earth by the inverter's input stage, and the protective bonding of rails and frames handles fault and surge potential. Follow the inverter manual, because a few models and some grid rules require a particular arrangement.

### Can the mounting rail itself serve as the bonding conductor?

Only where the rail manufacturer lists the rail and its splices as a bonding path, and the connections at each joint are made with the listed hardware. If the splices are plain mechanical joints, run an explicit bonding jumper across them.

### What size bonding conductor do I need?

At least the cross-section of the DC conductors it protects, or the size your local wiring rules require for array bonding, whichever is larger. Mechanical robustness matters too, because the conductor sits outdoors for decades.

### How do I bond a module that has no marked earthing hole?

Use a listed grounding clamp approved by the module manufacturer for the frame edge, fitted to the specified torque. Never drill the frame or clamp through the glass edge.

## Bottom line

Bonding is a small amount of copper and hardware that decides whether a fault on the roof becomes a nuisance trip or a shock risk. Use listed lugs and toothed washers, protect dissimilar-metal joints, keep the path continuous to the main earthing terminal, and measure continuity before handover. If the building has lightning protection, have the separation and bonding checked by the designer, and pair the installation with suitable [surge protection](solar-surge-protection-guide.html).
