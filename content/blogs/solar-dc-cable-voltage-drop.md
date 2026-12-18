---
order: 29
title: "DC Cable Voltage Drop in Solar Systems: Calculation and Limits"
description: "Calculate DC voltage drop in solar cables with the two-wire formula, a worked 10 A example, copper resistance table and practical 1–2% design limits."
keywords: "solar cable voltage drop, DC voltage drop calculation, solar cable sizing, voltage drop formula, copper resistance, PV string cable"
category: Cables & Protection
image: assets/img/img-600x400-5.jpg
image_alt: "Solar DC cables running from a rooftop array to a string combiner box"
image_caption: "Voltage drop in a two-wire DC circuit depends on current, one-way length and conductor resistance at operating temperature."
read_time: 7
quick_answer: "For a two-wire DC circuit, **voltage drop is 2 × current × one-way length × resistance per metre**. Keep the DC array-to-inverter drop within about **1–2%** and total DC plus AC drop within roughly **3%**. A 10 A load over 30 m of 4 mm² copper loses about **3.3 V at 70°C**, which is 0.8% of a 400 V string but nearly 7% of a 48 V battery circuit."
---

## Why DC voltage drop matters

Voltage drop is the difference between the voltage at the source and the voltage at the load. In a PV string it wastes a small share of generation; in a low-voltage battery circuit it can be large enough to affect charging and inverter cut-off. Because the cables carry the same current out and back, the return conductor counts as well. A 30 m one-way run is 60 m of conductor in the loop.

The effect grows with current, length and resistance, and resistance rises with temperature. PV cables on a sun-baked roof or in a hot roof void run well above the 20°C catalogue value, so using cold resistance underestimates the drop. Low-voltage systems are far more sensitive than high-voltage strings: the same 3 V drop is under 1% of 400 V but over 6% of 48 V. That is why battery cables are short and thick while string cables can be longer and thinner.

## The two-wire formula and conductor resistance

:::formula
ΔV = 2 × I × L × R_per_metre
R at T: R20 × [1 + 0.00393 × (T − 20)] for copper
:::

Here I is the current in amps, L is the one-way length in metres, and R is the resistance of one metre of conductor in ohms. Percentage drop is ΔV ÷ system voltage × 100. For PV strings, use the operating current (Imp) when estimating energy loss and the short-circuit current (Isc) when checking the worst-case voltage window.

| Copper size (mm²) | R at 20°C (Ω/km) | R at 70°C (Ω/km) | Typical solar use |
| --- | --- | --- | --- |
| 1.5 | 12.1 | 14.5 | Sensor and signal wiring only |
| 2.5 | 7.41 | 8.87 | Short single-string runs |
| 4 | 4.61 | 5.52 | Common residential string cable |
| 6 | 3.08 | 3.69 | Longer string runs |
| 10 | 1.83 | 2.19 | Combiner to inverter, small AC outputs |
| 16 | 1.15 | 1.38 | Long DC runs, AC inverter output |
| 25 | 0.727 | 0.87 | Battery and main AC feeders |
| 35 | 0.524 | 0.63 | Large battery inverters |

Aluminium has a resistivity of about 0.0282 Ω·mm²/m at 20°C against 0.0172 to 0.0175 for copper, so it needs roughly one or two sizes larger for the same resistance. Aluminium also needs suitable bimetallic terminals and antioxidant paste to avoid connection problems, which is why copper dominates residential DC wiring.

## Worked example: 10 A over 30 m of 4 mm² cable

A string carries 10 A over a 30 m one-way run in 4 mm² copper cable. At 20°C the resistance is 4.61 Ω/km, or 0.00461 Ω/m.

- **At 20°C:** ΔV = 2 × 10 × 30 × 0.00461 = **2.77 V**.
- **At 70°C:** R = 0.00461 × [1 + 0.00393 × 50] = 0.00552 Ω/m, so ΔV = 2 × 10 × 30 × 0.00552 = **3.31 V**.

On a 400 V string, 3.31 V is **0.83%** — comfortably inside a 1% to 2% DC budget. On a 48 V battery circuit the same cable gives **6.9%**, which is far too high. The table shows how the drop changes with conductor size for the same 10 A and 30 m run, using the 70°C resistance:

| Copper size (mm²) | Voltage drop at 10 A, 30 m | % of 400 V | % of 48 V |
| --- | --- | --- | --- |
| 4 | 3.31 V | 0.83% | 6.9% |
| 6 | 2.21 V | 0.55% | 4.6% |
| 10 | 1.31 V | 0.33% | 2.7% |
| 16 | 0.83 V | 0.21% | 1.7% |
| 25 | 0.52 V | 0.13% | 1.1% |
| 35 | 0.38 V | 0.09% | 0.8% |

For the 48 V circuit to reach 1.5%, you would need 25 mm² cable — six times the copper cross-section — or a shorter run, or a higher system voltage. This is the practical reason 48 V battery inverters are mounted close to the battery.

## Design limits and the cost of losses

Common design budgets are **1% to 2%** voltage drop from the array to the inverter on the DC side, **2% to 3%** on the AC side, and no more than about **3%** in total where the installation is efficiency-sensitive; 5% is often quoted as an upper bound. Many wiring codes treat voltage drop as a design recommendation rather than a mandatory limit, but the inverter's MPPT minimum voltage acts as a hard constraint. At high module temperature, string Vmp falls; subtract the cable drop and confirm the result stays inside the inverter's MPPT window. The [string sizing guide](solar-string-sizing-guide.html) covers that check.

Energy loss follows the square of current:

:::formula
P_loss = I² × R_loop
Example: 10² × (60 m × 0.00552 Ω/m) = 33 W
:::

At 4 kW of string output, 33 W is 0.83%; over an annual equivalent of 1,500 full-power hours that is roughly **50 kWh per year** per string. Stepping up from 4 mm² to 6 mm² cuts the loss by about a third. On a large array with many long strings, that saving adds up over 25 years and is often worth the extra copper. The [cable sizing guide](solar-cable-sizing-guide.html) sets this alongside ampacity and protection checks.

## Connectors, string loops and stepping up voltage

Cable is not the only resistance in the circuit. Every mated connector pair, junction box terminal and fuse holder adds a small resistance, and poor crimps or mismatched connector brands add much more. At 10 to 15 A a high-resistance joint becomes a hot spot long before it fails; use matched connectors, the correct crimp tool and a thermal check after commissioning. A string's loop includes the home-run cable plus any array-end jumpers, so count every metre of both poles.

When voltage drop is too high, the options in order of effectiveness are:

1. **Shorten the run.** Move the combiner box or inverter closer to the array.
2. **Increase the conductor size** by one or two standard steps.
3. **Raise the system voltage.** For the same power, doubling voltage halves current and cuts drop by half for the same cable, while losses fall to a quarter. Series more modules per string within the inverter's maximum input voltage and MPPT window.
4. **Split the current.** Run separate home runs per string or sub-array instead of combining everything onto one small cable.

Step 3 is why utility and commercial arrays use 1,000 V or 1,500 V DC strings: the current per kW is small, so modest cable sizes carry the power over long distances with little loss. At the 48 V battery end, the opposite applies: keep cables short, use large cross-sections, and check drop at full inverter current.

## Frequently asked questions

### Is voltage drop the same on the positive and negative cable?

Yes. Both conductors carry the full current, so each drops half the total. That is why the formula multiplies by 2. If the negative is bonded to earth at one point, it still carries current and still contributes to the loop drop.

### What voltage drop is acceptable for solar DC cables?

Most designers aim for 1% to 2% from array to inverter and keep DC plus AC drop under about 3%. For battery circuits, 1% or less at full current is a sensible target because drop affects charge voltage and inverter cut-off.

### Should I calculate voltage drop at 20°C or 70°C?

Use the conductor temperature expected under load. Cables in free air on a cool day may sit near 30 to 40°C; roof-mounted cables and cables in sun-exposed conduit can reach 60 to 70°C or more. The 70°C column in the table is a reasonable conservative default.

### Does a larger cable always save money?

Not always. One or two sizes up often pays back through reduced losses; beyond that, the extra copper cost may exceed the energy saved. Compare the annual kWh saved against the price difference over the system's life, and remember that a larger cable also has lower drop at surge currents and cooler terminals.

## Bottom line

Calculate DC voltage drop with the two-wire formula and resistance at the real operating temperature, not the 20°C catalogue figure. Keep array-to-inverter drop near 1% to 2%, watch low-voltage battery circuits closely, and check that the string voltage at high temperature still sits above the MPPT minimum. Use the [solar cable sizing guide](solar-cable-sizing-guide.html) for the full current, ampacity and protection checks, and the [string sizing guide](solar-string-sizing-guide.html) to choose a higher voltage when a long run makes it worthwhile.
