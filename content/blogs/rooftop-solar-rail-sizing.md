---
order: 11
title: "Rooftop Solar Rail Sizing: Span, Loads and Deflection"
description: "Size rooftop mounting rails properly: load path, wind and snow combinations, span limits, a worked bending and deflection check, and clamp placement rules."
keywords: "solar rail sizing, rooftop solar mounting rail, rail span solar, solar rail deflection, pv mounting rail load, solar roof attachment uplift"
category: Structures & Mounting
image: assets/img/img-600x400-5.jpg
image_alt: "Aluminium mounting rails and mid-clamps fixed to a pitched roof with solar modules partly installed"
image_caption: "The rail carries module loads to the roof attachments; its span and section size decide whether those loads arrive safely."
read_time: 8
quick_answer: "Rail sizing comes down to **span, load and section**. Calculate the line load as pressure × tributary width, then check bending with **M = wL² ÷ 8** and deflection with **δ = 5wL⁴ ÷ (384EI)**. Deflection usually governs before bending stress does."
---

## The load path from module to roof structure

Every rooftop array transfers load through a chain, and each link must be checked:

1. **Module frame** carries its own weight and the wind or snow pressure acting on its surface.
2. **Clamps** grip the module frame and pass the load into the rail. Mid-clamps share load between two modules; end-clamps carry the full load of one.
3. **Rails** span between roof attachments and act as continuous or simply supported beams.
4. **Roof attachments** transfer load into purlins, rafters, sheathing or concrete, usually through hooks, L-feet or standoffs.
5. **Building structure** carries the load to the ground.

The array is only as strong as the weakest link. A generously sized rail on undersized roof fixings fails at the fixing, and a strong fixing on an over-spanned rail fails at the rail.

## Loads and combinations to check

Four load types matter for rooftop arrays, and they act in different directions.

| Load | Typical magnitude | Direction | Notes |
| --- | --- | --- | --- |
| Dead | 0.15–0.25 kPa | Down | Modules, rail, clamps, cable tray |
| Snow | 0.5–2.5 kPa | Down | From ground snow load and roof exposure |
| Wind uplift | 0.8–2.5 kPa | Up | Highest at corners and edges of the roof |
| Wind pressure | 0.3–0.8 kPa | Down | Windward zones, rarely governs |
| Seismic | 0.1–0.4 g horizontal | Horizontal | Seldom governs light arrays |

Uplift is usually the governing case for rail and fixing design, because dead load is small and works against it. Wind pressure on a roof is not uniform: corner and edge zones see significantly higher suction than the field of the roof, which is why the same rail needs more attachments near a corner.

Design combinations follow the local structural code. In ASCE 7 format, uplift is checked as 0.9D + 1.0W at allowable stress levels, or 0.9D + 1.0W with LRFD resistance factors. Eurocode uses 0.9 × permanent + 1.5 × wind, with national annex values. Use the combinations your jurisdiction requires, and let a structural engineer confirm the governing case.

:::warning Manufacturer span tables are not transferable
Every rail system is tested with its own clamps, splices and attachments. A span table for one manufacturer's 40 × 40 profile does not apply to another's, even when the dimensions match, because alloy temper, wall thickness and splice design differ. Use the published table for the exact system you are installing.
:::

## Worked example: bending and deflection on a 1.2 m span

Take a conceptual array with rails spanning 1.2 m between roof attachments and a tributary width of 0.9 m per rail. The governing uplift pressure is 1.2 kPa.

:::formula
Line load w = 1.2 kPa × 0.9 m = 1.08 kN/m
Bending moment M = w × L² ÷ 8 = 1.08 × 1.44 ÷ 8 = 0.194 kN·m
:::

The rail is a 40 × 40 × 2 mm aluminium square hollow section in 6063-T6. Its second moment of area is 73,365 mm⁴ and its section modulus is 3,668 mm³.

:::formula
Bending stress σ = M ÷ S = 194,400 N·mm ÷ 3,668 mm³ = 53 MPa
Deflection δ = 5wL⁴ ÷ (384EI)
δ = 5 × 1.08 × 1200⁴ ÷ (384 × 70,000 × 73,365) = 5.7 mm
:::

| Check | Demand | Limit | Result |
| --- | --- | --- | --- |
| Bending stress | 53 MPa | 110 MPa allowable | Pass, 48% used |
| Deflection at L/180 | 5.7 mm | 6.7 mm | Pass, 85% used |
| Deflection at L/240 | 5.7 mm | 5.0 mm | Fails |
| Attachment uplift | 1.30 kN | Fixing capacity | Check per substrate |

Bending stress is only half the allowable, but deflection at L/240 is already exceeded. That pattern is typical of light-gauge aluminium rails: stiffness, not strength, controls the span. A project specifying L/240 would need a shorter span or a deeper section; one specifying L/180 would accept this rail.

The attachment load follows directly from the line load and span: 1.08 kN/m × 1.2 m = 1.30 kN per attachment. Dead load counteracts part of that, but only by about 0.1 kN to 0.2 kN per attachment for a typical module layout, so it does not change the design much.

## Clamp placement, cantilevers and splices

Three detailing rules decide whether a correctly sized rail performs as calculated.

**Clamp zones.** Module datasheets specify where clamps may sit, usually 200 mm to 400 mm from the module end on the long edge, with a separate allowed zone for mid-clamps. Clamping outside those zones concentrates stress in the frame and can crack cells. The [clamp placement guide](solar-mounting-clamp-placement.html) covers the geometry in detail.

**Cantilever limits.** Rails usually extend past the last attachment to reach the final module. That cantilever carries load with much less stiffness than the spanned section. Keep it below about 20% to 25% of the span, and check it separately:

:::formula
Cantilever moment M = w × a² ÷ 2
At a = 0.25 m: M = 1.08 × 0.0625 ÷ 2 = 0.034 kN·m
:::

At 34 N·m the cantilever stress is trivial, but a 0.5 m cantilever quadruples the moment and starts to matter.

**Splices.** Rail is supplied in fixed lengths and must be joined. Place splices near a support, where the bending moment is low, and use the manufacturer's splice bar rather than a butt joint. A splice at midspan creates a hinge in the most heavily loaded section.

**Thermal movement.** Aluminium expands about 23 µm per metre per kelvin. A 3 m rail moving through a 40 K temperature swing changes length by roughly 2.8 mm. Slotted holes and expansion washers accommodate that movement; fully rigid fixings can buckle the rail or fatigue the fasteners.

## Roof attachments and pull-out

The attachment is where most rooftop failures originate, because the roof substrate is often weaker than assumed.

- **Timber rafters and trusses.** Screw pull-out depends on species, moisture content, screw diameter, thread type and embedment depth. Two structural screws into a sound rafter commonly give 1.5 kN to 3 kN each, but verify with the manufacturer's test data for the specific screw.
- **Metal purlins and standing seam.** Thin gauge purlins deform before the screw pulls out, so capacity is governed by local buckling. Standing seam clamps rely on seam strength and are usually rated by the clamp manufacturer for a specific seam profile.
- **Concrete and masonry.** Anchors need correct embedment and edge distance. Cracking in the concrete reduces capacity, and chemical anchors behave differently from mechanical ones.
- **Sheathing only.** Never fix rails to sheathing alone unless the system is specifically engineered and tested for that substrate.

Check the substrate before ordering hardware. A roof that looks solid from above may have 12 mm oriented strand board over 600 mm rafter spacing, which changes the whole fixing strategy.

## Frequently asked questions

### What is a typical rail span for rooftop solar?

Most residential systems span 1.0 m to 1.5 m between attachments, set by the manufacturer's span table for the local wind and snow loads. High-load zones near roof edges often need spans reduced by 20% to 30%.

### Should I design to L/180 or L/240 deflection?

L/180 is a common minimum for solar rails, and L/240 or tighter is used where cladding, waterproofing or module glass is sensitive to movement. Follow the project specification and the manufacturer's published limit, and have an engineer confirm.

### Can I use a longer span if I add more clamps?

No. Clamps transfer module load into the rail; they do not reduce the rail's span moment. Only additional roof attachments shorten the span and reduce bending and deflection.

### Do I need to check rails for snow and wind separately?

Check both, then use the governing case for each element. Snow produces downward load that bends the rail and compresses the roof structure, while wind uplift reverses the direction and loads the fixings in tension. The critical element may differ between the two.

## Bottom line

Size rails from the actual span, the actual tributary width and the governing wind or snow pressure, then check bending and deflection separately. In most light-gauge aluminium systems deflection governs, so a rail that looks strong enough on stress alone may still be too flexible. Use the manufacturer's span table for the exact profile and clamp system, confirm fixing capacity against the real roof substrate, and have a structural engineer review anything outside the published tables. The [mounting structures guide](solar-mounting-structures-guide.html) covers the wider frame design, and the [wind load guide](wind-load-solar-mounting.html) explains how roof zones change the pressure you started with.
