# Semiconductor Electronics (Physics): type map, 34 types

Real JEE Main 2019-26: 131 questions, easy/medium/hard 41/53/6 %, pictures 68%. Anchors (27 types): 44/48/7 %. In scope 27 types, 6 asked twice -> 33 questions if every type is asked; pictures: yes 13 types, depends 0.

Reviewer verdict: major fixes. Transistor types SE19-SE25 are out of the 2024+ syllabus (none asked 2023-26). Splits: SE06 (Fermi level -> SE36), SE11 (forward-bias recognition from potentials -> SE35), SE17 (Zener safe-limit design -> SE32). Merges: SE02 into SE01, SE28 into SE27 (same tracing idea). Added SE33 (diode/Zener clipping waveforms, moved Q087, Q034) and SE34 (unequal doping, 2026 Q143); Q139 placed in SE14 (RC time constant is a combo with Current Electricity). Moved Q115 to SE15, Q116/Q027 to SE09 (I-V curves, a named syllabus line), Q118 to SE08, Q100 to SE10. Q119 and Q121 are the same question. Teacher should check: SE36 Fermi level (not in NCERT, unsure in syllabus) and the diode-equation variant in SE13 (year unsure).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Energy Bands and Classification of Solids

### Classifying metals, semiconductors and insulators by band gap
- **SE01 Energy bands: origin and classification of solids by band gap** (level 1, real E/M/H 5/0/0, n=5, 2019-26: 0, last 2007, imp 0.043, picture no 0%)
  idea: Bands form because Pauli exclusion splits the levels of N interacting atoms; overlapping bands, a small gap (about 1 eV) or a large gap (above 3 eV) make a metal, semiconductor or insulator. | trap: Calling Si/Ge conductors at 0 K (their conduction band is empty, so they act as insulators), or crediting band formation to Heisenberg or Bohr instead of Pauli.
  variants: order of band gaps (diamond C > Si > Ge); Si/Ge at absolute zero; free carriers in C vs Si vs Ge at room temperature; bonding type of a solid whose conductivity rises with temperature; why bands form (Pauli exclusion; band width vs atomic spacing)
  anchor: jee-hostserver001-7ZH7XpyPcDiA0CDv (easy, 2007)

### Effect of temperature on resistance and conductivity of metals and semiconductors
- **SE03 Temperature dependence of resistance** (level 1, real E/M/H 1/0/0, n=4, 2019-26: 1, last 2023, imp 0.53, picture no 0%)
  idea: Metal resistance rises with temperature (carrier number fixed, more lattice collisions); semiconductor resistance falls with temperature (thermal pairs raise n_e sharply). | trap: Giving metal and semiconductor the same trend: on cooling a metal's resistance falls while a semiconductor's rises.
  variants: Cu vs Ge cooled to liquid-nitrogen temperature; specific resistance of conductor and semiconductor on heating; n_e and resistance of a semiconductor on heating
  anchor: jee-hostserver001-1ldpjvejn (easy, 2023)

## Intrinsic and Extrinsic Semiconductors

### Current and drift in a semiconductor crystal: I = n e A v_d and conductivity
- **SE04 Conductivity and drift current** (level 1-2, real E/M/H 1/0/0, n=3, 2019-26: 1, last 2019, imp 0.355, picture no 0%)
  idea: sigma = e(n_e mu_e + n_h mu_h), I = n e A v_d, with both carriers adding | trap: Dropping the hole term (or keeping it when the question says ignore it); inverting the ratio in I = n e A v_d when finding v_e/v_h.
  variants: conductivity from n and mobility; resistivity from mobility; ratio of currents from ratio of n and v_d (hardest)
  anchor: jee-hostserver001-slYhwAHR6GTNecnIcrAMQ (easy, 2019)

### Carrier concentrations in doped semiconductors: n_e n_h = n_i^2
- **SE05 Mass-action law n_e n_h = n_i^2** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: In doped crystal n_e*n_h = n_i^2; find minority carriers | trap: Taking the minority density as n_i, or adding n_i to the dopant density.
  variants: minority density from n_i and the majority density; majority density from the doping level (dopant atoms per m^3 or ppm of Si atoms), then minority by mass-action
  anchor: jee-hostserver001-1krwcvx69 (easy, 2021)

### Doping: n-type and p-type semiconductors, donors and acceptors
- **SE06 Doping: donors, acceptors and majority carriers** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Pentavalent dopant (P, As, Sb) donates electrons -> n-type; trivalent (B, Al, In, Ga) accepts -> p-type; the doped crystal stays neutral, majority carriers come from the dopant and minority carriers from thermal pairs. | trap: Saying an n-type crystal is negatively charged, or swapping donor and acceptor valence.
  variants: statement pair on n-type electron density and net charge; which dopant makes p-type or n-type; donor level just below the conduction band, acceptor level just above the valence band
  anchor: jee-hostserver001-1ktafk570 (easy, 2021)
- **SE36 Fermi level in intrinsic, n-type, p-type semiconductors and metals** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: The Fermi level is mid-gap for an intrinsic semiconductor, moves toward the conduction band in n-type and toward the valence band in p-type as doping rises (back toward mid-gap as temperature rises), and lies inside the conduction band of a metal. | trap: Moving the p-type Fermi level up with doping, or placing a metal's Fermi level in a gap.
  variants: match-the-list of Fermi level positions; direction of the shift with doping level and temperature
  anchor: jee-hostserver001-1ldof5th4 (easy, 2023)

## Special-Purpose Diodes

### LED: working, forward bias and colour from the band gap
- **SE07 Photon energy and wavelength from a gap or level** x2 (level 1, real E/M/H 6/0/0, n=6, 2019-26: 6, last 2024, imp 2.607, picture no 0%)
  idea: lambda = hc/E: energy gap (or acceptor/donor level) to wavelength or colour; light is emitted/absorbed only for photon energy at or above the gap | trap: Unit slip (use hc = 1240 eV nm, 1 A = 0.1 nm); treating light of energy below the gap as absorbed; mixing colour order with wavelength.
  variants: LED colour/wavelength from gap; photodiode threshold energy; acceptor level to maximum wavelength
  anchor: jee-hostserver001-luy9cm5p (easy, 2024)

### Photodiode: reverse bias operation and light detection
- **SE08 Working of LED, photodiode and solar cell: bias, doping, junction area** (level 1-2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 2.434, picture no 0%)
  idea: LED: heavily doped junction that emits only in forward bias, photon energy equal to or slightly less than Eg; photodiode: reverse bias because light changes the small minority current by a large fraction; solar cell: no external bias, large junction area. | trap: Running a photodiode forward biased or an LED reverse biased, calling an LED lightly doped, or thinking LED intensity keeps rising with current.
  variants: why a photodiode is reverse biased (assertion-reason); LED statements: doping, bias, emitted energy vs Eg; select-all statements mixing solar cell, LED and photodiode (medium)
  anchor: jee-hostserver001-m6ulvizl (medium, 2025)

### Solar cell: photovoltaic action and its I-V characteristic
- **SE09 I-V curves of diode, Zener, LED, photodiode and solar cell** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.312, picture yes 67%: I-V curves: one per option, or one given curve whose device must be named)
  idea: Name each device by where its working curve lies: ordinary diode forward knee with tiny reverse current, Zener sharp reverse breakdown, photodiode third quadrant with current rising with intensity and nearly flat with reverse voltage, solar cell fourth quadrant (V_oc, I_sc), LED forward knee rising with photon energy. | trap: Picking the third-quadrant photodiode curve for a solar cell, or reading the saturated reverse photocurrent as growing with bias.
  variants: identify the solar cell curve among four; name the device from one given I-V curve; photocurrent vs reverse bias voltage and intensity; LED knee voltages ordered by colour (red lowest, blue highest); four curves (diode, Zener, solar cell, LDR) named in order (JEE Main 2016 form)
  anchor: pyq-jm-2024-04-09-s2-phy-08 (easy, 2024, picture)

## p-n Junction and Diode Characteristics

### Formation of a p-n junction: diffusion, drift and depletion layer
- **SE10 Diffusion and drift at a p-n junction** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 1.024, picture no 0%)
  idea: Majority carriers diffuse across and leave immobile ions (depletion layer) whose field drives minority drift; at equilibrium diffusion = drift, forward bias lets diffusion dominate (conventional diffusion current p to n), reverse bias leaves only the small drift current. | trap: Saying the diffusion current flows from n to p, or that carriers cross at equilibrium because of an applied field.
  variants: statement pair on how the depletion layer forms; assertion-reason on diffusion vs drift magnitude and direction under forward bias (medium)
  anchor: jee-hostserver001-1lh2zx3wy (medium, 2023)
- **SE34 Depletion width with unequal doping** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: The charge on the two sides is equal (N_A x_p = N_D x_n), so the depletion region extends farther into the lightly doped side; heavier doping overall gives a thinner depletion layer. | trap: Saying the widths are equal, or that the region is wider on the heavily doped side.
  variants: which side has the wider depletion region for given N_A and N_D; ratio x_p/x_n from the doping ratio; heavy doping gives a thin depletion layer (Zener)
  anchor: pyq-jm-2026-04-05-s2-q45 (easy, 2026)

### Forward and reverse bias of a p-n junction
- **SE11 Effect of bias on depletion layer, barrier and current** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2026, imp 1.667, picture no 0%)
  idea: Forward bias lowers the barrier and narrows the depletion layer so the majority diffusion current rises sharply; reverse bias raises and widens it, leaving a tiny minority-carrier current nearly independent of voltage until breakdown. | trap: Mixing up the changes in barrier height and width; crediting the reverse current to majority carriers.
  variants: what happens to width and barrier in forward bias; assertion-reason on reverse current and breakdown (2026); a diode conducts one way only (multimeter test)
  anchor: pyq-jm-2026-04-04-s2-q45 (easy, 2026)
- **SE35 Is the diode forward biased? Compare the terminal potentials** (level 1-2, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2025, imp 1.64, picture yes 100%: four diode circuits with battery polarity or marked terminal potentials as options)
  idea: A diode is forward biased only when its p side is at a higher potential than its n side, whatever the signs of the potentials; measuring dynamic resistance needs the forward-biased connection with the ammeter in series and the voltmeter across the diode. | trap: Judging by the sign of a potential (-5 V vs -10 V) or the battery symbol instead of comparing the p and n potentials.
  variants: pick the forward- (or reverse-) biased diode among four with marked potentials; pick the correct circuit to measure dynamic resistance
  anchor: pyq-jm-2025-01-22-s1-phy-06 (medium, 2025, picture)

### Electric field and barrier potential across the depletion layer
- **SE12 Barrier potential: field across the depletion layer and electron energy** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: Treat the barrier as a potential step V0 over the depletion width d: E = V0/d, and an electron crossing from n to p loses e V0 of kinetic energy (needs at least e V0 to cross). | trap: Width left in micrometres; adding e V0 to the electron's energy instead of subtracting it.
  variants: field from barrier potential and width; speed of an electron after crossing the barrier (energy conservation)
  anchor: jee-hostserver001-1l54vrih4 (medium, 2022)

### I-V characteristic of a diode: knee voltage and dynamic resistance
- **SE13 Dynamic resistance: slope of the diode I-V curve** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture yes 100%: forward I-V graph)
  idea: r_d = dV/dI from the slope of the forward I-V curve (or from I = I0(e^{eV/kT} - 1)), so a small voltage change gives dI = dV/r_d. | trap: Using static V/I instead of the slope; forgetting r_d falls as the current rises.
  variants: ratio of dynamic resistances at two points of a given graph; dynamic resistance from a table of V and I; harder: change (error) in current for a small change in V from I = I0(e^{eV/kT} - 1) (JEE Main offline era, year unsure)
  anchor: pyq-jm-2022-06-26-s1-phy-19 (medium, 2022, picture)

### Ideal diode in a circuit: deciding whether it conducts and finding the current
- **SE14 Diode network: decide which diodes conduct, then solve** x2 (level 2-4, real E/M/H 1/8/2, n=11, 2019-26: 11, last 2026, imp 5.426, picture yes 100%: the diode network with battery and resistors (capacitor when the time constant is asked))
  idea: Decide each diode's state from node potentials first (forward = short or its forward resistance r_f, reverse = open, removing that branch), then solve the resistor network. | trap: Assuming every diode conducts; judging a diode by its symbol without checking which node is at the higher potential.
  variants: single ideal diode with a battery: output voltage or V_AB; two diodes with forward resistance (30-50 ohm) in parallel branches, one reversed; equivalent resistance between A and B through ideal diodes; diode with forward resistance inside an RC circuit: time constant from the conducting branch (2026); hard: bridge or mixed network where each diode's state must be found from node potentials before the current
  anchor: pyq-jm-2026-04-04-s1-q42 (medium, 2026, picture)

### Circuits with a real diode having a forward voltage drop
- **SE15 Real diode with a fixed forward drop (Si 0.7 V, Ge 0.3 V, LED glow-in)** x2 (level 2-4, real E/M/H 1/5/1, n=8, 2019-26: 7, last 2026, imp 3.907, picture yes 100%: circuit with diode(s), resistor and battery)
  idea: A conducting diode (or LED) holds a fixed drop: subtract the series drops and solve the rest with resistors; with two diodes in parallel the lower cut-in one conducts and clamps the other. | trap: Ignoring the drop, using the same drop for Ge and Si, or letting both parallel diodes conduct.
  variants: ammeter reading with one Si diode; minimum series resistor for a safe diode current; identical diodes in a mixed network: current in one diode (2026); devices in series need the sum of thresholds (LED glow-in + Zener breakdown) on a potential divider; hard: Ge and Si diodes in parallel, one reversed: change in output
  anchor: pyq-jm-2026-01-28-s1-q39 (medium, 2026, picture)
- **SE33 Output waveform of a diode or Zener circuit for a varying input (clipping)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2022, imp 0.672, picture yes 100%: the circuit and the input waveform; options are output waveforms)
  idea: Follow the input through time: the diode (or Zener) is off until the input passes its cut-in (or breakdown) voltage, so the output follows the input there and is clamped at the cut-in (or V_Z) beyond it, separately for each half-cycle. | trap: Clipping both halves when only one diode acts; forgetting a Zener conducts at about 0.7 V in forward bias.
  variants: two opposite diodes across the output: output clamped at +-0.6 V; Zener across the output: flat at V_Z on one half-cycle, near 0 on the other; half-wave output of a diode-resistor circuit
  anchor: pyq-jm-2022-06-28-s2-phy-19 (medium, 2022, picture)

## Rectifiers

### Full-wave and bridge rectifiers: conduction path and output
- **SE16 Rectifier action: conducting diodes, output frequency and filtering** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.337, picture no 0%)
  idea: A half-wave rectifier passes one half-cycle (output frequency = input); a full-wave or bridge rectifier uses both halves with opposite diodes conducting each half (ripple frequency = 2 x input); a capacitor across the load (or an inductor in series) smooths the output. | trap: Answering the mains frequency for full-wave ripple; putting the filter capacitor in series with the load.
  variants: ripple frequency of half-wave vs full-wave; which diodes conduct in each half-cycle of a bridge; statements on capacitor or inductor filters
  anchor: pyq-jm-2021-08-31-s2-q18 (easy, 2021)

## Special-Purpose Diodes

### Zener voltage regulator: currents through series resistor, Zener and load
- **SE17 Zener regulator: currents and power in a given circuit** x2 (level 2-4, real E/M/H 2/11/1, n=14, 2019-26: 14, last 2025, imp 6.527, picture yes 86%: the Zener regulator circuit (series resistor, Zener, load))
  idea: If the open-circuit load voltage exceeds V_Z the Zener clamps the load at V_Z: I_series = (V_in - V_Z)/R_s, I_L = V_Z/R_L, I_Z = I_series - I_L, P_Z = V_Z I_Z; otherwise the Zener is off and I_Z = 0. | trap: Taking I_Z equal to the series current (ignoring the load), or assuming breakdown without checking that the load voltage would exceed V_Z.
  variants: Zener current with a load; load current and load resistance from I_Z = k I_L; minimum and maximum Zener current as the input varies; power dissipated in the Zener; ammeter reading with a Zener in a mixed network; hard: extra resistors around the Zener: check breakdown with the open-circuit voltage first, then the power
  anchor: pyq-jm-2025-04-07-s1-phy-10 (medium, 2025, picture)
- **SE32 Zener safe operation: series resistor or load range from the rating** (level 2-4, real E/M/H 2/1/1, n=4, 2019-26: 4, last 2026, imp 3.237, picture yes 75%: Zener regulator with series resistor and load)
  idea: The Zener must stay between breakdown and its maximum current I_ZM = P_max/V_Z: use the worst case (highest input, no or largest load) to get the minimum safe series resistor, or the load range that keeps it regulating. | trap: Using the lowest input or a loaded case for the safe resistor; forgetting I_max = P/V_Z.
  variants: minimum protective series resistance from V_Z, P_max and the supply (easy, asked twice in 2026); safe R_s for a fluctuating input; hard: ratio of maximum to minimum load resistance with I_ZM given
  anchor: pyq-jm-2022-06-28-s2-phy-22 (hard, 2022, picture)

### Zener diode: reverse breakdown and I-V characteristic
- **SE18 Zener diode: heavy doping and reverse breakdown** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: A Zener is heavily doped on both sides, so its depletion layer is thin and the field strong; it works in reverse breakdown, where the voltage stays nearly constant while the current changes, which is why it regulates. | trap: Calling it lightly doped, or a forward-biased regulator.
  variants: doping of the p and n sides for Zener breakdown; choose the correct statement about a Zener
  anchor: jee-hostserver001-1ldnwyq76 (easy, 2023)

## Junction Transistor

### Transistor structure: n-p-n and p-n-p, emitter, base and collector
- **SE19 Structure of a transistor** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%) OUT OF SYLLABUS: Junction transistor removed from the NTA JEE Main syllabus from 2024 (Electronic devices now lists diodes, LED, photodiode, solar cell, Zener and logic gates only); no transistor question 2023-26.
  idea: Emitter heavily doped, base thin and lightly doped, collector wide; roles of the three regions | trap: Confusing which region is largest or most doped
  variants: statements on transistor construction

### Current gains alpha and beta: beta = alpha/(1 - alpha)
- **SE20 Alpha, beta and current relations** (level 1-2, real E/M/H 4/0/0, n=4, 2019-26: 4, last 2021, imp 1.311, picture no 0%) OUT OF SYLLABUS: Transistor current gains: transistor removed from the JEE Main syllabus from 2024.
  idea: alpha = Ic/Ie, beta = Ic/Ib, beta = alpha/(1-alpha), Ie = Ib + Ic | trap: Treating change in Ie as change in Ib
  variants: beta from alpha; alpha from change in currents; formula recognition

### Regions of operation: cut-off, active and saturation
- **SE21 Transistor operating regions** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture depends 50%: transistor circuit with Vbb, Vcc, Rb, Rc) OUT OF SYLLABUS: Transistor operating regions: transistor removed from the JEE Main syllabus from 2024.
  idea: Active: base-emitter forward, base-collector reverse; cut-off: no base current; saturation: both forward; use Ic = beta Ib and Vce = Vcc - IcRc | trap: Applying beta to a saturated transistor
  variants: amplifier needs active region; find base current and Vce for a given Vbb

### Transistor as a switch: Vin versus Vout and ON-OFF condition
- **SE22 Transistor as a switch** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Transistor as a switch: transistor removed from the JEE Main syllabus from 2024.
  idea: Switch uses cut-off (OFF) and saturation (ON) only | trap: Choosing the active region
  variants: regions used as a switch

### Common-emitter amplifier: voltage gain, power gain and phase
- **SE23 CE amplifier gains** (level 2-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2022, imp 1.229, picture depends 33%: transfer characteristic graph when asked) OUT OF SYLLABUS: CE amplifier gains: transistor amplifier removed from the JEE Main syllabus from 2024.
  idea: Current gain beta, voltage gain = beta*Rout/Rin, power gain = product, output is 180 degrees out of phase | trap: Ignoring the resistance ratio
  variants: voltage gain from signal and load; current gain from base change; transfer characteristic reading; power gain
- **SE24 Feedback and oscillator** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Feedback and oscillator: transistor oscillator removed from the JEE Main syllabus from 2024.
  idea: Positive feedback returns a portion of output to input; oscillator needs it | trap: Saying external input is required
  variants: meaning of feedback

### Common-emitter characteristics: input and output resistance, ac gain
- **SE25 CE input and output characteristics** (level 2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture yes 50%: output characteristic graph) OUT OF SYLLABUS: CE characteristics: transistor removed from the JEE Main syllabus from 2024.
  idea: Input resistance = dVbe/dIb, output resistance = dVce/dIc at fixed other variable; gain from graph slopes | trap: Using the wrong variable held constant
  variants: output resistance from curve; ac current gain from Ic-Vce lines

## Digital Electronics and Logic Gates

### Boolean algebra: De Morgan laws and the single gate equivalent to a circuit
- **SE26 Single gate equivalent to a combination** x2 (level 1-3, real E/M/H 3/10/0, n=14, 2019-26: 13, last 2026, imp 7.328, picture yes 100%: the gate combination)
  idea: Reduce a combination of gates (NAND/NOR/NOT) to one gate using De Morgan or truth-table check | trap: Forgetting a bubble or treating NAND as AND; mis-reading which inputs are inverted before the last gate.
  variants: NAND or NOR with joined inputs = NOT; NOT gates on the inputs of NAND/NOR give OR/AND (De Morgan); three-gate combination (e.g. NAND-only XOR, NOR-only AND); pick the circuit with the same output as a given one
  anchor: pyq-jm-2026-01-21-s1-q43 (medium, 2026, picture)

### Output of a combination of gates for given inputs
- **SE27 Trace a gate circuit: truth table or output for given inputs** x2 (level 1-4, real E/M/H 7/16/1, n=24, 2019-26: 24, last 2026, imp 17.29, picture yes 100%: the logic circuit (with LED/bulb when asked))
  idea: Push each input combination gate by gate, writing intermediate outputs, to get the full truth table, the output for a given input sequence, or the input that makes the output (LED/bulb) 1. | trap: Skipping an inversion in the middle; checking only one LED when both must glow; reading multi-bit inputs as one number instead of bit by bit.
  variants: choose the truth table of a 2-3 gate circuit; output Y for listed input pairs; missing entries X, Y in a truth table; inputs that make a bulb/LED glow, or Y = 0 only when; 4-bit binary inputs applied bit by bit (2026); hard: 4-input circuit, find the input word that lights the LED (2026)
  anchor: pyq-jm-2026-01-22-s2-q28 (medium, 2026, picture)
- **SE29 Boolean expression of a circuit, or circuit for an expression or truth table** (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 2.85, picture yes 75%: the gate circuit, or circuits as options)
  idea: Write the output gate by gate as a Boolean expression and simplify (De Morgan, A.A' = 0), or go backwards from an expression or truth table to the gate set that realises it. | trap: Misplacing a bar (A'B' vs (AB)'); not simplifying to the option's form.
  variants: output expression of a circuit that gives XOR (AB' + A'B) (hard); simplify a circuit's expression that collapses to 0 or AB; choose the circuit for a given truth table; hard: which gate set realises Y = AB'C + A'C' (counting AND/OR/NOT gates)
  anchor: jee-hostserver001-K4ghSQUMkqxYrQQIz7Xso (hard, 2019, picture)

### Gate action of switch, diode and LED circuits
- **SE30 Gates built from switches and diodes** (level 1-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2026, imp 1.987, picture yes 100%: the diode or switch circuit)
  idea: Diodes from the inputs to a common output with a resistor to ground act as OR; diodes from the output to the inputs with a pull-up act as AND; switches in series = AND, in parallel = OR (bulb/LED on = 1). | trap: Swapping OR and AND by misreading diode direction or which side the resistor/supply is on.
  variants: two-diode circuit as OR/AND gate (2026); diode gate from a table of input/output voltages; switch and LED gate
  anchor: pyq-jm-2022-07-25-s1-phy-20 (medium, 2022, picture)

### Output waveform of a gate for given input pulses
- **SE31 Output waveform of a gate** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2026, imp 1.987, picture yes 100%: the input pulse trains)
  idea: Draw output pulse by pulse using the gate's truth table | trap: Ignoring intervals where both pulses overlap or switch at the same instant; applying the wrong gate's truth table.
  variants: output pulse of a gate for input pulses
  anchor: pyq-jm-2026-04-08-s2-phy-45 (medium, 2026, picture)

## Ranked by importance

1. SE27 Trace a gate circuit: truth table or output for given inputs (17.29)
2. SE26 Single gate equivalent to a combination (7.328)
3. SE17 Zener regulator: currents and power in a given circuit (6.527)
4. SE14 Diode network: decide which diodes conduct, then solve (5.426)
5. SE15 Real diode with a fixed forward drop (Si 0.7 V, Ge 0.3 V, LED glow-in) (3.907)
6. SE32 Zener safe operation: series resistor or load range from the rating (3.237)
7. SE29 Boolean expression of a circuit, or circuit for an expression or truth table (2.85)
8. SE07 Photon energy and wavelength from a gap or level (2.607)
9. SE08 Working of LED, photodiode and solar cell: bias, doping, junction area (2.434)
10. SE30 Gates built from switches and diodes (1.987)
11. SE31 Output waveform of a gate (1.987)
12. SE11 Effect of bias on depletion layer, barrier and current (1.667)
13. SE35 Is the diode forward biased? Compare the terminal potentials (1.64)
14. SE09 I-V curves of diode, Zener, LED, photodiode and solar cell (1.312)
15. SE34 Depletion width with unequal doping (1.25)
16. SE10 Diffusion and drift at a p-n junction (1.024)
17. SE36 Fermi level in intrinsic, n-type, p-type semiconductors and metals (0.84)
18. SE18 Zener diode: heavy doping and reverse breakdown (0.84)
19. SE12 Barrier potential: field across the depletion layer and electron energy (0.819)
20. SE33 Output waveform of a diode or Zener circuit for a varying input (clipping) (0.672)
21. SE03 Temperature dependence of resistance (0.53)
22. SE13 Dynamic resistance: slope of the diode I-V curve (0.41)
23. SE04 Conductivity and drift current (0.355)
24. SE16 Rectifier action: conducting diodes, output frequency and filtering (0.337)
25. SE05 Mass-action law n_e n_h = n_i^2 (0.328)
26. SE06 Doping: donors, acceptors and majority carriers (0.328)
27. SE01 Energy bands: origin and classification of solids by band gap (0.043)
