# Alternating Current (Physics): type map, 39 types

Real JEE Main 2019-26: 131 questions, easy/medium/hard 59/37/5 %, pictures 48%. Anchors (38 types): 55/37/8 %. In scope 39 types, 10 asked twice -> 49 questions if every type is asked; pictures: yes 13 types, depends 10.

Reviewer verdict: major fixes. Merged LR/RC into series LCR (AC10->AC12), heating into off-resonance power (AC24->AC23), steady LR energy into growth (AC36->AC35). Moved resonance-power Q031/051/053 to AC19 (Z = R), Q136 to AC02, Q077 to AC12, Q061 (equal power -> equal |X|) to AC23. AC16 rebuilt as parallel branches: I believe Q087's answer is 0 A (R in series with an LC tank); teacher should check the figures of Q037/Q087/Q061. Added AC41 (rms by integration, Q145) and AC42 (transformer losses, syllabus). Unsure on syllabus: LC oscillations, Q-factor/bandwidth, damped analogy, LR/RC transients and parallel circuits are not in the 2024+ NTA text but are still asked (LC and LR in 2026), so kept. Transient tags may belong to EMI/capacitor chapters. Figures were not visible.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## AC voltage, current and rms values

### Equation of an alternating current: peak, frequency, phase and time to reach a value
- **AC01 Time for an AC to go between two instantaneous values** x2 (level 1-2, real E/M/H 3/2/0, n=5, 2019-26: 5, last 2024, imp 2.115, picture no 0%)
  idea: Write i = I0 sin(wt), turn each instantaneous value into a phase angle (rms = pi/4 from the peak, half-peak = pi/6 from zero) and divide the phase change by w; peak to rms is T/8, zero to peak is T/4. | trap: Taking the 100*pi in the equation as the frequency in Hz; using T/4 for peak-to-rms; measuring from zero when the question starts at the maximum.
  variants: maximum to rms value (T/8) for a 50 Hz supply; zero to peak (T/4) from i = I0 sin(wt); half of the peak to the peak (T/6)
  anchor: jee-hostserver001-1lsg5jie1 (medium, 2024)

### Average and rms value of a sinusoidal current or voltage
- **AC02 Peak, rms, mean and frequency of a sinusoidal AC; meter and rating values** (level 1, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2025, imp 2.007, picture no 0%)
  idea: For a sinusoid rms = peak/sqrt2 and f = w/2pi; ratings and AC meters give rms; the mean over a full cycle is zero, which is why a DC (moving-coil) meter cannot read AC. | trap: Treating the rated 220 V as the peak; reading w as f; thinking a DC ammeter shows the rms value.
  variants: rms value and frequency read from i = I0 sin(wt); peak current of a bulb rated P watt, V volt; why a DC ammeter cannot measure AC
  anchor: jee-hostserver001-m9gxgeik (easy, 2025)

### RMS value of mixed and non-sinusoidal waveforms
- **AC03 RMS of DC plus sine** (level 2, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2025, imp 1.968, picture no 0%)
  idea: For i = I_dc + I1 sin(wt): I_rms^2 = I_dc^2 + I1^2/2 (cross term averages to zero) | trap: Adding rms values directly, or taking I_dc + I1/sqrt2
  variants: DC offset + sine; offset given as sqrt number, answer a whole number
  anchor: jee-hostserver001-m9e5j7v1 (medium, 2025)
- **AC04 RMS or amplitude of two same-frequency sinusoids added (sin + cos, phase-shifted emfs)** (level 2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 1.655, picture no 0%)
  idea: Same-frequency sinusoids add as phasors: I1 sin wt + I2 cos wt is one sinusoid of amplitude sqrt(I1^2 + I2^2), so I_rms = sqrt((I1^2 + I2^2)/2); two emfs with phase difference phi give amplitude sqrt(E1^2 + E2^2 + 2E1E2 cos phi). | trap: Adding amplitudes, (I1 + I2)/sqrt2, or dropping the factor 1/2.
  variants: i = I1 sin wt + I2 cos wt: rms current or hot-wire ammeter reading; two emfs of the same frequency and a phase difference in series: resultant peak or rms
  anchor: jee-hostserver001-m6ulvdsr (medium, 2025)
- **AC41 RMS or mean of a non-sinusoidal waveform by integrating over its period** (level 2-3, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture depends 100%: current-time graph of the waveform (ramp, square, triangular, rectified))
  idea: I_rms = sqrt((1/T) x integral of i^2 dt) over the stated interval (mean = (1/T) x integral of i dt); for a piecewise wave add i^2 x duration of each piece; peak/sqrt2 holds only for a full sinusoid. | trap: Using peak/sqrt2 for a ramp or square wave; averaging i instead of i^2; forgetting the zero half of a half-wave rectified wave.
  variants: ramp i = i0 t/T from 0 to T: i0/sqrt3; square or piecewise-constant wave read from a graph; half-wave rectified sine: rms I0/2, mean I0/pi; mean of a sine over half a cycle 2I0/pi (zero over a full cycle); triangular wave: i0/sqrt3
  anchor: pyq-jm-2026-01-28-s1-q26 (easy, 2026, picture)

## Reactance and phase relations

### Phase of current and voltage, and phasor diagrams
- **AC05 Phase of V and I in R, L, C: which element, which leads** x2 (level 1-2, real E/M/H 3/1/0, n=5, 2019-26: 4, last 2024, imp 1.632, picture depends 25%: phasor diagram drawn in options)
  idea: R: in phase; L: current lags V by pi/2; C: current leads V by pi/2; match a phase or phasor picture to the element | trap: Reversing lead and lag (ELI the ICE man)
  variants: match list of phase differences; phasor diagram for a capacitor; which elements cannot give a pi/2 phase; instantaneous i = 0 when v is max
  anchor: jee-hostserver001-lv0vxltl (medium, 2024)
- **AC08 Phase difference between two points of an RC/bridge network** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: the bridge circuit shown with R and C)
  idea: Find the phase of each branch voltage (tan phi = 1/(wRC) etc.); the phase between two nodes is the difference of those phases | trap: Taking the phase across the whole branch instead of the node-to-node potential
  variants: V_B - V_A in an RC bridge, find the frequency for 90 deg
  anchor: pyq-jm-2025-04-07-s1-phy-21 (hard, 2025, picture)

### Inductive and capacitive reactance in a purely inductive or capacitive circuit
- **AC06 Reactance of a pure L or C: X, current, effect of f** x2 (level 1-2, real E/M/H 7/2/0, n=9, 2019-26: 9, last 2024, imp 4.5, picture yes 67%: AC source with a single inductor or capacitor (decorative: values are in the text))
  idea: X_L = wL rises with f, X_C = 1/(wC) falls with f; I = V/X with V and I both peak or both rms; in a pure L the current lags by pi/2, in a pure C it leads, so i(t) or v(t) is the other written with a pi/2 shift. | trap: Using f instead of w; confusing peak and rms; halving f gives the wrong direction for X_C
  variants: peak or rms current from the emf equation and L or C; given V across L, find the current; effect of halving f, or of a dielectric in the capacitor, on the current or the glow of a series bulb; write v(t) across L from i(t) (phase +pi/2); source voltage is zero when the current is at its peak; graph of X_L or X_C against f (line vs hyperbola)
  anchor: pyq-jm-2022-06-24-s1-phy-24 (medium, 2022, picture)

### Dimensions of L/R, RC, sqrt(LC) and reactance ratios
- **AC07 Dimensions of L/R, RC, sqrt(LC), X/R** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: L/R and RC are times, sqrt(LC) is time, X_L/R and X_C/R are dimensionless, L/C is (resistance)^2 | trap: Treating L/C as time
  variants: which expression is not a time; which ratio is dimensionless
  anchor: jee-hostserver001-1ldpm229z (easy, 2023)

## Series LCR circuit

### Voltages across R, L and C: voltmeter readings and unknown components
- **AC09 Voltmeter readings: V_R, V_L, V_C and the unknown component** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2024, imp 1.287, picture depends 50%: circuit with voltmeters/values)
  idea: Component voltages add as phasors: V = sqrt(V_R^2 + (V_L - V_C)^2); a voltmeter reads rms; use V_R to get I | trap: Adding V_R + V_L + V_C arithmetically; V_L and V_C are opposite so they subtract
  variants: equal V on L, C, R then V across LC; given V_R find L; V across C in a given circuit
  anchor: pyq-jm-2024-04-05-s1-phy-28 (medium, 2024, picture)

### Series LCR circuit: impedance, current amplitude and phase angle
- **AC12 Series LCR, LR or RC circuit: impedance, current amplitude and phase angle** x2 (level 2-3, real E/M/H 5/8/0, n=13, 2019-26: 13, last 2025, imp 5.261, picture yes 69%: series circuit with values written only on the figure, or circuit options for the pi/4 question)
  idea: Z = sqrt(R^2 + (X_L - X_C)^2), dropping the missing reactance for LR or RC; I = V/Z; tan phi = (X_L - X_C)/R and its sign says whether the current lags (inductive) or leads (capacitive). | trap: Adding R + X or X_L + X_C; using f for w; mixing peak and rms; getting lead and lag the wrong way; missing that X_L = X_C leaves Z = R.
  variants: current and phase for given R, L, C, w (peak or rms source); LR or RC only: current and phase; pick the circuit that gives phi = pi/4; find C (or L) for a stated phase such as current leading by 45 deg; current amplitude at a stated fraction of w0 (find w0 first); element X in phase and element Y lagging by pi/2 on the same source: current with both in series; LC with no R: current equation with the pi/2 shift; peak current and resonant frequency of a circuit given only in a figure
  anchor: pyq-jm-2022-06-25-s2-phy-29 (medium, 2022, picture)

### Series LR and RC circuits in AC: impedance, current and phase angle
- **AC11 Real coil: R from DC, L from AC** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 50%)
  idea: DC current gives R = V/I; AC current gives Z = V/I; then X_L = sqrt(Z^2 - R^2) and L = X_L/w, or P = I^2 R | trap: Using AC Z as R; forgetting that the coil resistance dissipates the power
  variants: DC and AC readings to find L; DC then AC to find power dissipated
  anchor: jee-hostserver001-lvc57i2g (medium, 2024, picture)
- **AC13 Device rated for low V and I run through a series dropper** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.517, picture no 0%)
  idea: Device R = V_rated^2/P, I_rated = P/V; the dropper must take V_supply minus V_device in the right phase: capacitor/inductor need Z = sqrt(Z_total^2 - R^2) so the voltage drops add as phasors | trap: Subtracting voltages arithmetically for a capacitor dropper
  variants: arc lamp on 220 V via a series choke: find L; hard: lamp rated P, V on a 200 V supply through a series capacitor; V_lamp and V_C add as phasors, find C (answer in x); series resistor vs choke: which wastes power
  anchor: jee-hostserver001-1l6jj63xi (hard, 2022)

### Effect of source frequency on impedance, current and nature of a series circuit
- **AC14 Series circuit behaviour at very low or very high frequency** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.737, picture yes 100%: circuit with several L, C, R branches)
  idea: At w -> infinity an inductor is open and a capacitor is short; at w -> 0 a capacitor is open, an inductor is short; reduce the figure circuit with these limits | trap: Treating L as short at high frequency
  variants: effective impedance of a multi-branch network at very high frequency; hard: current from the source in a multi-branch network at very high frequency (C shorts, L opens); very low frequency or DC: C open, L short
  anchor: pyq-jm-2021-08-31-s2-q28 (medium, 2021, picture)
- **AC15 Nature of a series LCR circuit below and above resonance (I or Z against w)** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture depends 100%: I vs w resonance curve)
  idea: Below w0, X_C > X_L so the circuit is capacitive (current leads); above w0 it is inductive; as w rises the current rises, peaks at w0 and falls, and Z is least (= R, never zero) at w0. | trap: Swapping which side of w0 is capacitive; saying Z = 0 or power factor 0 at resonance.
  variants: statements on the I vs w resonance curve; two statements on current vs frequency and power factor at resonance; Z vs w graph is U-shaped with minimum R
  anchor: jee-hostserver001-1lgrjkmq5 (easy, 2023, picture)

### Parallel branches and parallel LC resonance
- **AC16 Parallel AC branches: phasor sum of branch currents; parallel LC at resonance** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.737, picture yes 100%: the parallel network with element values)
  idea: In parallel branches the voltage is common and the branch currents add as phasors (ideal I_L and I_C are opposite, I_R is at 90 deg to both); at parallel L-C resonance the tank draws no current, so a resistor in series with it carries none. | trap: Adding branch currents arithmetically; treating a parallel LC at resonance like a series one (I = V/R) instead of zero current.
  variants: hard: R in series with a parallel L-C tank at resonance: current through R is zero; hard: R-C and R-L (or ideal L and C) branches in parallel on one source: line current from the phasor sum
  anchor: pyq-jm-2022-06-26-s1-phy-29 (hard, 2022, picture)

## Resonance in series LCR circuits

### Resonant frequency and tuning: ω0=1/√(LC)
- **AC17 Resonance condition: find missing L, C or f for maximum current/power** x2 (level 1-2, real E/M/H 11/4/0, n=16, 2019-26: 15, last 2026, imp 9.131, picture depends 40%: series LCR with some values written only on the figure)
  idea: At resonance X_L = X_C so w0 = 1/sqrt(LC); 'maximum current', 'maximum power', 'current in phase with emf', 'minimum impedance' all mean this | trap: Using f for w; units (mH, microF); asking R for the answer
  variants: find C for given L and f (maximum current or maximum average power); find f or w0 for given L and C; find L for minimum impedance (telegraph line: capacitance per km x length); how f0 changes when L and C are scaled, or when a capacitor is added in series; keep f0 fixed when C changes; X_L (= X_C = sqrt(L/C)) at resonance; w of the source read from V = V0 sin(wt) at maximum current, then C
  anchor: pyq-jm-2026-04-05-s2-q48 (easy, 2026)
- **AC18 Tuning and applications of resonance (radio wavelength, metal detector)** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: Tuning = matching w0 to the wave f = c/lambda; metal detectors and radios work by resonance | trap: Using wavelength directly as frequency
  variants: radio tuned to lambda, find L; metal detector principle
  anchor: jee-hostserver001-1l6f4u1ke (easy, 2022)

### At resonance: Z = R, maximum current and power
- **AC19 Series LCR at resonance: Z = R, so I = V/R and P = V^2/R** x2 (level 1-2, real E/M/H 7/1/0, n=8, 2019-26: 8, last 2025, imp 4.287, picture depends 25%: series LCR circuit sketch (decorative: values are in the text))
  idea: At resonance X_L and X_C cancel: Z = R, the current is in phase with the emf and is largest (V/R), the power factor is 1 and the power is V_rms^2/R; R sets the height of the peak, not its position. | trap: Building Z from the given L and C at resonance; using peak V in V^2/R; thinking R shifts w0 or that the current becomes infinite.
  variants: power at resonance from V (peak given) and R, with L and C as distractors; R from the power drawn at resonance; R doubled or halved: new current amplitude; current in phase with the emf: amplitude V0/R; statements: maximum current and power at resonance; a resistor alone never draws less current than the LCR
  anchor: jee-hostserver001-m6rp63n1 (easy, 2025)

### Voltages at resonance and quality factor Q
- **AC20 Voltage across L or C at resonance; quality factor Q** (level 1-2, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2021, imp 0.929, picture depends 33%: series LCR circuit with values (also given in the text))
  idea: Q = w0 L/R = 1/(w0 R C) = V_L/V_R; V_L = V_C = Q V at resonance; Q scales with L and 1/R | trap: Taking V_L = V_R; not using the resonant w
  variants: V across L from V_R; Q from R, L, C; Q when L and R change
  anchor: pyq-jm-2021-02-24-s1-q26 (easy, 2021)

### Bandwidth, half-power frequencies and sharpness of resonance
- **AC21 Bandwidth and sharpness of resonance** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 50%)
  idea: Half-power frequencies where I = I_max/sqrt2; bandwidth = w2 - w1 = R/L; larger R means broader, less sharp | trap: Thinking bandwidth narrows with larger R
  variants: bandwidth from the two half-power frequencies, find R/L or Q; effect of increasing R on bandwidth
  anchor: jee-hostserver001-1l6mbcsqo (easy, 2022, picture)

## Power in AC circuits

### Average power in a series AC circuit: P=Vrms Irms cosφ
- **AC22 Average power from instantaneous v(t) and i(t)** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2024, imp 1.448, picture no 0%)
  idea: P_avg = (V0 I0 / 2) cos phi with phi the phase between the two given equations; average over a cycle | trap: Using peak product without the half; using sin instead of cos; mA units
  variants: V = V0 sin wt, I = I0 sin(wt + phi): average power; power in one cycle for given e and i (mA units); wattless component I_rms sin phi from the same two equations
  anchor: jee-hostserver001-jaoe38c1lsd7vbge (easy, 2024)
- **AC23 Average power in a series circuit off resonance: P = I_rms^2 R; energy and heating over time** x2 (level 2-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2025, imp 2.44, picture yes 80%: two circuits drawn side by side (equal-power form); otherwise the values are in words)
  idea: Only R dissipates: find Z, then P = I_rms^2 R = V_rms^2 R/Z^2; energy in time t is P t and heats the resistor (m s dT = P t); two circuits on the same source draw equal power when their Z (so their |X|) are equal. | trap: Using V^2/R when the circuit is not at resonance; using peak values; using V I without cos phi.
  variants: P from R, X_L, X_C and a peak or rms source; energy dissipated in a given time; time for the resistor to heat by a given dT; hard: two circuits (RC and RL) draw equal average power: equal |X|, solve for w
  anchor: jee-hostserver001-m9ej4rlu (medium, 2025, picture)

### Power factor and wattless current
- **AC25 Power factor: cos phi = R/Z** (level 2, real E/M/H 4/1/0, n=6, 2019-26: 5, last 2026, imp 4.112, picture yes 100%: series circuit values)
  idea: Power factor = R/Z = R/sqrt(R^2+(X_L-X_C)^2); depends on w; lagging or leading | trap: Using X/R; ignoring that w changes with f
  variants: R and L series PF in terms of w; PF from X_L, X_C, R; frequency changed, new PF; PF at resonance; given P, V, PF find ...
  anchor: pyq-jm-2026-01-24-s1-q28 (easy, 2026, picture)
- **AC27 Wattless current: when average power is zero** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2023, imp 1.331, picture yes 67%: simple AC circuit sketch with a pure L or C (statement form))
  idea: Pure L or C (phi = 90 deg): cos phi = 0, I is wattless, average power zero; resonance does not need both an L and a C 'only' | trap: Confusing zero reactance with zero power; thinking resonance happens with one reactive element
  variants: wattless current means a pure L or C; statements on reactance zero / average power; pure capacitor and resonance statements
  anchor: jee-hostserver001-1l5aknwm4 (easy, 2022, picture)

## Series LCR circuit

### Changing, adding or removing a component: new current, impedance and phase
- **AC26 Add or remove an element: new power factor, current or phase** x2 (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2022, imp 1.327, picture yes 100%: series circuit before and after the element is added or removed (values in the text))
  idea: State the old Z and phi, then recompute with the new element; removal of C or L leaves an LR or RC circuit whose phase gives X in terms of R | trap: Keeping the old Z; mis-reading the 45 deg phase as X = 0
  variants: LR with X_L = R, add C so X_C = X_L: ratio of power factors; X_L = 3R then add C with X_C = 2R: new/old power factor; remove C (45 deg lag) or remove L (45 deg lead): find the current; capacitor that brings the power factor to 1, from P, V and the old power factor
  anchor: pyq-jm-2022-07-26-s1-phy-07 (medium, 2022, picture)

## Transformers, generators and AC devices

### Ideal transformer: turns ratio, voltage and current
- **AC28 Ideal transformer: turns ratio, voltages, currents, power** x2 (level 1-2, real E/M/H 5/1/0, n=6, 2019-26: 6, last 2024, imp 2.739, picture no 17%: transformer drawn with load/resistors)
  idea: V_s/V_p = N_s/N_p, I_s/I_p = N_p/N_s, P_in = P_out for ideal; a load's power gives currents; secondary voltage drop across series resistors by the divider | trap: Inverting the ratio; using DC; ignoring the divider in the secondary
  variants: V, N, and output power to find I; number of houses/loads on the secondary; rectifier source DC output; secondary resistors give a divider output
  anchor: jee-hostserver001-jaoe38c1lscp19dg (easy, 2024)

### Efficiency and energy losses of a real transformer
- **AC29 Real transformer: efficiency and transmission losses** (level 2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 0.85, picture no 0%)
  idea: eta = P_out/P_in = V_s I_s/(V_p I_p); use it to get the missing current | trap: Taking efficiency as 100%
  variants: input V, N, I_p, eta given find I_s
  anchor: jee-hostserver001-1lsg6y28g (easy, 2024)
- **AC42 Energy losses in a real transformer and power transmission at high voltage** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Each loss has its own cause and cure: copper (I^2 R) loss - thick wires; eddy currents - laminated core; hysteresis - soft-iron core; flux leakage - windings on one another; sending power at high V makes I small, so line loss I^2 R falls as 1/V^2. | trap: Saying lamination cuts hysteresis loss; thinking a step-up transformer increases power; taking line loss as growing with V.
  variants: match each loss to its cure (laminated core = eddy currents); line-loss ratio when the transmission voltage is raised n times; why step up for transmission and step down for use

### AC generator: emf of a rotating coil
- **AC30 AC generator: emf of a rotating coil** (level 2, real E/M/H 1/1/0, n=3, 2019-26: 2, last 2023, imp 1.036, picture no 0%)
  idea: e = N B A w sin(wt), peak = NBAw (w = 2 pi n); instantaneous value uses the angle between B and the normal, not the plane | trap: Using the angle with the plane (cos instead of sin); revolutions per minute to rad/s
  variants: maximum emf N B A w with rev/min converted to rad/s; instantaneous emf when the plane makes a given angle with B; peak current with the coil resistance; emf is zero when the flux is maximum; doubling the speed doubles both peak emf and frequency
  anchor: jee-hostserver001-ldqw2z2d (easy, 2023)

### AC devices: choke coil, rectifier and stabilizer
- **AC31 AC devices: choke coil, rectifier, transformer type** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 1.655, picture depends 33%: transformer symbol/figure)
  idea: A choke reduces current with no power loss (large L, small R); rectifier converts AC to DC; identify step-up, step-down or auto transformers | trap: Believing a choke wastes power like a resistor
  variants: match list of devices and uses; assertion-reason on a choke coil; type of transformer from the figure
  anchor: jee-hostserver001-8OGOKavxUO7OfLwZaI1klt2p82o (easy, 2021)

## LC and damped oscillations

### Energy in LC oscillations: exchange between electric and magnetic fields
- **AC32 LC oscillation: energy sharing between C and L** (level 2, real E/M/H 0/1/0, n=4, 2019-26: 1, last 2026, imp 1.459, picture no 0%)
  idea: Total energy fixed: U = Q^2/2C = L I^2/2 + q^2/2C; equal sharing at q = Q/sqrt2; time from the phase of q = Q cos wt | trap: Using q = Q/2; mixing the time with T/4
  variants: charge when energy is equally shared; time at which energy is equally shared; current when V across C is half
  anchor: pyq-jm-2026-01-21-s2-q39 (medium, 2026)

### LC oscillations: charge, current and frequency
- **AC33 LC oscillation: frequency, maximum current and charge** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.562, picture yes 67%: charged capacitor connected across an inductor (values in the text))
  idea: w = 1/sqrt(LC); I_max = Q w = V sqrt(C/L); q = Q cos wt | trap: Using f for w; units micro/milli
  variants: maximum current from a charged C and an L; frequency or period of oscillation; maximum current from maximum charge; q and i are pi/2 apart (q-t and i-t graphs)
  anchor: jee-hostserver001-jaoe38c1lsf15ms4 (easy, 2024, picture)

### Damped and forced oscillations: damping, amplitude decay and driven resonance
- **AC34 Damped and driven LCR oscillator analogy** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: LCR = mass-spring: L - m, R - b, 1/C - k; damping makes amplitude decay; resonance is driven oscillation at w0 | trap: Confusing which element plays the damping role
  variants: which of R, L, C matches the damping constant
  anchor: jee-hostserver001-daWQCwZz5379riDFnM7k9k2k5dolaqg (easy, 2020)

## Induction and transient currents

### Growth of current in an LR circuit
- **AC35 LR circuit on a DC source: growth of current, time constant and energy stored** x2 (level 1-3, real E/M/H 1/4/0, n=6, 2019-26: 5, last 2026, imp 2.666, picture yes 60%: LR circuit with switch and resistors (needed for the multi-resistor form))
  idea: I = (E/R_total)(1 - e^(-t/tau)) with tau = L/R_total; V_L = E e^(-t/tau); after a long time L is a plain wire so I = E/R and U = L I^2/2; an energy fraction 1/n needs I = I_max/sqrt(n). | trap: Leaving the battery or coil resistance out of tau; using the current fraction for an energy fraction; using the growth formula when 'after a long time' is asked.
  variants: time to reach 50% or 80% of the final current; time for the stored energy to reach 1/n of its maximum; V_L at a given current or time; ratio of V_L at two currents; energy stored at the steady current; inductor in a two-resistor network: current at a time
  anchor: jee-hostserver001-1lgsxsb8o (easy, 2023)

### Decay of current in an LR circuit
- **AC37 LR decay after the source is removed** (level 2-3, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.396, picture depends 100%: switch moved between points A, B, C)
  idea: I = I0 e^{-t/tau}; just after switching, inductor current continues and the voltage on R equals the current x R | trap: Using the growth formula; sign of V across L
  variants: ratio of V_R to V_L at t = L/R; current after a given time
  anchor: jee-hostserver001-1krumw6ux (easy, 2021, picture)

### Charging and discharging of a capacitor through a resistor (RC circuit)
- **AC38 RC charging and discharging: time constant and charge** (level 2-3, real E/M/H 1/0/0, n=3, 2019-26: 1, last 2021, imp 0.418, picture depends 100%: RC circuit with switch)
  idea: q = CV(1 - e^{-t/RC}) charging, q = q0 e^{-t/RC} discharging; I = (q0/RC) e^{-t/RC}; time to a given voltage uses ln | trap: tau = RC read as time to full charge; mixing log base
  variants: R for a neon bulb to light after 5 s; charge at t = 2 tau; current through R at t = 0; energy statements about the battery work and heat
  anchor: pyq-jm-2021-03-18-s1-q26 (easy, 2021, picture)
- **AC39 RC differentiator/integrator: output wave for a square-wave input** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture yes 100%: input and output wave patterns in options)
  idea: Charge and discharge exponentials across C produce a curved wave shape that depends on tau compared with the period | trap: Picking a perfect square output
  variants: output wave across R or C for a square-wave input
  anchor: pyq-jm-2021-03-16-s1-q08 (medium, 2021, picture)

### Initial and final behaviour of circuits with inductors and capacitors on switching
- **AC40 Switching moments: current at t = 0 and t = infinity** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2021, imp 0.684, picture yes 100%: the circuit with switch and resistors)
  idea: At t = 0 an inductor is an open circuit (current stays as it was) and a capacitor a short; at t = infinity the inductor is a short and the capacitor an open circuit; reduce the network | trap: Applying the steady-state rules at t = 0
  variants: i at t = 0 and infinity for a given network; key closed: current through battery; potential drop right after the switch is thrown to the other terminal
  anchor: jee-hostserver001-nH2aE2MWNH3oD5egKk1klrymbpp (medium, 2021, picture)

## Ranked by importance

1. AC17 Resonance condition: find missing L, C or f for maximum current/power (9.131)
2. AC12 Series LCR, LR or RC circuit: impedance, current amplitude and phase angle (5.261)
3. AC06 Reactance of a pure L or C: X, current, effect of f (4.5)
4. AC19 Series LCR at resonance: Z = R, so I = V/R and P = V^2/R (4.287)
5. AC25 Power factor: cos phi = R/Z (4.112)
6. AC28 Ideal transformer: turns ratio, voltages, currents, power (2.739)
7. AC35 LR circuit on a DC source: growth of current, time constant and energy stored (2.666)
8. AC23 Average power in a series circuit off resonance: P = I_rms^2 R; energy and heating over time (2.44)
9. AC01 Time for an AC to go between two instantaneous values (2.115)
10. AC02 Peak, rms, mean and frequency of a sinusoidal AC; meter and rating values (2.007)
11. AC03 RMS of DC plus sine (1.968)
12. AC04 RMS or amplitude of two same-frequency sinusoids added (sin + cos, phase-shifted emfs) (1.655)
13. AC31 AC devices: choke coil, rectifier, transformer type (1.655)
14. AC05 Phase of V and I in R, L, C: which element, which leads (1.632)
15. AC33 LC oscillation: frequency, maximum current and charge (1.562)
16. AC32 LC oscillation: energy sharing between C and L (1.459)
17. AC22 Average power from instantaneous v(t) and i(t) (1.448)
18. AC27 Wattless current: when average power is zero (1.331)
19. AC26 Add or remove an element: new power factor, current or phase (1.327)
20. AC09 Voltmeter readings: V_R, V_L, V_C and the unknown component (1.287)
21. AC11 Real coil: R from DC, L from AC (1.28)
22. AC41 RMS or mean of a non-sinusoidal waveform by integrating over its period (1.25)
23. AC30 AC generator: emf of a rotating coil (1.036)
24. AC08 Phase difference between two points of an RC/bridge network (1.0)
25. AC20 Voltage across L or C at resonance; quality factor Q (0.929)
26. AC07 Dimensions of L/R, RC, sqrt(LC), X/R (0.922)
27. AC15 Nature of a series LCR circuit below and above resonance (I or Z against w) (0.922)
28. AC29 Real transformer: efficiency and transmission losses (0.85)
29. AC14 Series circuit behaviour at very low or very high frequency (0.737)
30. AC16 Parallel AC branches: phasor sum of branch currents; parallel LC at resonance (0.737)
31. AC18 Tuning and applications of resonance (radio wavelength, metal detector) (0.737)
32. AC21 Bandwidth and sharpness of resonance (0.737)
33. AC40 Switching moments: current at t = 0 and t = infinity (0.684)
34. AC13 Device rated for low V and I run through a series dropper (0.517)
35. AC38 RC charging and discharging: time constant and charge (0.418)
36. AC37 LR decay after the source is removed (0.396)
37. AC39 RC differentiator/integrator: output wave for a square-wave input (0.328)
38. AC34 Damped and driven LCR oscillator analogy (0.262)
39. AC42 Energy losses in a real transformer and power transmission at high voltage (0)
