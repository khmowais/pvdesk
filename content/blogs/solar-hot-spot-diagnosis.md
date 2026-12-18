---
order: 44
title: "Solar Hot Spots: Causes, Thermal Imaging and Prevention"
description: "Hot spots form from shading, cracked cells and failed bypass diodes. Learn how thermal imaging and I-V tracing separate a fault from normal warmth."
keywords: "solar hot spot, thermal imaging solar panels, bypass diode failure, iv curve tracing, solar panel overheating, cracked solar cell"
category: Maintenance & Troubleshooting
image: assets/img/img-600x400-2.jpg
image_alt: "Thermal camera image of a solar module showing a hot cell and bypassed substring"
image_caption: "A hot cell appears as a distinct bright patch. Judging whether it is a fault needs irradiance, load and a comparison module."
read_time: 8
quick_answer: "A hot spot is a cell forced into reverse bias by shading, cracking, soiling or a failed bypass diode, so it dissipates power instead of producing it. Confirm it with an infrared scan at steady irradiance and an I-V curve trace, not with a temperature reading alone. Do not touch or disconnect modules under load."
---

## What a hot spot is and how it forms

In a normal module, every cell carries roughly the same current because the cells are in series. When one cell cannot pass that current, the rest of the string forces current through it in reverse bias. The cell stops generating and starts dissipating power as heat. That is a hot spot.

The mechanism explains why small defects can cause large temperature rises. A shaded cell produces almost nothing, yet the string current still flows through its internal resistance. The dissipated power can be several times what the cell would generate in full sun, concentrated in a few square centimetres of silicon. Encapsulant discolouration, backsheet scorching, solder melting and, in severe cases, glass breakage all follow from the same process.

Common triggers:

- **Hard shading** from a chimney, pole, roof edge, satellite dish or new tree growth.
- **Cell cracks** that separate part of a cell from its busbar, so the remainder carries more current than it can handle.
- **Failed bypass diodes.** A diode that fails open removes the protection for its substring; one that fails shorted takes out a third of the module.
- **Solder or ribbon failures** at the interconnect, which create a high-resistance joint.
- **Local soiling** such as bird droppings, leaf litter or a concentrated dust band along the lower frame.
- **Module mismatch** where a replacement module or a different model is mixed into a string.

Bypass diodes protect against the worst case but they are a compromise. A typical module has three diodes, one per substring of 20 to 24 cells. When a substring is bypassed, the module loses roughly a third of its voltage and therefore about a third of its power. That is far better than overheating, but it is still a real loss.

## Reading a module with a thermal camera

Thermal imaging is the fastest way to find a suspect cell, provided the conditions are right. Scan when irradiance is stable and above roughly 500 W/m², with the array at or near maximum power point. Early morning, passing cloud and low load all produce images that mean very little.

Compare three things:

1. The hot area against the rest of the same module.
2. The suspect module against adjacent modules in the same string.
3. The pattern against the cell layout. A single bright cell, a bright vertical strip or a bright third of the module each point to different causes.

| Thermal pattern | Likely cause | Confirmation | Typical action |
| --- | --- | --- | --- |
| One or two bright cells | Cracked cell, solder failure | I-V curve, EL imaging | Replace module, claim warranty |
| Bright third of module | Bypassed substring, failed diode | Diode test, I-V step | Replace diode or module |
| Bright lower edge band | Soiling or water pooling | Visual inspection after cleaning | Clean, check frame drainage |
| Uniform warmth across module | Normal operation, high irradiance | Compare with neighbours | No action |
| One module hotter overall | String mismatch or reverse connection | Compare string currents | Correct wiring |

Treat temperature difference as a diagnostic indicator, not a pass or fail threshold. A 10 °C difference at 800 W/m² with light wind is worth investigating; the same 10 °C at 400 W/m² with a stiff breeze may be nothing. Camera emissivity, viewing angle, focus and reflected sky temperature all shift the reading. The pattern and the comparison matter more than the absolute number.

:::warning Do not touch a hot module
Glass over a hot spot can exceed 70 °C, and the frame and junction box can be hotter. Modules remain live whenever they are illuminated. Isolate the string at the DC isolator and cover the array before any physical inspection, and let a qualified technician handle anything involving the junction box.
:::

## Confirming the cause with I-V curve tracing

An infrared image tells you where the heat is. An I-V curve trace tells you what it costs and often why. Trace the string, then the suspect module if the tester and safe isolation allow it.

A healthy curve is a smooth rectangle. A bypassed substring shows a step or notch on the voltage axis, because the curve changes shape as the diode starts conducting. A cracked cell often shows reduced current with a normal voltage, or a rounded knee. Series resistance problems, such as a corroded connector, pull the knee to the left without changing open-circuit voltage much.

Compare the measured maximum power with the datasheet value corrected for irradiance and cell temperature. A module at 20% below its corrected rating with a clear thermal signature is a strong warranty case. A module at 3% below is inside measurement uncertainty.

## Repair, replacement and prevention

Most hot spots are not repairable in the field. Junction box diodes can be replaced by a technician on some models, but cell-level damage means module replacement. Match the replacement to the string: same or very close Vmp and Imp, similar temperature coefficient, and ideally the same model. Mixing a 60-cell and a 72-cell module in one string creates exactly the mismatch that causes hot spots.

Prevention starts at design:

- Lay out strings and modules to avoid hard shadows at any time of year, and re-check shading after trees grow. The [shading analysis guide](solar-shading-analysis-guide.html) covers the survey method.
- Keep modules off walkways and out of the drip line of roof valleys, where concentrated soiling collects.
- Specify modules with three bypass diodes and check the diode rating against the string current.
- Handle modules in pairs, never stand on them, and clamp only in the zones the manufacturer permits. Microcracks from handling often surface as hot spots years later, which is why [microcrack inspection](solar-microcrack-causes-inspection.html) belongs in the same maintenance routine.
- Commission with a thermal scan while the installer is still on site. A baseline image set makes later comparisons much easier.

:::formula
ΔT = T_hot − T_reference
Bypassed substring loss ≈ V_substring × I_mp ≈ 1/3 of module power (3-diode module)
:::

## Frequently asked questions

### Can a hot spot start a fire?

It can damage the module, and severe cases have caused backsheet charring and glass breakage. Fire risk is highest where a hot spot coincides with a flammable surface directly behind the module, such as a dry roof deck or accumulated debris. Any module with visible scorching or a melted junction box should be isolated and replaced.

### How much power does a hot spot cost?

It depends on whether the bypass diode is doing its job. A fully bypassed substring costs about a third of the module's output. A partially shaded or cracked cell may cost only a few percent while still running hot, because the loss appears as heat rather than as a clean reduction in current.

### Is thermal imaging worth it on a small residential array?

Yes, once. A scan at commissioning and another after five years catches handling damage and diode failures before they spread. For a single-roof system, a technician with a handheld camera can cover the array in under an hour.

### Do hot spots always mean the module must be replaced?

No. Soiling, a failed diode or a loose connector can all produce a thermal signature that disappears once the cause is corrected. Replace the module only when the cell or its interconnect is damaged, and keep the thermal image and I-V trace as evidence.

## Bottom line

A hot spot is a reverse-biased cell turning sunlight into local heat, and the usual causes are shading, cracks, failed diodes and concentrated soiling. Scan under steady irradiance, compare against neighbouring modules, then confirm with an I-V trace before condemning anything. Fix the layout and handling practices that created the defect, because replacing a module without changing the cause usually produces the same failure again.
