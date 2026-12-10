# Builds modern_physics_chapter_test.json (the question data lives here). Run: python3 build_json.py
# Adapted from tests/permutations-combinations/build_json.py (same mcq()/num() helpers and output fields).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = []
def mcq(types, level, shape, ideas, q, opts, ans, sol, oi):
    Q.append(dict(kind='mcq', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  options=dict(zip('ABCD', opts)), answer=ans, worked_solution=sol, option_ideas=oi))
def num(types, level, shape, ideas, q, ans, sol, slips):
    Q.append(dict(kind='numerical', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  answer_int=ans, worked_solution=sol, slip_answers=[dict(value=v, idea=i) for v, i in slips]))

# ---------------- MCQ: Dual nature ----------------
mcq(['DN01'], 2, 'single', ['photon energy E = hc/lambda; energy bookkeeping adds energies, not wavelengths'],
 r"An atom at rest absorbs a photon of wavelength $310\ \mathrm{nm}$ and then returns to its original state by emitting two photons one after the other. The first emitted photon has wavelength $496\ \mathrm{nm}$. Neglect recoil. The wavelength of the second emitted photon is close to (take $hc = 1240\ \mathrm{eV\,nm}$)",
 [r'$186\ \mathrm{nm}$', r'$191\ \mathrm{nm}$', r'$806\ \mathrm{nm}$', r'$827\ \mathrm{nm}$'], 'D',
 r"1. Absorbed: $E = 1240/310 = 4.0\ \mathrm{eV}$. First emitted: $1240/496 = 2.5\ \mathrm{eV}$. 2. Energy is conserved, so the second photon carries $4.0 - 2.5 = 1.5\ \mathrm{eV}$. 3. $\lambda = 1240/1.5 \approx 827\ \mathrm{nm}$.",
 {'A': r'subtracted the wavelengths ($496 - 310$) instead of the energies', 'B': r'added the two photon energies ($4.0 + 2.5 = 6.5\ \mathrm{eV}$) instead of subtracting', 'C': r'added the wavelengths ($310 + 496$)'})
mcq(['DN03'], 3, 'single', ['force = rate of momentum transfer: P/c for the absorbed part, 2P/c for the reflected part'],
 r"A parallel beam of light of power $60\ \mathrm{W}$ falls normally on a flat surface. The surface absorbs $40\%$ of the light and reflects the remaining $60\%$ straight back. The force exerted by the light on the surface is ($c = 3\times10^{8}\ \mathrm{m\,s^{-1}}$)",
 [r'$2.0\times10^{-7}\ \mathrm{N}$', r'$2.4\times10^{-7}\ \mathrm{N}$', r'$3.2\times10^{-7}\ \mathrm{N}$', r'$4.0\times10^{-7}\ \mathrm{N}$'], 'C',
 r"1. Absorbed part: $0.4\times60 = 24\ \mathrm{W}$ gives $F_1 = P/c = 24/(3\times10^8) = 0.8\times10^{-7}\ \mathrm{N}$. 2. Reflected part: $36\ \mathrm{W}$ reverses its momentum, $F_2 = 2P/c = 72/(3\times10^8) = 2.4\times10^{-7}\ \mathrm{N}$. 3. Total $F = 3.2\times10^{-7}\ \mathrm{N}$.",
 {'A': r'treated all the light as absorbed ($F = P/c$)', 'B': r'counted only the reflected part', 'D': r'treated all the light as reflected ($F = 2P/c$)'})
mcq(['DN06'], 3, 'single', ['a product of sinusoids = sum of components at (a+b) and (a-b)', 'the highest frequency component sets K_max; E = hbar omega'],
 r"The electric field of a light wave falling on a metal surface is $E = E_0 \sin\left(4.5\times10^{15}\,t\right)\cos\left(3.0\times10^{15}\,t\right)$ (SI units, $t$ in seconds). The work function of the metal is $1.5\ \mathrm{eV}$. Take $\dfrac{h}{2\pi} = 6.6\times10^{-16}\ \mathrm{eV\,s}$. The maximum kinetic energy of the emitted photoelectrons is",
 [r'$0.48\ \mathrm{eV}$', r'$1.47\ \mathrm{eV}$', r'$3.45\ \mathrm{eV}$', r'$29.6\ \mathrm{eV}$'], 'C',
 r"1. $\sin a\cos b = \frac12[\sin(a+b) + \sin(a-b)]$: the light contains $\omega_1 = 7.5\times10^{15}$ and $\omega_2 = 1.5\times10^{15}\ \mathrm{rad\,s^{-1}}$. 2. The fastest electrons come from the highest frequency: $E = \hbar\omega_1 = 6.6\times10^{-16}\times7.5\times10^{15} = 4.95\ \mathrm{eV}$. 3. $K_{max} = 4.95 - 1.5 = 3.45\ \mathrm{eV}$.",
 {'A': r'took $\omega = 3.0\times10^{15}$ of the cosine factor as the light frequency', 'B': r'took $\omega = 4.5\times10^{15}$ of the sine factor (missed that the product makes new frequencies)', 'D': r'used $E = h\omega$ (forgot that $\nu = \omega/2\pi$)'})
mcq(['DN10'], 2, 'single', ['intensity sets the number of photoelectrons; frequency alone sets K_max and V_0; no time lag'],
 r"Light of frequency $1.5\,\nu_0$ ($\nu_0$ = threshold frequency) falls on a photocathode. The intensity is then halved, the frequency staying the same. Consider the statements: I. The saturation photocurrent becomes half. II. The maximum kinetic energy of the photoelectrons becomes half. III. Electrons now leave the surface only after a longer delay. IV. The stopping potential does not change. The correct statements are",
 [r'I and IV only', r'I and II only', r'I, III and IV only', r'IV only'], 'A',
 r"1. Halving the intensity halves the number of photons per second, so half as many electrons: saturation current halves (I true). 2. Each electron still gets one photon of the same energy, so $K_{max}$ and $V_0$ do not change (II false, IV true). 3. Emission is instantaneous for any intensity above threshold frequency (III false).",
 {'B': r'thought $K_{max}$ depends on intensity', 'C': r'used the wave picture: weaker light needs time to build up energy', 'D': r'thought the photocurrent does not depend on intensity'})
mcq(['DN22'], 2, 'single', ['photon (particle) evidence vs wave evidence for light and for electrons'],
 r"Consider these observations: I. Light can be polarised. II. Electrons accelerated through $54\ \mathrm{V}$ and directed at a nickel crystal give a strong scattered beam at one particular angle. III. Below a certain frequency, light of any intensity ejects no electrons from a given metal. IV. The maximum kinetic energy of the photoelectrons increases linearly with the frequency of the incident light. The observations that need the photon (particle) picture of light are",
 [r'III only', r'III and IV only', r'II and III only', r'I and II only'], 'B',
 r"1. III: each electron takes the energy of one photon $h\nu$; if $h\nu < \phi$ no amount of light helps: photon picture. 2. IV: $K_{max} = h\nu - \phi$, linear in $\nu$ because each electron absorbs one photon of energy $h\nu$; the wave picture ties the energy to intensity, not frequency: photon picture. 3. I is a wave (transverse-wave) property of light; II is the Davisson-Germer result, the wave nature of electrons. So III and IV.",
 {'A': r'missed that the linear rise of $K_{max}$ with frequency also needs photons ($K_{max} = h\nu - \phi$)', 'C': r'took the Davisson-Germer result as photon evidence (it shows the wave nature of electrons)', 'D': r'swapped wave evidence and particle evidence'})
mcq(['DN08'], 3, 'single', ['K_max = E - phi: halving lambda more than doubles K_max', 'v_max proportional to sqrt(K_max), not to sqrt(photon energy)'],
 r"A metal has threshold wavelength $600\ \mathrm{nm}$. It is lit first by light of wavelength $400\ \mathrm{nm}$ and then by light of wavelength $200\ \mathrm{nm}$. The ratios $K_2/K_1$ of the maximum kinetic energies and $v_2/v_1$ of the maximum speeds of the photoelectrons (second light to first) are",
 [r'$2$ and $\sqrt{2}$', r'$4$ and $\sqrt{2}$', r'$4$ and $2$', r'$4$ and $4$'], 'C',
 r"1. $K = hc\left(\frac{1}{\lambda} - \frac{1}{\lambda_0}\right)$: $K_1 \propto \frac{1}{400} - \frac{1}{600} = \frac{1}{1200}$, $K_2 \propto \frac{1}{200} - \frac{1}{600} = \frac{4}{1200}$, so $K_2/K_1 = 4$. 2. $v \propto \sqrt{K}$, so $v_2/v_1 = 2$.",
 {'A': r'took $K_{max}$ proportional to photon energy (forgot the work function)', 'B': r'took the speed ratio as the square root of the photon-energy ratio', 'D': r'took speed proportional to kinetic energy'})
mcq(['DN05', 'DN13'], 4, 'chain', ['photon energy of a hydrogen transition', 'Einstein equation K_max = E - phi', 'radius in a magnetic field r = sqrt(2mK)/(eB)'],
 r"Light from the $n = 4 \to n = 2$ transition of hydrogen atoms ($E_n = -13.6/n^2\ \mathrm{eV}$) falls on a metal of work function $1.75\ \mathrm{eV}$. The fastest photoelectrons enter a uniform magnetic field of $1.0\times10^{-4}\ \mathrm{T}$ perpendicular to their velocity. The radius of their circular path is close to ($m_e = 9.0\times10^{-31}\ \mathrm{kg}$, $e = 1.6\times10^{-19}\ \mathrm{C}$)",
 [r'$2.1\ \mathrm{cm}$', r'$3.0\ \mathrm{cm}$', r'$4.3\ \mathrm{cm}$', r'$5.4\ \mathrm{cm}$'], 'B',
 r"1. Photon energy: $13.6\left(\frac14 - \frac1{16}\right) = 2.55\ \mathrm{eV}$. 2. $K_{max} = 2.55 - 1.75 = 0.80\ \mathrm{eV} = 1.28\times10^{-19}\ \mathrm{J}$. 3. $p = \sqrt{2mK} = \sqrt{2\times9.0\times10^{-31}\times1.28\times10^{-19}} = 4.8\times10^{-25}\ \mathrm{kg\,m\,s^{-1}}$. 4. $r = \frac{p}{eB} = \frac{4.8\times10^{-25}}{1.6\times10^{-19}\times10^{-4}} = 0.030\ \mathrm{m} = 3.0\ \mathrm{cm}$.",
 {'A': r'used $p = \sqrt{mK}$ (dropped the 2)', 'C': r'used the level energy $13.6/4 = 3.4\ \mathrm{eV}$ in place of the transition energy', 'D': r'forgot to subtract the work function'})
mcq(['DN14'], 2, 'single', ['lambda proportional to 1/sqrt(K): one third of lambda needs 9 times K'],
 r"An electron, initially at rest, is accelerated through a potential difference of $100\ \mathrm{V}$; its de Broglie wavelength is then $\lambda_1$. It is now accelerated further so that its de Broglie wavelength becomes $\lambda_1/3$. The additional potential difference is",
 [r'$125\ \mathrm{V}$', r'$200\ \mathrm{V}$', r'$800\ \mathrm{V}$', r'$900\ \mathrm{V}$'], 'C',
 r"1. $\lambda = h/\sqrt{2meV}$, so $\lambda \propto 1/\sqrt{V}$. 2. $\lambda_1/3$ needs $9$ times the energy: total $900\ \mathrm{V}$. 3. Additional $= 900 - 100 = 800\ \mathrm{V}$.",
 {'A': r'read "becomes $\lambda_1/3$" as "decreases by $\lambda_1/3$" ($\lambda = 2\lambda_1/3$)', 'B': r'took $\lambda \propto 1/V$', 'D': r'gave the total accelerating voltage, not the additional one'})
mcq(['DN15', 'DN16', 'DN17'], 4, 'contrast', ['same K: lambda proportional to 1/sqrt(m)', 'same V: K = qV, lambda proportional to 1/sqrt(mq)', 'same lambda: same p, K proportional to 1/m'],
 r"A deuteron (mass $2\,\mathrm{u}$, charge $+e$) and an alpha particle (mass $4\,\mathrm{u}$, charge $+2e$) are compared in three cases: (i) both have the same kinetic energy; (ii) both are accelerated from rest through the same potential difference; (iii) both have the same de Broglie wavelength. The values of $\lambda_d/\lambda_\alpha$ in (i), $\lambda_d/\lambda_\alpha$ in (ii) and $K_d/K_\alpha$ in (iii) are respectively",
 [r'$\sqrt{2},\ 2,\ 2$', r'$\sqrt{2},\ \sqrt{2},\ 2$', r'$\sqrt{2},\ 2,\ \frac12$', r'$2,\ 4,\ 2$'], 'A',
 r"1. (i) $\lambda = h/\sqrt{2mK}$: $\lambda_d/\lambda_\alpha = \sqrt{m_\alpha/m_d} = \sqrt{2}$. 2. (ii) $K = qV$: $\lambda \propto 1/\sqrt{mq}$, $\lambda_d/\lambda_\alpha = \sqrt{(4\times2)/(2\times1)} = 2$. 3. (iii) equal $\lambda$ means equal momentum; $K = p^2/2m$: $K_d/K_\alpha = m_\alpha/m_d = 2$.",
 {'B': r'ignored the charge in case (ii) (used the same-K result)', 'C': r'inverted case (iii): took $K$ proportional to $m$ at equal momentum', 'D': r'used $\lambda \propto 1/m$ in place of $1/\sqrt{m}$ in cases (i) and (ii)'})
mcq(['DN19'], 3, 'single', ['lambda gives momentum p = h/lambda', 'momentum is conserved as a vector in the sticking collision'],
 r"Two particles move at right angles to each other with de Broglie wavelengths $3.0\ \mathrm{pm}$ and $4.0\ \mathrm{pm}$. They collide and stick together. The de Broglie wavelength of the combined particle is",
 [r'$1.71\ \mathrm{pm}$', r'$2.4\ \mathrm{pm}$', r'$3.5\ \mathrm{pm}$', r'$5.0\ \mathrm{pm}$'], 'B',
 r"1. $p_1 = h/3$, $p_2 = h/4$ (in pm units), at right angles. 2. Momentum is conserved: $p = h\sqrt{\frac19 + \frac1{16}} = \frac{5h}{12}$. 3. $\lambda = h/p = 12/5 = 2.4\ \mathrm{pm}$.",
 {'A': r'added the momenta as if parallel ($1/\lambda = 1/3 + 1/4$)', 'C': r'averaged the two wavelengths', 'D': r'added the wavelengths as perpendicular vectors ($\sqrt{3^2+4^2}$)'})
mcq(['DN20'], 3, 'single', ['thermal (rms) lambda = h/sqrt(3mkT): equal lambda needs equal mT, T in kelvin'],
 r"Helium atoms (molar mass $4\ \mathrm{g\,mol^{-1}}$) moving with the rms speed of a gas at $27\,^{\circ}\mathrm{C}$ have the same de Broglie wavelength as neon atoms (molar mass $20\ \mathrm{g\,mol^{-1}}$) moving with the rms speed of a gas at temperature",
 [r'$-213\,^{\circ}\mathrm{C}$', r'$5.4\,^{\circ}\mathrm{C}$', r'$60\,^{\circ}\mathrm{C}$', r'$1227\,^{\circ}\mathrm{C}$'], 'A',
 r"1. $\lambda = h/\sqrt{3mkT}$: equal $\lambda$ needs equal $mT$. 2. $T_{Ne} = 300\times\frac{4}{20} = 60\ \mathrm{K}$. 3. $60\ \mathrm{K} = -213\,^{\circ}\mathrm{C}$.",
 {'B': r'used Celsius temperatures in the formula ($27\times4/20$)', 'C': r'found $60\ \mathrm{K}$ but wrote it as $60\,^{\circ}\mathrm{C}$', 'D': r'inverted the mass ratio ($300\times20/4 = 1500\ \mathrm{K}$)'})
mcq(['DN21a', 'DN21b'], 3, 'contrast', ['magnetic force does no work: speed and lambda unchanged', 'electric field changes the speed: lambda(t) = h/(m v(t)), force on an electron is opposite to E'],
 r"An electron moving with speed $v_0$ along $+x$ enters, at $t = 0$, one of two regions: (P) a uniform magnetic field along $+z$; (Q) a uniform electric field $E_0$ along $-x$. Ignore gravity. At time $t = \dfrac{m v_0}{2eE_0}$, the ratio $\lambda_Q/\lambda_P$ of its de Broglie wavelengths in the two cases is",
 [r'$4/9$', r'$2/3$', r'$1$', r'$2$'], 'B',
 r"1. (P) The magnetic force is perpendicular to the velocity and does no work: speed stays $v_0$, $\lambda_P = h/(mv_0)$. 2. (Q) Force on the electron $= -e(-E_0\hat{i}) = +eE_0\hat{i}$, along its motion: $v = v_0 + \frac{eE_0}{m}t = 1.5\,v_0$. 3. $\lambda_Q/\lambda_P = v_0/(1.5 v_0) = 2/3$.",
 {'A': r'took $\lambda \propto 1/K$ instead of $1/v$', 'C': r'thought the wavelength stays unchanged in the electric field as well', 'D': r'took the force along $\vec{E}$ (electron slows to $0.5v_0$)'})

# ---------------- MCQ: Atoms ----------------
mcq(['AT01a', 'AT01b'], 3, 'chain', ['closest approach: K = k(2e)(Ze)/r_0', 'impact parameter b = (r_0/2) cot(theta/2)'],
 r"Alpha particles of kinetic energy $6.0\ \mathrm{MeV}$ are directed at a thin foil of tin ($Z = 50$). Take $\dfrac{e^2}{4\pi\varepsilon_0} = 1.44\ \mathrm{MeV\,fm}$. The distance of closest approach in a head-on collision, and the impact parameter of an alpha particle scattered through $60^{\circ}$, are respectively close to",
 [r'$12\ \mathrm{fm}$ and $10.4\ \mathrm{fm}$', r'$24\ \mathrm{fm}$ and $6.9\ \mathrm{fm}$', r'$24\ \mathrm{fm}$ and $20.8\ \mathrm{fm}$', r'$24\ \mathrm{fm}$ and $41.6\ \mathrm{fm}$'], 'C',
 r"1. Head-on: $K = \frac{(2e)(Ze)}{4\pi\varepsilon_0 r_0}$, so $r_0 = \frac{2\times50\times1.44}{6.0} = 24\ \mathrm{fm}$. 2. $b = \frac{r_0}{2}\cot\frac{\theta}{2} = 12\cot30^{\circ} = 12\sqrt3 \approx 20.8\ \mathrm{fm}$.",
 {'A': r'forgot that the alpha charge is $2e$', 'B': r'used $\cot\theta$ in place of $\cot(\theta/2)$', 'D': r'used $b = r_0\cot(\theta/2)$ (dropped the factor $\frac12$)'})
mcq(['AT02'], 2, 'single', ['Rutherford: large-angle scattering shows a tiny, massive, positive nucleus; Bohr: photon only on a jump between stationary orbits'],
 r"Statement I: The scattering of a few alpha particles through large angles in Rutherford's experiment showed that the positive charge of an atom is spread uniformly over its whole volume. Statement II: In Bohr's model, an atom emits radiation only when its electron jumps from a higher stationary orbit to a lower one, the photon energy being equal to the energy difference of the orbits. In the light of these statements,",
 [r'both Statement I and Statement II are true', r'both Statement I and Statement II are false', r'Statement I is true but Statement II is false', r'Statement I is false but Statement II is true'], 'D',
 r"1. Large-angle scattering needs a strong field from charge packed into a tiny nucleus; a uniform spread (Thomson model) cannot turn alpha particles back. Statement I is false. 2. Bohr's third postulate: no radiation in a stationary orbit; a photon $h\nu = E_i - E_f$ on a jump. Statement II is true.",
 {'A': r'took the Thomson (uniform charge) picture as Rutherford\'s conclusion', 'B': r'thought electrons in Bohr orbits radiate continuously', 'C': r'reversed both judgements'})
mcq(['AT06', 'AT03', 'AT07'], 4, 'chain', ['orbit holds n de Broglie wavelengths: 2 pi r = n lambda gives n', 'r proportional to n^2/Z, v proportional to Z/n', 'period T = 2 pi r/v (proportional to n^3/Z^2)'],
 r"In a $\mathrm{He^{+}}$ ion the electron is in the orbit whose circumference holds exactly three de Broglie wavelengths of the electron. For the ground state of hydrogen take $r_1 = 0.53\ \text{\AA}$ and $v_1 = 2.2\times10^{6}\ \mathrm{m\,s^{-1}}$. The time taken by the electron for one revolution in this orbit is close to",
 [r'$3.41\times10^{-16}\ \mathrm{s}$', r'$1.02\times10^{-15}\ \mathrm{s}$', r'$2.04\times10^{-15}\ \mathrm{s}$', r'$4.09\times10^{-15}\ \mathrm{s}$'], 'B',
 r"1. $2\pi r_n = n\lambda$, three wavelengths, so $n = 3$. 2. For $Z = 2$: $r = 0.53\times\frac{9}{2} = 2.385\ \text{\AA}$, $v = 2.2\times10^6\times\frac{2}{3} = 1.467\times10^6\ \mathrm{m\,s^{-1}}$. 3. $T = \frac{2\pi r}{v} = \frac{2\pi\times2.385\times10^{-10}}{1.467\times10^6} \approx 1.02\times10^{-15}\ \mathrm{s}$.",
 {'A': r'took the period proportional to $n^2/Z^2$ (forgot one power of $n$)', 'C': r'took the period proportional to $1/Z$ instead of $1/Z^2$', 'D': r'ignored $Z$ (treated the ion as hydrogen)'})
mcq(['AT13', 'AT05', 'AT04'], 4, 'chain', ['E_n = -13.6 Z^2/n^2 eV fixes the new level n', 'L = nh/2 pi', 'K = -E in a Bohr orbit'],
 r"A $\mathrm{He^{+}}$ ion in its ground state absorbs a photon of energy $48.36\ \mathrm{eV}$ (take $E_n = -13.6\,Z^2/n^2\ \mathrm{eV}$). In its new state, the orbital angular momentum and the kinetic energy of the electron are respectively",
 [r'$\dfrac{3h}{2\pi}$ and $6.04\ \mathrm{eV}$', r'$\dfrac{3h}{2\pi}$ and $12.09\ \mathrm{eV}$', r'$\dfrac{3h}{2\pi}$ and $48.36\ \mathrm{eV}$', r'$3h$ and $6.04\ \mathrm{eV}$'], 'A',
 r"1. Ground state of $\mathrm{He^+}$: $-54.4\ \mathrm{eV}$; after absorption $-54.4 + 48.36 = -6.04\ \mathrm{eV} = -54.4/n^2$, so $n = 3$. 2. $L = \frac{nh}{2\pi} = \frac{3h}{2\pi}$. 3. In a Bohr orbit $K = -E = 6.04\ \mathrm{eV}$.",
 {'B': r'took $K = |U| = 2|E|$', 'C': r'took the absorbed photon energy as the kinetic energy', 'D': r'used $L = nh$ (forgot $2\pi$)'})
mcq(['AT08a'], 3, 'single', ['force balance from the given U(r)', 'Bohr quantisation mvr = nh/2pi, then E = K + U'],
 r"A particle of mass $m$ moves in a circular orbit under a central potential energy $U(r) = k r^{3}$ ($k > 0$). If Bohr's quantisation of angular momentum is applied, the total energy of the particle in the $n$th orbit varies as $n^{y}$, where $y$ is",
 [r'$-2$', r'$\dfrac{2}{5}$', r'$\dfrac{6}{5}$', r'$2$'], 'C',
 r"1. Force $|dU/dr| = 3kr^2 = \frac{mv^2}{r}$, so $mv^2 = 3kr^3$. 2. $mvr = \frac{nh}{2\pi}$: $m^2v^2r^2 = 3kmr^5 \propto n^2$, so $r \propto n^{2/5}$. 3. $E = \frac12 mv^2 + kr^3 = \frac52 kr^3 \propto n^{6/5}$, $y = \frac65$.",
 {'A': r'used the Coulomb result $E \propto n^{-2}$', 'B': r'gave the exponent of $r$, not of $E$', 'D': r'used $mv = nh/2\pi$ (dropped $r$ from the angular momentum)'})
mcq(['AT08b'], 2, 'single', ['energy levels proportional to the orbiting mass (r proportional to 1/m)'],
 r"In a muonic hydrogen atom the electron is replaced by a muon, which has the same charge and $207$ times the electron's mass. Treat the proton as infinitely heavy and use $E_n = -13.6/n^2\ \mathrm{eV}$ for hydrogen and $hc = 1240\ \mathrm{eV\,nm}$. The wavelength of the photon emitted in the $n = 2 \to n = 1$ transition of muonic hydrogen is close to",
 [r'$0.00284\ \mathrm{nm}$', r'$0.59\ \mathrm{nm}$', r'$122\ \mathrm{nm}$', r'$2.5\times10^{4}\ \mathrm{nm}$'], 'B',
 r"1. $E_n \propto m$ (Bohr energy $= -\frac{me^4}{8\varepsilon_0^2h^2n^2}$), so every level is $207$ times deeper. 2. Photon energy $= 207\times10.2 = 2111\ \mathrm{eV}$. 3. $\lambda = 1240/2111 \approx 0.59\ \mathrm{nm}$.",
 {'A': r'took the energy proportional to $m^2$', 'C': r'thought the levels do not depend on the orbiting mass', 'D': r'took the energy proportional to $1/m$ (the radius scaling)'})
mcq(['AT11'], 3, 'single', ['first line n2 = n1 + 1 gives R', 'series limit: n2 -> infinity'],
 r"The longest wavelength in the Lyman series of hydrogen is $121.5\ \mathrm{nm}$. The shortest wavelength in the Paschen series of hydrogen is close to",
 [r'$91.1\ \mathrm{nm}$', r'$273.4\ \mathrm{nm}$', r'$364.5\ \mathrm{nm}$', r'$820.1\ \mathrm{nm}$'], 'D',
 r"1. Longest Lyman line: $\frac{1}{121.5} = R\left(1 - \frac14\right)$, so $\frac1R = \frac34\times121.5 = 91.125\ \mathrm{nm}$. 2. Shortest Paschen line is the series limit: $\frac{1}{\lambda} = \frac{R}{9}$, $\lambda = 9\times91.125 \approx 820.1\ \mathrm{nm}$.",
 {'A': r'gave the series limit of the Lyman series', 'B': r'forgot to square $n$ ($1/\lambda = R/3$)', 'C': r'used $n = 2$ as the lower level of the Paschen series'})
mcq(['AT15', 'AT12'], 3, 'contrast', ['an electron can give any part of its energy; a photon must match a gap exactly', 'a sample excited up to n gives n(n-1)/2 lines'],
 r"Two samples of hydrogen atoms are in the ground state ($E_n = -13.6/n^2\ \mathrm{eV}$). Sample P is bombarded with electrons of kinetic energy $12.4\ \mathrm{eV}$. Sample Q is illuminated with photons of energy $12.4\ \mathrm{eV}$. The numbers of different spectral lines emitted afterwards by P and by Q are respectively",
 [r'$2$ and $0$', r'$3$ and $0$', r'$3$ and $3$', r'$6$ and $0$'], 'B',
 r"1. Excitation energies from $n=1$: $n=2$: $10.2\ \mathrm{eV}$; $n=3$: $12.09\ \mathrm{eV}$; $n=4$: $12.75\ \mathrm{eV}$. 2. P: an electron can hand over any part of its $12.4\ \mathrm{eV}$, so atoms reach levels up to $n = 3$: $\frac{3\times2}{2} = 3$ lines. 3. Q: a photon is absorbed only if its whole energy matches a gap; $12.4\ \mathrm{eV}$ lies between $12.09$ and $12.75\ \mathrm{eV}$, matches none and is below $13.6\ \mathrm{eV}$, so nothing is absorbed: $0$ lines.",
 {'A': r'counted only $n-1 = 2$ lines (from the top level only)', 'C': r'treated the photons like the electrons (any part of the energy can be given)', 'D': r'thought $n = 4$ ($12.75\ \mathrm{eV}$) is reachable'})
mcq(['AT09'], 3, 'single', ['ionisation energy from level n = |E_n| = 13.6 Z^2/n^2', 'excitation energy = difference of the two levels'],
 r"The electron of a $\mathrm{Li^{2+}}$ ion is in the state $n = 2$. The minimum energies needed (i) to ionise the ion from this state and (ii) to excite the electron from this state to $n = 4$ are respectively ($E_n = -13.6\,Z^2/n^2\ \mathrm{eV}$)",
 [r'$3.4\ \mathrm{eV}$ and $2.55\ \mathrm{eV}$', r'$30.6\ \mathrm{eV}$ and $22.95\ \mathrm{eV}$', r'$122.4\ \mathrm{eV}$ and $22.95\ \mathrm{eV}$', r'$122.4\ \mathrm{eV}$ and $114.75\ \mathrm{eV}$'], 'B',
 r"1. $Z = 3$: $E_2 = -122.4/4 = -30.6\ \mathrm{eV}$, $E_4 = -122.4/16 = -7.65\ \mathrm{eV}$. 2. Ionisation from $n=2$: $30.6\ \mathrm{eV}$. 3. Excitation $2\to4$: $30.6 - 7.65 = 22.95\ \mathrm{eV}$.",
 {'A': r'forgot the factor $Z^2 = 9$', 'C': r'took the ionisation energy from the ground state', 'D': r'started both from the ground state $n = 1$'})
mcq(['AT18'], 2, 'single', ['electron capture: photon energy = kinetic energy + binding energy of the level'],
 r"A free electron of kinetic energy $2.0\ \mathrm{eV}$, far from a proton, is captured by it into the $n = 2$ level of hydrogen ($E_n = -13.6/n^2\ \mathrm{eV}$), and a single photon is emitted. The energy of this photon is",
 [r'$1.4\ \mathrm{eV}$', r'$2.0\ \mathrm{eV}$', r'$3.4\ \mathrm{eV}$', r'$5.4\ \mathrm{eV}$'], 'D',
 r"1. Initial energy of the electron-proton system: $+2.0\ \mathrm{eV}$ (zero potential energy far apart). 2. Final: $E_2 = -3.4\ \mathrm{eV}$. 3. Photon $= 2.0 - (-3.4) = 5.4\ \mathrm{eV}$.",
 {'A': r'subtracted the kinetic energy from the binding energy', 'B': r'thought only the kinetic energy is radiated', 'C': r'ignored the electron\'s kinetic energy'})

# ---------------- MCQ: Nuclei ----------------
mcq(['NU01', 'NU02'], 3, 'contrast', ['R proportional to A^(1/3), so A proportional to R^3', 'nuclear density is the same for all nuclei'],
 r"Nucleus X has mass number $27$ and radius $3.6\ \mathrm{fm}$. Nucleus Y has radius $7.2\ \mathrm{fm}$. The mass number of Y and the ratio $\rho_X/\rho_Y$ of the nuclear densities are respectively",
 [r'$54$ and $1$', r'$216$ and $\frac18$', r'$216$ and $1$', r'$216$ and $8$'], 'C',
 r"1. $R \propto A^{1/3}$: $A_Y = 27\times\left(\frac{7.2}{3.6}\right)^3 = 216$. 2. Mass $\propto A$ and volume $\propto R^3 \propto A$, so the density is the same: $\rho_X/\rho_Y = 1$.",
 {'A': r'took $R$ proportional to $A$', 'B': r'took the density proportional to $A$', 'D': r'took the same mass in a larger volume (density proportional to $1/R^3$)'})
mcq(['NU09b'], 2, 'single', ['BE per nucleon is higher for middle nuclei: splitting a heavy nucleus releases energy'],
 r"Assertion (A): Energy is released when a nucleus of mass number about $240$ splits into two nuclei of mass number about $120$. Reason (R): The binding energy per nucleon of nuclei with mass number about $120$ is greater than that of nuclei with mass number about $240$. Choose the correct option.",
 [r'Both A and R are true and R is the correct explanation of A', r'Both A and R are true but R is not the correct explanation of A', r'A is true but R is false', r'A is false but R is true'], 'A',
 r"1. The binding-energy curve peaks near $A \approx 60$ and falls slowly: about $8.5\ \mathrm{MeV}$ per nucleon at $A \approx 120$, about $7.6\ \mathrm{MeV}$ at $A \approx 240$. 2. The products are more tightly bound, so the extra binding energy is released (fission). R explains A.",
 {'B': r'did not see that the higher BE per nucleon of the products is the reason for the release', 'C': r'thought BE per nucleon falls towards the middle of the curve', 'D': r'thought splitting a nucleus always needs energy'})
mcq(['NU11'], 2, 'single', ['beta-plus: p -> n + e+ + neutrino; Z falls by 1, A unchanged'],
 r"The nucleus ${}^{22}_{11}\mathrm{Na}$ decays by $\beta^{+}$ emission. The daughter nucleus and the process taking place inside the nucleus are ($\nu$: neutrino, $\bar{\nu}$: antineutrino)",
 [r'${}^{22}_{10}\mathrm{Ne}$; $p \to n + e^{+} + \nu$', r'${}^{22}_{10}\mathrm{Ne}$; $p \to n + e^{+} + \bar{\nu}$', r'${}^{22}_{12}\mathrm{Mg}$; $n \to p + e^{-} + \bar{\nu}$', r'${}^{21}_{10}\mathrm{Ne}$; $p \to n + e^{+} + \nu$'], 'A',
 r"1. In $\beta^+$ decay a proton changes into a neutron: $Z$ falls by 1, $A$ stays: ${}^{22}_{10}\mathrm{Ne}$. 2. Charge and lepton number: $p \to n + e^+ + \nu$ (a positron comes with a neutrino; an electron comes with an antineutrino).",
 {'B': r'paired the positron with an antineutrino', 'C': r'treated it as $\beta^-$ decay', 'D': r'thought the mass number changes in beta decay'})
mcq(['NU13', 'NU14', 'NU12'], 4, 'chain', ['A = lambda N gives the number present, N = A/lambda', 'mean life tau = T/ln 2 = 1/lambda', 'decay law run backwards: N_0 = N 2^(t/T); decayed = N_0 - N'],
 r"The half-life of a radioactive substance is $6930\ \mathrm{s}$ (take $\ln 2 = 0.693$). A sample of it is prepared at $t = 0$, and at $t = 13860\ \mathrm{s}$ its activity is measured to be $5.0\times10^{8}\ \mathrm{Bq}$. The number of nuclei of the sample that have decayed between $t = 0$ and $t = 13860\ \mathrm{s}$ is",
 [r'$5.0\times10^{12}$', r'$1.04\times10^{13}$', r'$1.5\times10^{13}$', r'$2.0\times10^{13}$'], 'C',
 r"1. Mean life $\tau = 1/\lambda = T/\ln2 = 6930/0.693 = 1.0\times10^4\ \mathrm{s}$. 2. Nuclei present at $13860\ \mathrm{s}$: $N = A/\lambda = A\tau = 5.0\times10^{8}\times10^{4} = 5.0\times10^{12}$. 3. $13860\ \mathrm{s} = 2$ half-lives, so $N_0 = 4N = 2.0\times10^{13}$. 4. Decayed $= N_0 - N = 1.5\times10^{13}$.",
 {'A': r'gave the number still undecayed, not the number decayed', 'B': r'took $N = A\,T$ (half-life in place of mean life), then decayed $= 3N$', 'D': r'gave the initial number $N_0$, not the number decayed'})
mcq(['AT19'], 2, 'single', ['a series appears only if atoms reach a level above its lower level: Paschen (lower level 3) needs n = 4'],
 r"Hydrogen atoms in the ground state are given energy (by absorbing photons of one fixed energy) so that the light they then emit contains at least one line of the Paschen series. The minimum energy each atom must absorb is ($E_n = -13.6/n^2\ \mathrm{eV}$)",
 [r'$0.66\ \mathrm{eV}$', r'$1.51\ \mathrm{eV}$', r'$12.09\ \mathrm{eV}$', r'$12.75\ \mathrm{eV}$'], 'D',
 r"1. Paschen lines end on $n = 3$, so they start from $n \ge 4$. 2. The atom must be raised from $n = 1$ to $n = 4$: $13.6\left(1 - \frac1{16}\right) = 12.75\ \mathrm{eV}$. 3. From $n = 4$ it can emit the $4 \to 3$ Paschen line.",
 {'A': r'gave the energy of the first Paschen line itself ($4\to3$), not the energy the atom must absorb from the ground state', 'B': r'gave the energy of the Paschen series limit ($13.6/9$)', 'C': r'raised the atom only to $n = 3$, the lower level of the series (no Paschen line can start there)'})
mcq(['NU17'], 3, 'single', ['successive decay: N_Q rises, peaks when lambda_P N_P = lambda_Q N_Q, then falls; N_R rises to N_0'],
 r"A sample initially contains only $N_0$ nuclei of a radioactive substance P. P decays into Q, which is also radioactive and decays into a stable product R. Consider the statements: I. The number of Q nuclei is zero at $t = 0$, rises to a maximum and then falls. II. At the instant the number of Q nuclei is maximum, the activities of P and Q are equal. III. The number of R nuclei keeps increasing and approaches $N_0$. The correct statements are",
 [r'I and II only', r'I and III only', r'II and III only', r'I, II and III'], 'D',
 r"1. $\frac{dN_Q}{dt} = \lambda_P N_P - \lambda_Q N_Q$: Q starts at zero, grows while P feeds it, and dies away when P is used up (I true). 2. At the maximum $\frac{dN_Q}{dt} = 0$, so $\lambda_P N_P = \lambda_Q N_Q$: equal activities (II true). 3. R is stable and only gains nuclei, tending to $N_0$ (III true).",
 {'A': r'thought R also reaches a maximum and then falls', 'B': r'missed that $dN_Q/dt = 0$ means equal activities', 'C': r'thought the number of Q nuclei grows steadily without a peak'})

# ---------------- Numerical (integer answers) ----------------
num(['DN04', 'DN02', 'DN12'], 4, 'chain', ['threshold: only light with lambda < hc/phi ejects electrons', 'photons per second n = P/E', 'current i = eta n e'],
 r"A lamp sends light of two wavelengths, $310\ \mathrm{nm}$ and $620\ \mathrm{nm}$, onto a photocathode of work function $2.5\ \mathrm{eV}$. The power falling on the cathode is $2.0\ \mathrm{mW}$ at each wavelength. Of the photons able to eject electrons, $10\%$ actually do so. The saturation photocurrent, in $\mu\mathrm{A}$, is ______. ($hc = 1240\ \mathrm{eV\,nm}$, $e = 1.6\times10^{-19}\ \mathrm{C}$)",
 50,
 r"1. Threshold wavelength $= 1240/2.5 = 496\ \mathrm{nm}$: only the $310\ \mathrm{nm}$ light ($4.0\ \mathrm{eV}$ photons) ejects electrons; the $620\ \mathrm{nm}$ light ($2.0\ \mathrm{eV}$) does not. 2. Photons per second at $310\ \mathrm{nm}$: $n = \frac{2.0\times10^{-3}}{4.0\times1.6\times10^{-19}} = 3.125\times10^{15}\ \mathrm{s^{-1}}$. 3. $i = 0.10\times3.125\times10^{15}\times1.6\times10^{-19} = 5.0\times10^{-5}\ \mathrm{A} = 50\ \mu\mathrm{A}$.",
 [(150, 'counted the 620 nm light as well (it is below threshold)'), (500, 'ignored the 10% efficiency'), (100, 'used the 620 nm light instead of the 310 nm light (threshold read the wrong way)')])
num(['DN07'], 3, 'single', ['two Einstein equations on one metal: eliminate the unknown V_0 to get phi'],
 r"When a metal surface is lit by light of wavelength $250\ \mathrm{nm}$, the stopping potential is three times the stopping potential obtained with light of wavelength $400\ \mathrm{nm}$. The work function of the metal is $x\times10^{-1}\ \mathrm{eV}$. The value of $x$ is ______ (nearest integer). ($hc = 1240\ \mathrm{eV\,nm}$)",
 22,
 r"1. Photon energies: $1240/250 = 4.96\ \mathrm{eV}$, $1240/400 = 3.10\ \mathrm{eV}$. 2. $4.96 - \phi = 3(3.10 - \phi)$, so $2\phi = 9.30 - 4.96 = 4.34$, $\phi = 2.17\ \mathrm{eV}$. 3. $x = 22$.",
 [(59, 'put the factor 3 on the wrong side (stopping potential at 400 nm taken as three times)'), (9, 'gave the stopping potential at 400 nm (0.93 V) in units of 0.1 V')])
num(['DN11'], 3, 'single', ['slope of every V_0-nu line is h/e (parallel lines)', 'phi = h nu - eV_0 from a point on the line; the nu-intercept is each metal\'s own threshold'],
 r"In photoelectric experiments, the graphs of stopping potential $V_0$ against frequency $\nu$ for two metals X and Y are straight lines. The line for X has slope $4.125\times10^{-15}\ \mathrm{V\,s}$ and meets the $\nu$-axis at $5.0\times10^{14}\ \mathrm{Hz}$. For metal Y, $V_0 = 1.30\ \mathrm{V}$ when $\nu = 8.0\times10^{14}\ \mathrm{Hz}$. Use the slope value given here. The work function of Y is $x\times10^{-1}\ \mathrm{eV}$. The value of $x$ is ______ (nearest integer).",
 20,
 r"1. The slope $h/e$ is the same for every metal, so the line for Y also has slope $4.125\times10^{-15}\ \mathrm{V\,s}$ (parallel to X). 2. $\phi_Y/e = \frac{h}{e}\nu - V_0 = 4.125\times10^{-15}\times8.0\times10^{14} - 1.30 = 3.30 - 1.30 = 2.00\ \mathrm{V}$. 3. $\phi_Y = 2.00\ \mathrm{eV}$, $x = 20$.",
 [(21, "took Y's threshold equal to X's (h nu_0 of X = 2.06 eV)"), (33, 'forgot to subtract eV_0 (gave h nu)'), (13, 'took the work function equal to eV_0')])
num(['DN23', 'DN18'], 3, 'chain', ['X-ray cut-off: eV = hc/lambda_min', 'de Broglie lambda_e = h/sqrt(2 m eV): ratio = sqrt(2mc^2/eV)'],
 r"An X-ray tube is operated at $10.22\ \mathrm{kV}$. The ratio of the cut-off (minimum) wavelength of the X-rays to the de Broglie wavelength of the electrons striking the target is ______. (Treat the electrons non-relativistically; $m_ec^2 = 511\ \mathrm{keV}$.)",
 10,
 r"1. Cut-off: the whole electron energy goes into one photon, $\lambda_{min} = \frac{hc}{eV}$. 2. Electron: $\lambda_e = \frac{h}{\sqrt{2meV}}$. 3. $\frac{\lambda_{min}}{\lambda_e} = \frac{c\sqrt{2meV}}{eV} = \sqrt{\frac{2mc^2}{eV}} = \sqrt{\frac{1022}{10.22}} = \sqrt{100} = 10$.",
 [(7, 'dropped the 2 in p = sqrt(2mK) (sqrt(511/10.22))'), (100, 'forgot the square root')])
num(['AT10'], 2, 'single', ['Rydberg formula 1/lambda = R(1/n1^2 - 1/n2^2) for two members of one series'],
 r"In the hydrogen spectrum, the ratio $\dfrac{\lambda(\mathrm{H}_\beta)}{\lambda(\mathrm{H}_\gamma)}$ of the wavelengths of the Balmer lines $\mathrm{H}_\beta$ ($n = 4 \to 2$) and $\mathrm{H}_\gamma$ ($n = 5 \to 2$) is $\dfrac{x}{75}$. The value of $x$ is ______.",
 84,
 r"1. $\mathrm{H}_\beta$: $\frac1\lambda = R\left(\frac14 - \frac1{16}\right) = \frac{3R}{16}$. 2. $\mathrm{H}_\gamma$: $\frac1\lambda = R\left(\frac14 - \frac1{25}\right) = \frac{21R}{100}$. 3. $\frac{\lambda_\beta}{\lambda_\gamma} = \frac{21/100}{3/16} = \frac{28}{25} = \frac{84}{75}$, $x = 84$.",
 [(90, 'used 1/n instead of 1/n^2'), (67, 'inverted the ratio (75 x 25/28)')])
num(['AT16'], 3, 'single', ['inelastic collision: momentum kept, so only the energy above the centre-of-mass share can excite: K_min = Delta E (1 + m/M)'],
 r"A helium atom moving with kinetic energy $K$ collides with a hydrogen atom at rest in its ground state. Only the hydrogen atom can be excited (helium's levels are far higher). Take the helium atom's mass as $4$ times the hydrogen atom's mass and $E_n = -13.6/n^2\ \mathrm{eV}$ for hydrogen. The minimum value of $K$, in $\mathrm{eV}$, for which the hydrogen atom can be excited is ______ (nearest integer).",
 51,
 r"1. Most energy is available when the atoms move together after the collision (perfectly inelastic). 2. Momentum: $4mv_0 = 5mv$; energy lost $= K - \frac{4}{5}K = \frac{K}{5}$. 3. It must reach $\Delta E = 10.2\ \mathrm{eV}$: $K = 5\times10.2 = 51\ \mathrm{eV}$.",
 [(10, 'ignored momentum conservation (K_min = 10.2 eV)'), (20, 'used the equal-mass result 2 Delta E'), (13, 'swapped the masses: Delta E (1 + 1/4) = 12.75 eV')])
num(['AT17'], 2, 'single', ['photon momentum E/c is taken up by the atom: v = E/(Mc)'],
 r"A hydrogen atom at rest emits a photon in the transition $n = 4 \to n = 1$ ($E_n = -13.6/n^2\ \mathrm{eV}$). Mass of the hydrogen atom $= 1.67\times10^{-27}\ \mathrm{kg}$, $e = 1.6\times10^{-19}\ \mathrm{C}$, $c = 3\times10^{8}\ \mathrm{m\,s^{-1}}$. The recoil speed of the atom is $x\times10^{-1}\ \mathrm{m\,s^{-1}}$. The value of $x$ is ______ (nearest integer).",
 41,
 r"1. Photon energy $= 13.6\left(1 - \frac1{16}\right) = 12.75\ \mathrm{eV} = 2.04\times10^{-18}\ \mathrm{J}$. 2. Momentum conservation: $Mv = \frac{E}{c}$, $v = \frac{2.04\times10^{-18}}{1.67\times10^{-27}\times3\times10^{8}} = 4.07\ \mathrm{m\,s^{-1}}$. 3. $v \approx 40.7\times10^{-1}\ \mathrm{m\,s^{-1}}$, $x = 41$.",
 [(33, 'used the n = 2 -> 1 energy 10.2 eV'), (43, 'used the ionisation energy 13.6 eV')])
num(['NU04', 'NU03'], 3, 'chain', ['mass defect = 2 m_p + 2 m_n - M', 'E = (Delta m) c^2 with 1 u = 931.5 MeV, then divide by A'],
 r"Masses: proton $1.007276\ \mathrm{u}$, neutron $1.008665\ \mathrm{u}$, ${}^{4}\mathrm{He}$ nucleus $4.001522\ \mathrm{u}$; $1\ \mathrm{u} = 931.5\ \mathrm{MeV}/c^2$. The binding energy per nucleon of ${}^{4}\mathrm{He}$, in $\mathrm{MeV}$, is ______ (nearest integer).",
 7,
 r"1. Mass defect: $2(1.007276) + 2(1.008665) - 4.001522 = 0.030360\ \mathrm{u}$. 2. Binding energy $= 0.030360\times931.5 = 28.28\ \mathrm{MeV}$. 3. Per nucleon: $28.28/4 = 7.07\ \mathrm{MeV}$, so $7$.",
 [(28, 'forgot to divide by the 4 nucleons (total binding energy)'), (6, 'used 4 proton masses for the nucleons')])
num(['NU09a', 'NU05', 'NU07'], 4, 'chain', ['balance A and Z to find the fragment Y', 'Q = BE(products) - BE(reactants)', 'number of nuclei in the given mass times Q'],
 r"In the fission ${}^{235}_{92}\mathrm{U} + {}^{1}_{0}n \to {}^{140}_{54}\mathrm{Xe} + \mathrm{Y} + 2\,{}^{1}_{0}n$, take the binding energies per nucleon as ${}^{235}\mathrm{U}$: $7.6\ \mathrm{MeV}$, ${}^{140}\mathrm{Xe}$: $8.4\ \mathrm{MeV}$, Y: $8.6\ \mathrm{MeV}$. If all the nuclei in $2.35\ \mathrm{mg}$ of ${}^{235}\mathrm{U}$ undergo this fission, the energy released is $x\times10^{7}\ \mathrm{J}$. Take $N_A = 6.0\times10^{23}\ \mathrm{mol^{-1}}$, $1\ \mathrm{MeV} = 1.6\times10^{-13}\ \mathrm{J}$. The value of $x$ is ______ (nearest integer).",
 19,
 r"1. Balance: $A_Y = 236 - 140 - 2 = 94$, $Z_Y = 92 - 54 = 38$. 2. $Q = 140(8.4) + 94(8.6) - 235(7.6) = 1176 + 808.4 - 1786 = 198.4\ \mathrm{MeV}$ (free neutrons have no binding energy). 3. Nuclei: $\frac{2.35\times10^{-3}}{235}\times6.0\times10^{23} = 6.0\times10^{18}$. 4. $E = 6.0\times10^{18}\times198.4\times1.6\times10^{-13} = 1.90\times10^{8}\ \mathrm{J} = 19.0\times10^{7}\ \mathrm{J}$, $x = 19$.",
 [(21, 'took A_Y = 96 (forgot the 2 neutrons)'), (1, 'subtracted the per-nucleon values (8.4 + 8.6 - 7.6) instead of total binding energies'), (18, 'multiplied 7.6 MeV by 236 (counted the neutron in the uranium binding energy)')])
num(['NU06', 'NU08'], 4, 'chain', ['Q = (mass in - mass out) c^2', 'decay at rest: equal and opposite momenta, K_alpha = Q (A-4)/A'],
 r"A ${}^{226}\mathrm{Ra}$ nucleus at rest decays as ${}^{226}\mathrm{Ra} \to {}^{222}\mathrm{Rn} + \alpha$. Atomic masses: ${}^{226}\mathrm{Ra}$ $226.025410\ \mathrm{u}$, ${}^{222}\mathrm{Rn}$ $222.017570\ \mathrm{u}$, ${}^{4}\mathrm{He}$ $4.002603\ \mathrm{u}$; $1\ \mathrm{u} = 931.5\ \mathrm{MeV}/c^2$. The kinetic energy of the alpha particle is $x\times10^{-1}\ \mathrm{MeV}$. The value of $x$ is ______ (nearest integer).",
 48,
 r"1. $Q = (226.025410 - 222.017570 - 4.002603)\times931.5 = 0.005237\times931.5 = 4.878\ \mathrm{MeV}$. 2. Momentum is shared equally and opposite, so $K \propto 1/m$: $K_\alpha = Q\times\frac{222}{226} = 4.792\ \mathrm{MeV}$. 3. $x = 48$.",
 [(49, 'gave all of Q to the alpha particle'), (1, 'gave the kinetic energy of the radon nucleus (0.09 MeV)'), (50, 'inverted the mass ratio (Q x 226/222)')])
num(['NU10'], 3, 'single', ['mass number fixes the number of alpha decays; then charge fixes the beta decays'],
 r"${}^{237}_{93}\mathrm{Np}$ decays through a series of alpha and beta-minus decays to ${}^{209}_{83}\mathrm{Bi}$. The total number of alpha and beta particles emitted is ______.",
 11,
 r"1. Only alpha decays change $A$: $(237 - 209)/4 = 7$ alpha decays. 2. Seven alphas lower $Z$ by 14, to $79$; reaching $83$ needs $4$ beta-minus decays. 3. Total $7 + 4 = 11$.",
 [(7, 'counted only the alpha particles'), (17, 'counted betas as 93 - 83 = 10, ignoring the charge removed by the alphas'), (3, 'subtracted the betas from the alphas')])
num(['NU16'], 3, 'single', ['N_X/N_Y = (N_X0/N_Y0) 2^{-(t/T_X - t/T_Y)}: equal numbers when the factor is undone'],
 r"Two radioactive samples X and Y have half-lives $1\ \mathrm{h}$ and $3\ \mathrm{h}$. At $t = 0$ sample X has $8$ times as many nuclei as sample Y. The numbers of undecayed nuclei of X and Y become equal after ______ minutes.",
 270,
 r"1. $N_X = 8N_0\,2^{-t/1}$, $N_Y = N_0\,2^{-t/3}$ ($t$ in hours). 2. Equal when $8 = 2^{t - t/3} = 2^{2t/3}$, so $\frac{2t}{3} = 3$, $t = 4.5\ \mathrm{h}$. 3. $4.5\ \mathrm{h} = 270$ minutes.",
 [(360, 'used the difference of the half-lives (2 h) as one half-life'), (413, 'equated the activities instead of the numbers of nuclei')])

hdr = dict(title='JEE Main Chapter Test: Modern Physics', section='JEE Main', **{'class': '12'}, subject='Physics',
           chapter='Modern Physics', exam_target='jee_main', duration_minutes=150,
           marks=dict(correct=4, wrong=-1, blank=0), author='claude', date='2026-11-27',
           note='40 new questions covering 60 types (types.json), each type once; numerical answers are integers, wrong = -1.')
assert len(Q) == 40 and all(q['kind'] == 'mcq' for q in Q[:28]) and all(q['kind'] == 'numerical' for q in Q[28:])
for i, q in enumerate(Q, 1):
    q['id'] = f'mp-ct-{i:02d}'; q['number'] = i
    q['subject'] = 'Physics'; q['chapter'] = 'Modern Physics'; q['type'] = q['type_ids'][0]
    q['ncert_line'] = ''; q['inspired_by'] = []
    q['originality_note'] = 'New question written for the type; not a copy or number swap of any Bhokal PYQ.'
json.dump(dict(header=hdr, questions=Q), open(os.path.join(D, 'modern_physics_chapter_test.json'), 'w'), indent=1, ensure_ascii=False)
print(len(Q), 'questions written')
