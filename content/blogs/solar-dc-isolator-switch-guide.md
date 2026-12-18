---
order: 36
title: "DC Isolators and Rapid Shutdown for Rooftop Solar"
description: "How DC isolators protect rooftop solar: placement, voltage and current ratings, load-break, polarity, arc risk, lockable isolation and rapid shutdown basics."
keywords: "dc isolator solar, solar rapid shutdown, pv dc switch, dc isolator rating, string combiner box, solar isolation procedure, dc-pv2"
category: Cables & Protection
image: assets/img/img-600x400-6.jpg
image_alt: "Lockable rooftop DC isolator switch mounted beside a solar inverter"
image_caption: "A DC isolator must break the array's full voltage and current, and stay sealed against rain and UV for decades."
read_time: 7
quick_answer: "Fit a **DC-rated, load-break isolator** on each string group at a position that can be reached safely and locked off, rated for the string's **cold-weather open-circuit voltage** and its short-circuit current. Use DC-21B or DC-PV rated devices with correct polarity, seal them against weather, and treat rapid shutdown as a separate requirement that needs module or string-level electronics."
---

## What the DC isolator does and where it goes

The DC isolator gives a PV array a way to be made dead at a known point. It is needed so that an electrician can work on the inverter, replace a string fuse or fault-find a string without the array energising the DC circuit. It is also the point firefighters or roof workers can use to break the DC path.

Placement depends on the local code and the system layout. Common arrangements are:

- **At the inverter**, on the DC input, so the inverter can be isolated for service.
- **At the array**, so the DC cables running through the building can be de-energised near their source.
- **Both**, which is common where the inverter is far from the roof or where the wiring rules require array-side isolation.

An isolator in a roof space is hard to reach in an emergency and may be cooked by summer heat. Mount it on an accessible external wall or beside the inverter in a ventilated, shaded position, with the label visible from the equipment it isolates. In a string combiner box, each string group gets its own isolating device, and the enclosure needs drainage, UV resistance and a serviceable lock.

## Ratings: voltage, current, temperature and load-break

A DC isolator is not an AC switch. Direct current has no zero crossing, so an arc struck when contacts part continues until the gap is wide enough or the current falls. A DC-rated device uses wider contact gaps, magnetic arc chutes and often several poles in series per circuit to stretch and quench the arc. An AC-rated switch or MCB used on DC may appear to work at low current and fail to break a fault.

The voltage rating must cover the highest voltage the string can produce. That happens on a cold, bright morning, not at the datasheet's 25 °C test condition.

:::formula
Voc,max = Voc,STC × [1 + (Tmin − 25) × |βVoc|]
Voc,max = cold-weather string voltage, Tmin = expected minimum cell temperature in °C, βVoc = open-circuit voltage temperature coefficient per °C
:::

Take ten 550 W modules with Voc = 49.5 V and a voltage coefficient of −0.25% per °C. At −10 °C the correction is 0.0025 × 35 = 8.75%, so Voc,max = 49.5 × 1.0875 × 10 ≈ 538 V. A 600 V isolator is close to its limit; a 1000 V device gives margin and is easier to source. Current is sized on the string's short-circuit current at the site with the usual continuous multiplier, commonly 1.25. The table summarises the checks for the example.

| Parameter | Rule | Example value |
| --- | --- | --- |
| Maximum voltage | At or above Voc,max at the coldest expected temperature | 538 V, choose a 1000 V DC device |
| Maximum current | At or above 1.25 × Isc of the string group | 1.25 × 13.5 A = 16.9 A, choose a 25 A device |
| Utilisation category | DC-21B or DC-PV2 for PV string circuits | Check the marking on the device |
| Poles | Both positive and negative poles broken for each circuit | Two poles per string |
| Ambient and enclosure | Derated for the enclosure temperature in summer | Shaded wall, ventilation, IP rating as installed |
| Load-break | Rated to break the string current at string voltage | Device marked for DC load breaking |

Temperature affects the switch as well as the array. A device in a sealed box on a sun-exposed wall can sit well above the ambient temperature used for its rating, so check the manufacturer's derating curve and derate the continuous current accordingly. The array's cold-temperature voltage is calculated in more detail in the [string sizing guide](solar-string-sizing-guide.html).

## Polarity, wiring and arc risk

Wire each isolator so that the labels on its terminals match the actual polarity, and break both the positive and negative conductors. Do not switch the protective earth bond, and do not rely on a single-pole switch on the negative side. Where one four-pole isolator handles two strings, keep each string's pair of poles separate and clearly marked.

Cables entering the enclosure need proper glands, UV-rated sheathing and a drip loop so that water cannot run along the cable into the terminals. Tighten terminals to the maker's torque and re-check after thermal cycling. Loose strands inside a terminal are the classic cause of a hot joint, which then carbonises the switch housing and eventually fails the switch into an open arc.

Failure signs that show up in service include:

- Discoloured or melted plastic around the toggle or terminals.
- A charred smell or black soot inside the enclosure.
- A switch that feels loose, gritty or does not click positively.
- Thermal camera readings where one pole runs much hotter than its neighbour under load.
- An instrument reading that shows full string voltage on the inverter side even with the isolator set to OFF.

If any of these appear, isolate and replace the device rather than exercising it. Repeated operation under load shortens the life of even a load-break switch, so use the AC isolator to shut the inverter down before opening the DC isolator wherever the inverter procedure allows it.

:::warning Treat the array side as live whenever it is daylight
Opening the DC isolator does not de-energise the cables between the array and the switch. The string side remains live at full voltage whenever the modules see light, rain or a cloudy bright sky. Prove zero volts before touching terminals, and cover or isolate the array side when that is the only way to work safely.
:::

## Lockable isolation and rapid shutdown

For maintenance, the isolator must be lockable in the OFF position, with a padlock or lockout hasp and a clear label identifying the PV supply. A lockable isolator protects the electrician from another person re-closing the circuit, but it does not itself reduce the voltage on the array side. A documented isolation procedure covering both AC and DC, with a prove-dead step, is the only safe basis for work.

Rapid shutdown is a different function. It is intended to reduce array voltage quickly so that firefighters can work on or around a burning building without exposing themselves to live DC conductors. It is required in some jurisdictions for rooftop systems and is not automatically satisfied by the DC isolator beside the inverter. The concept is a shutdown device or electronics that responds to a clearly labelled initiation point, disconnecting or shorting modules into small groups so that conductors in the building drop below a safe voltage within a defined time.

| Approach | How it works | Trade-offs |
| --- | --- | --- |
| String-level shutdown device | Disconnects string groups at a roof-mounted box | Simpler, but conductors between box and modules stay live |
| Module-level optimisers or microinverters | Each module drops to a safe low voltage on shutdown | Covers the whole array, higher cost and more roof electronics |
| Inverter-only DC isolator | Breaks the DC circuit at the inverter | Does not by itself meet rapid shutdown rules for the array |
| Initiator point | Clearly labelled switch or transmitter for fire service | Must be accessible and documented in the handover pack |

The [surge protection guide](solar-surge-protection-guide.html) covers the SPDs that sit in or near the same DC enclosure, and DC cable selection is covered in the [DC cable sizing guide](solar-cable-sizing-guide.html).

## Commissioning checks and common failures

1. **Verify ratings and markings** against the string voltage and current, including cold-temperature voltage.
2. **Check polarity** with a meter at each terminal before the strings are connected, and confirm the label matches.
3. **Torque terminals and glands**, record values and check the enclosure seal seat is clean.
4. **Operate the switch** through a full ON/OFF cycle and confirm it locks off.
5. **Measure voltage on both sides** with the switch ON and OFF. A reading that should be zero but is not means a wiring error or a leak path.
6. **Thermal scan under load** on a sunny day and compare poles and phases.
7. **Hand over** the isolation procedure, a labelled diagram and the rapid shutdown initiation point if fitted.

Most failures are sealed-in at the start: a wrong rating, a loose terminal, a missing gland seal or a switch chosen on price from a category intended for AC. Water ingress through an oversized gland and UV deterioration of an unpainted enclosure follow within a few seasons.

## Frequently asked questions

### Can I use an AC isolator as a DC dump load switch?

No. AC-rated devices are not tested to break DC arcs at string voltage. Use a device marked for DC-21B or DC-PV2 with the correct voltage, current and pole arrangement.

### Does the DC isolator de-energise the whole PV system?

Only the circuit downstream of it. The string cables between the modules and the isolator stay live in daylight. A complete isolation procedure must cover the array side, the AC side and any batteries.

### Is a DC isolator the same as rapid shutdown?

No. An isolator is for maintenance isolation. Rapid shutdown is an emergency function that reduces voltage in the array conductors, usually with module-level or string-level electronics and a labelled initiator.

### Why does a DC isolator fail after a few years?

Heat, water and loose connections. Terminals loosen under thermal cycling, water enters through a poor gland, and the contacts arc every time the switch is opened under load. Correct rating, torque and enclosure choice are what make them last.

## Bottom line

Choose a DC-rated, load-break isolator with a voltage and current margin for the coldest, sunniest morning, mount it where it can be reached and locked, and wire both poles. Seal it, torque it and check it under load with a thermal camera. Then decide separately whether the building needs rapid shutdown, and if it does, plan the hardware and labels from the start rather than treating them as an afterthought. Size the strings correctly first with the [string sizing guide](solar-string-sizing-guide.html).
