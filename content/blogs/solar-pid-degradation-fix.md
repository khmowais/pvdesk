---
order: 45
title: "Potential Induced Degradation (PID) in Solar Modules"
description: "PID quietly cuts solar output through voltage-driven leakage in the modules. Learn the conditions, detection methods, prevention and realistic recovery."
keywords: "potential induced degradation, solar pid recovery, pid resistant solar panels, pv insulation resistance, negative pole grounding solar, solar module leakage current"
category: Maintenance & Troubleshooting
image: assets/img/img-600x400-3.jpg
image_alt: "Solar technician measuring string I-V curve to check for potential induced degradation"
image_caption: "PID shows up as a fill-factor loss at string level long before it is visible on a roof."
read_time: 8
quick_answer: "PID is a voltage-driven loss where leakage current between the cells and the module frame lets sodium ions degrade the cell surface, cutting fill factor and power. It needs high string voltage, heat and humidity. Prevention combines PID-resistant modules, voltage management and an approved inverter recovery function; reversal is partial and should be verified, not assumed."
---

## What PID is and how it develops

Potential induced degradation is a loss of module power caused by a voltage difference between the solar cells and the module's grounded frame. The cell circuit sits at hundreds of volts relative to ground on a long string. That voltage drives a small leakage current through the glass, encapsulant and frame. Over months, the current carries sodium ions from the cover glass toward the cell surface, where they increase recombination and effectively shunt the cell. The result is a module that still has a reasonable open-circuit voltage but produces noticeably less current at its maximum power point.

The mechanism is electrochemical rather than mechanical. Nothing cracks and nothing burns. Power simply fades, often faster in the first years than ordinary degradation would explain, and the affected modules are usually those at the high-voltage end of a string, or the negative end where cell potential relative to ground is most negative on a transformerless inverter.

Several variants exist. The common sodium-driven shunt type (PID-s) is what most people mean. Polarisation-type PID and PID-p appear in some cell architectures and behave differently, recovering partly in the dark without any external treatment. That is why the module technology matters as much as the system design.

## Conditions that make PID likely

PID is not caused by one factor. It appears where several conditions overlap.

| Condition | Why it matters | What reduces the risk |
| --- | --- | --- |
| High DC string voltage | Raises the driving voltage for leakage | Shorter strings, lower-voltage designs, central placement |
| Negative cell potential to ground | Drives sodium ions toward the cell | Grounded system or active bias management |
| High humidity | Increases leakage through glass and encapsulant | Moisture-resistant module construction |
| High operating temperature | Speeds ion migration | Rear ventilation, mounting height |
| Glass and cell type | Sodium content and cell resistance vary | PID-resistant or PID-free certified modules |
| Long operating hours at high voltage | Cumulative dose | Recovery function during night hours |

Large 1,000 V and 1,500 V strings in hot, humid regions are the classic setting. Coastal installations, rooftop arrays with poor airflow and utility-scale ground mounts in tropical climates see it most. Cool, dry, high-altitude sites rarely report it even with long strings.

:::formula
V_stress = |V_string,mp − V_ground|
I_leak = V_stress ÷ R_iso
Example: 400 V bias with 20 MΩ insulation gives 20 µA of leakage
:::

The current is tiny, but it flows continuously through the same cells for years. Whether a given system suffers depends on the module's tolerance as much as the leakage magnitude.

## Detecting PID in the field

PID rarely announces itself. The first signal is usually a string that produces less than its neighbours under the same conditions, with the gap widening over months. Performance ratio falls, and the loss is not explained by soiling or shading.

Steps for a structured check:

1. **Compare strings.** Normalise each string's current and power for irradiance and temperature. A PID-affected string often shows reduced current at maximum power point with near-normal open-circuit voltage.
2. **Check where the loss sits.** Modules nearest the negative end of a long string are usually worst hit. If the loss is distributed evenly, look for another cause first.
3. **Trace I-V curves.** A PID-affected module or string shows a reduced fill factor and a softer knee. The curve keeps its general shape but encloses less area.
4. **Measure insulation resistance.** A low R_iso points to moisture or damage rather than PID. PID is a cell-level effect and usually leaves insulation resistance normal, so check it to rule out ground faults.
5. **Run a PID test or EL image.** A PID tester applies a controlled reverse bias between string and ground, normally at night, and compares before and after. Electroluminescence imaging shows affected cells darkening near the frame or uniformly across the module. Both are specialist procedures.

Daytime and night-time measurements tell different things. Voc measured at night or with the inverter isolated is a rough indicator: severe PID-s lowers it slightly, but a normal Voc does not rule PID out, because the main loss is in fill factor. Power loss under load is the better measure.

## Prevention: modules, earthing and inverter functions

Prevention is far cheaper than cure, so design it in at the specification stage.

- **Specify PID-resistant modules.** Look for test data or certification showing the module passed a recognised PID test, and check the warranty wording covers PID-related power loss.
- **Manage string voltage.** Keeping strings shorter, or using a design where the cell circuit never sits far from ground potential, reduces the driving voltage. The [string sizing guide](solar-string-sizing-guide.html) covers how voltage changes with temperature and string length.
- **Ground the DC side only where allowed.** Grounding the negative pole of the array fixes the potential at one end, but many transformerless inverters do not permit it and it changes the protection and fault-detection arrangement. Never ground one pole as a field modification without the inverter manufacturer's written approval and a qualified designer.
- **Use the inverter's recovery function.** Many modern inverters include a PID prevention or recovery mode that applies a positive bias to the string relative to ground during night hours, or disconnects the array so it floats to a benign potential. Check that the function is enabled, compatible with the inverter's insulation monitoring and permitted in your installation.
- **Keep the array cool and dry.** Rear ventilation, elevated mounting and avoiding roof areas with trapped heat all help. In humid locations, inspect junction boxes and cable entries for water ingress.

:::warning High DC voltage is present even at night
PID recovery functions intentionally raise string voltage relative to ground while the array is dark. Do not assume a string is safe to touch because the inverter is not producing. Isolate both poles, verify with a rated tester and follow the manufacturer's lock-off procedure.
:::

## Reversal and recovery: what the evidence supports

Recovery exists, but claims should be read carefully. Polarisation-type losses often reverse substantially when the module rests in the dark or is held under reverse bias. Sodium-driven PID-s recovers partially at best, and the degree depends on how far the degradation has progressed and on the module's construction. A recovery cycle that restores a few percent on a lightly affected array may do little for a module that has been degraded for years.

Treat any recovery figure from a vendor as a claim to verify on your own array. Record string power and I-V curves before and after a recovery period, under comparable weather, and judge by measured results. If PID returns after the recovery function is switched off, the system needs permanent prevention rather than repeated treatment.

For how PID sits alongside ordinary ageing, see the [degradation rate guide](solar-panel-degradation-rate-guide.html). PID should not be folded into normal annual loss; it is a separate, voltage-driven mechanism with its own fix.

## Frequently asked questions

### Does PID affect all solar panels?

No. Susceptibility varies widely by cell type, glass composition and module construction. Modern PID-resistant modules and N-type cells are generally less prone, but harsh conditions can still cause loss on older or cheaper modules.

### Can PID be repaired by cleaning or by adding a recovery box?

Cleaning removes soiling and nothing else. A separate recovery box applies a bias voltage to strings at night, similar to an inverter's built-in function. It can help, but it is an add-on with wiring and safety implications and should be installed by a qualified technician with the inverter manufacturer's agreement.

### How do I know it is PID and not a ground fault?

A ground fault lowers insulation resistance and usually trips the inverter's R_iso alarm. PID leaves insulation resistance roughly normal and shows up as a gradual power and fill-factor loss. Check both before concluding.

### Is PID covered by warranty?

Many module warranties include PID-related power loss clauses. The claim needs string-level performance data, I-V traces, insulation readings and evidence that the modules were operated within their ratings. Keep monitoring records from commissioning onward.

## Bottom line

PID is a slow, voltage-driven loss that favours long strings, heat and humidity, and it looks like unexplained underperformance rather than a failure. Confirm it with string comparisons and I-V curves, rule out ground faults and soiling, and fix the cause with PID-resistant modules and proper voltage management. Recovery functions can restore some output, but they are a treatment, not a substitute for designing the voltage stress out of the system.
