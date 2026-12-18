---
order: 19
title: "Solar Module Clamp Placement and Mechanical Load Limits"
description: "How clamp position, torque and rail layout affect module mechanical loads: reading clamp zones, test versus design load, portrait and landscape layouts."
keywords: "solar module clamp placement, mid clamp end clamp solar, solar module mechanical load, clamp torque solar, module clamp zones, solar rail clamp spacing"
category: Structures & Mounting
image: assets/img/img-600x400-1.jpg
image_alt: "Aluminium mid clamps and end clamps fixing solar modules to a mounting rail"
image_caption: "Clamps hold the module frame, not the glass. Bearing position and torque decide whether the frame and cells stay within their tested limits."
read_time: 7
quick_answer: "Clamps must sit inside the **allowed zones marked in the module installation manual** and be torqued to the rail and clamp maker's value. Moving a clamp outside those zones can crack cells or bend the frame even if the roof load is unchanged. Match clamp type, bolt torque and rail positions to the manual for the module's exact model and orientation, and keep written records for any warranty claim."
---

## Why clamp position matters

A solar module is a laminated glass sheet in a thin aluminium frame. The frame carries the module between supports, while the clamps hold the frame down onto the rails. Wind and snow push and pull the glass and frame; the frame bends between rails and the clamp points concentrate the reaction.

Move a clamp closer to a frame corner and the bending span changes. Move it outside the tested zone and the frame may twist, the laminate may flex more than intended, and microcracks can form in the cells. Those cracks may not show up in the first month; they grow with thermal cycling and reduce output years later. The datasheet's power warranty depends on installing the module within its mechanical mounting limits.

## Reading clamp zones in the installation manual

Module manuals usually show a drawing of the frame with dimensions from the frame edge and the permitted clamp ranges. The drawing is the authority. The values below show the structure of a typical instruction, not a specification for any particular module.

| Clamp | Where it bears | Example manual range | Notes |
| --- | --- | --- | --- |
| End clamp | Frame end, at the array edge | Within 150–250 mm of the corner | Holds one frame to the rail |
| Mid clamp | Between two modules | 200–400 mm from each frame edge | Holds two frames side by side |
| Rail position | Under the long frame edge | Near the quarter points | Sets the frame's bending span |
| Clamp width | Along the frame | Typically 30–40 mm | Too narrow concentrates load |

Typical frame height is 30–35 mm and frame wall thickness 1–1.5 mm, but these vary by maker and by module size. Larger modules carry more load and may allow narrower zones. Use the exact model, not just the brand, because the same brand sells frames with different profiles.

Clamp zones usually change with orientation and with the number of rails. A manual may allow a wider range in portrait with two rails than in landscape. Check both the zone distances and the rail positions; one correct clamp in the wrong place along the rail is still outside the tested mounting configuration.

## Test load versus design load

Modules are tested to mechanical load standards such as IEC 61215. A common test level is 2,400 Pa, applied as pressure or suction for a set time; some modules are rated for 5,400 Pa. That is a test condition, not the load the module is expected to carry every day.

For a 2.0 m² module, 2,400 Pa corresponds to 2.4 kN/m² × 2.0 m² = 4.8 kN total force. Shared between four clamps, the average is 1,200 N per clamp, though the distribution is not equal and the test setup specifies the clamp positions.

:::formula
F_total = p × A
F_clamp ≈ F_total / n
Example: 2.4 kN/m² × 2.0 m² = 4.8 kN total
:::

The design load is lower than the test load and includes the code's safety factor on wind and snow. Do not take the test level as the allowable design pressure. Also do not assume a 5,400 Pa module can ignore clamp zones; the higher rating is valid only in the mounting configurations listed by the manufacturer.

## Clamp torque and hardware

Clamp bolts are usually M8, with specified torques commonly in the range of 12–20 N·m for the rail and clamp system in use. That range is not a default: the correct value depends on the bolt grade, the rail wall, washers and whether the joint is lubricated.

- Use a calibrated torque wrench. An impact driver can strip threads or crush a rail before the operator notices.
- Follow the manufacturer's tightening sequence and value rather than "tight enough".
- Over-torque collapses the frame flange or the rail top, reducing the contact area and damaging the module.
- Under-torque lets the module move under vibration and thermal cycling, wearing the frame and loosening the joint.
- Use the specified washers and any insulating pads. A missing pad changes both friction and galvanic isolation.
- Mark tightened bolts with a paint pen and re-check a sample after the first thermal cycles.

If a bolt is reused after loosening, check whether the manufacturer permits reuse. A stretched bolt loses preload and should be replaced.

## Portrait versus landscape

Orientation changes the structural behaviour. In portrait, the module's long side is vertical and two horizontal rails usually support the long frame edges, with clamps near the quarter points. In landscape, the long side is horizontal and the module's shorter dimension spans between rails; the rail count, clamp edge and permitted zone distances can all change.

Do not rotate the portrait clamp layout onto a landscape installation. A layout that uses two rails in portrait may need three rails or different clamp spacing in landscape, and the end and mid clamp positions differ. The installation manual usually has separate drawings for each orientation and rail count. If it does not, ask the manufacturer before designing the rails.

## Rail layout, thermal expansion and warranty

Aluminium expands about 23 × 10⁻⁶ per kelvin. A 2.0 m frame moves about 1.8 mm over a 40 K temperature swing, and a 4 m rail moves about 3.7 mm. Clamp and rail details must accommodate that movement without loosening or stressing the module. Slotted holes, sliding clamps and correct end gaps do this; rigidly clamping every rail point does not.

Avoid mixing clamp brands unless both manufacturers approve the combination. The clamp's tested pull-out and the module's tested clamp zone belong to a system, and mixing them can void either warranty. Keep the rail layout drawing, clamp type, torque records and photos of the installed clamps. If a module later cracks, those records are what separate an installation fault from a product claim.

## Frequently asked questions

### Can I clamp a module outside the marked zone?

No, if you want the manufacturer's mechanical warranty and the tested load rating. Clamping outside the zone changes the frame bending and can crack cells even if the clamp looks secure. If the roof layout forces a clamp position, choose a module with a suitable zone or change the rail layout.

### What torque should I use for solar module clamps?

Use the value in the clamp or rail manufacturer's manual for the exact bolt and rail combination. Typical M8 values are around 12–20 N·m, but this is not a universal figure. Calibrate the wrench and record the setting.

### Can I mount modules in landscape?

Yes, when the module manual lists a landscape mounting configuration and gives the rail and clamp positions. Landscape mounting often needs different rail spacing or an extra rail. Do not assume the portrait pattern applies.

### Do clamps need to be earthed?

Modules and rails must be earthed as required by the electrical code. Some clamp systems provide a listed bonding path through teeth or separate bonding hardware; others do not. Follow the system's installation manual and the local electrical code, and test continuity after installation.

**Bottom line:** the module manual's clamp drawing governs clamp position, rail location, orientation and load rating. Stay inside the zones, torque to the maker's value, use the specified hardware, and keep records. The [mounting structures guide](solar-mounting-structures-guide.html) covers rails and roof fixings, and the [rail sizing article](rooftop-solar-rail-sizing.html) covers span and load checks.
