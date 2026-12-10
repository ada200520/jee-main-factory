import os as _os; PACK = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))  # the pack folder
# Builds the Modern Physics type map from Bhokal (read-only). Classifier = skill + keywords -> deciding-idea type.
import csv, re, json, collections, os
SRC = PACK + '/pyq/questions.csv'
D = os.path.dirname(os.path.abspath(__file__))
CH = ('Dual Nature of Radiation and Matter', 'Atoms', 'Nuclei')
T = {  # id: (name, deciding idea, usual trap)
'DN01': ('Photon energy and momentum', 'E = hc/lambda, p = h/lambda = E/c; energy bookkeeping of absorbed and emitted photons', 'using p = mv or mixing nm and m'),
'DN02': ('Photon flux from source power', 'photons per second n = P lambda/(hc); at equal power n is proportional to lambda', 'taking n proportional to frequency'),
'DN03': ('Radiation force and pressure', 'F = P/c when absorbed, 2P/c when perfectly reflected; pressure = I/c or 2I/c', 'forgetting the factor 2 for reflection'),
'DN04': ('Work function, threshold frequency, cut-off wavelength', 'phi = h nu_0 = hc/lambda_0; emission only if lambda < lambda_0', 'thinking intensity can make up for long wavelength'),
'DN05': ('Einstein equation: K_max, V_0, v_max from one wavelength', 'K_max = hc/lambda - phi = eV_0', 'using lambda_0 for lambda, or eV and J mixed'),
'DN06': ('Light given as a wave expression with several frequencies', 'the highest frequency component (nu = omega/2pi) sets K_max', 'using omega as nu, or the lower frequency'),
'DN07': ('Two wavelengths or frequencies on one metal: phi stays fixed', 'write Einstein for both lights and eliminate; K_max is not proportional to photon energy (doubling nu more than doubles K_max)', 'taking V_0 proportional to 1/lambda (forgetting phi)'),
'DN08': ('Speed ratio of photoelectrons', 'v_max is proportional to sqrt(K_max) = sqrt(E - phi), not to sqrt(E)', 'ratio of photon energies used for speeds'),
'DN10': ('Photoelectric observations: intensity vs frequency', 'intensity sets the photocurrent / saturation current; frequency sets K_max and V_0; no time lag', 'thinking intensity changes V_0'),
'DN11': ('V_0 (or K_max) vs frequency graph', 'slope h/e is the same for every metal; intercept on nu axis = nu_0; h from two points', 'different slopes for different metals'),
'DN12': ('Photocurrent from intensity and efficiency', 'i = eta e (P/h nu); only light above threshold ejects electrons', 'counting below-threshold light'),
'DN13': ('Photoelectrons in a magnetic field', 'r = mv/(eB) = sqrt(2mK)/(eB) gives K_max, then phi', 'using r = mv/B without e, or K = (eBr)^2/m'),
'DN14': ('de Broglie lambda = h/sqrt(2mK): change of energy', 'lambda is proportional to 1/sqrt(K); a change in lambda fixes the new K', 'taking lambda proportional to 1/K'),
'DN15': ('Comparing particles at the same K (or speed)', 'same K: lambda proportional to 1/sqrt(m); same speed: 1/m', 'using the same-V rule (charge) where it does not apply'),
'DN16': ('Comparing particles accelerated by the same V', 'K = qV, so lambda proportional to 1/sqrt(mq): the charge enters', 'forgetting the charge of alpha (2e)'),
'DN17': ('Equal de Broglie wavelengths', 'equal lambda means equal momentum; K = p^2/2m is proportional to 1/m', 'equal lambda read as equal K or equal speed'),
'DN18': ('Photon versus material particle', 'photon E = pc, particle K = p^2/2m; same E gives lambda_e/lambda_ph = sqrt(E/2mc^2)', 'using p = E/c for the electron'),
'DN19': ('de Broglie and momentum conservation', 'momentum conserved: break-up at rest gives equal and opposite p, equal lambda; collisions add p as vectors (1/lambda)', 'lambda proportional to 1/mass of fragments'),
'DN20': ('Thermal de Broglie wavelength', 'lambda = h/sqrt(3mkT) for rms speed: proportional to 1/sqrt(mT)', 'using kT/2 or 1/T instead of 1/sqrt(T)'),
'DN21a': ('Charged particle in an electric field: lambda changes with time', 'v(t) changes (eE/m) so lambda(t) = h/(m v(t))', 'thinking lambda stays fixed'),
'DN21b': ('Charged particle in a magnetic field: lambda constant', 'magnetic force does no work, speed constant, lambda unchanged', 'thinking lambda changes with the bending'),
'DN22': ('Wave or particle nature: which phenomenon shows which', 'interference, diffraction, polarisation = wave; photoelectric, Compton = particle; Davisson-Germer = electron waves', 'calling photoelectric effect a wave effect'),
'DN23': ('X-ray cut-off wavelength (Duane-Hunt)', 'all of eV goes to one photon: lambda_min = hc/(eV), independent of the target', 'thinking the target metal changes lambda_min'),
'AT01a': ('Alpha scattering: distance of closest approach', 'K = k(2e)(Ze)/r_0, so r_0 proportional to Z/K', 'forgetting the alpha charge 2e'),
'AT01b': ('Alpha scattering: impact parameter', 'b proportional to cot(theta/2)', 'using cot(theta) or tan'),
'AT02': ('Rutherford model, its limits, Bohr postulates (concepts)', 'tiny massive nucleus (few rebound); classical orbit should radiate; Bohr: stationary orbits, L = nh/2pi, photon = level difference', 'mixing Rutherford and Bohr statements'),
'AT03': ('Bohr orbit scaling: radius and speed with n and Z', 'r proportional to n^2/Z, v proportional to Z/n', 'r proportional to n, or Z^2'),
'AT04': ('K, U and E in a Bohr orbit', 'K = -E, U = 2E, K/U = -1/2', 'K/U = 2 or sign errors'),
'AT05': ('Angular momentum quantisation', 'L = nh/(2pi): find n from the energy, then L (or E from L)', 'using n of the initial level'),
'AT06': ('de Broglie waves in a Bohr orbit', '2 pi r_n = n lambda: the orbit holds n wavelengths', 'using lambda = 2 pi r'),
'AT07': ('Orbital period, frequency, current, magnetic moment, field at nucleus', 'T proportional to n^3/Z^2; I proportional to Z^2/n^3; mu proportional to n; B proportional to Z^3/n^5', 'wrong power of n'),
'AT08a': ('Bohr quantisation in another potential', 'force balance with the given U(r) + mvr = nh/2pi gives r proportional to n^x', 'using Coulomb results'),
'AT08b': ('Heavier orbiting particle (muonic atom)', 'r proportional to 1/m, E proportional to m', 'r proportional to m'),
'AT09': ('Energy levels, transitions, ionisation and excitation from a level', 'energy needed or emitted = difference of levels E_n = -13.6 Z^2/n^2 (ionisation = n -> infinity)', 'using the ground-state value, adding level energies'),
'AT10': ('Spectral series: Rydberg ratios', '1/lambda = R Z^2 (1/n1^2 - 1/n2^2); ratios of lines within and between series', 'wrong lower level of a series'),
'AT11': ('Series limit vs first line', 'shortest lambda = series limit (n2 -> infinity); longest = first line (n2 = n1 + 1)', 'swapping shortest and longest'),
'AT12': ('Number of spectral lines from a sample', 'a sample excited to n gives n(n-1)/2 lines', 'n - 1 lines or n lines'),
'AT13': ('Hydrogen-like ions: energy proportional to Z^2', 'E_n = -13.6 Z^2/n^2: find Z or n from given energy or frequency', 'Z instead of Z^2'),
'AT19': ('Minimum energy for a given series to appear', 'a series ending on level k appears only if atoms reach n >= k+1: E_min = E(k+1) - E(1)', 'raising the atom only to the lower level k of the series'),
'AT15': ('Excitation by electron impact vs by photon', 'an electron can give any part of its energy (excites every level up to its energy); a photon must match a level gap exactly', 'treating the electron like a photon'),
'AT16': ('Inelastic collision excitation with momentum conservation', 'minimum K to excite = Delta E (1 + m/M) because momentum must be kept', 'K_min = Delta E'),
'AT17': ('Recoil of the atom on photon emission', 'p_atom = E/c, v = E/(Mc); photon energy slightly less than the level gap', 'ignoring recoil or using sqrt(2E/M)'),
'AT18': ('Electron capture: photon energy = K + binding energy', 'free electron captured into level n emits K + 13.6 Z^2/n^2', 'emitting only K or only 13.6'),
'NU01': ('Nuclear radius R = R_0 A^(1/3)', 'R proportional to A^(1/3)', 'R proportional to A'),
'NU02': ('Nuclear density independent of A', 'mass proportional to A, volume proportional to A, density same for all nuclei', 'density proportional to A'),
'NU03': ('Mass-energy equivalence', 'E = mc^2; 1 u = 931.5 MeV', 'using c instead of c^2'),
'NU04': ('Mass defect and binding energy per nucleon from masses', 'Delta m = Z m_p + N m_n - M; BE/A', 'using A m_p, or forgetting /A'),
'NU05': ('Energy released from binding energies', 'Q = BE(products) - BE(reactants) (BE per nucleon x A)', 'subtracting the per-nucleon values directly'),
'NU06': ('Q-value from masses', 'Q = (mass in - mass out) c^2', 'sign reversed'),
'NU07': ('Energy or power from a macroscopic amount', 'number of nuclei = (mass/molar mass) N_A, times energy per event (or per pair)', 'per nucleus vs per reaction confusion'),
'NU08': ('Momentum sharing in a decay at rest', 'fragments share momentum equally: K proportional to 1/m; K_alpha = Q (A-4)/A', 'giving all Q to the alpha'),
'NU09a': ('Conservation of A and Z in nuclear reactions', 'mass number and charge balance identify the missing particle or fragment', 'balancing only A'),
'NU09b': ('Binding-energy curve and nuclear force (concepts)', 'BE/A nearly constant for A 30-170 (short-range, saturated force); fission of heavy and fusion of light release energy', 'calling nuclear force long-range'),
'NU10': ('Counting alpha and beta decays', 'alpha changes A by 4; A fixes the alphas, then Z fixes the betas', 'betas counted from A'),
'NU11': ('Beta decay processes', 'beta-minus: n -> p + e- + antineutrino; beta-plus: p -> n + e+ + neutrino', 'wrong neutrino type or a free proton decaying'),
'NU12': ('Radioactive decay law and half-life', 'N = N_0 (1/2)^(t/T); fraction left and time for a fraction', 'decayed vs remaining fraction'),
'NU13': ('Activity A = lambda N', 'activity proportional to number left; N from activity and half-life', 'activity treated as constant'),
'NU14': ('Mean life vs half-life', 'tau = T/ln 2 = 1/lambda', 'tau = T or T ln 2 upside down'),
'NU15': ('Two decay modes in parallel', 'lambda = lambda_1 + lambda_2, so 1/T = 1/T_1 + 1/T_2', 'adding half-lives'),
'NU16': ('Two radioactive substances compared over time', 'N_1/N_2 = (N_01/N_02) e^{-(lambda_1 - lambda_2) t}; equal activity at a time', 'comparing with one half-life'),
'NU17': ('Successive decay P -> Q -> R', 'Q rises, peaks, then falls; R rises to N_0; P falls exponentially', 'Q growing without limit'),
}
RULES = [  # (type, skill prefix, regex on question or None); first match wins
 ('DN06', "Einstein", r'sin|cos'), ('DN06', 'Stopping potential', r'\\vec\{E\}|cos\\left'), ('DN05', "Einstein", None),
 ('DN10', 'Stopping potential', r'Statement|Assertion|depends|not true|stopping potential,'), ('DN05', 'Stopping potential', None),
 ('DN08', 'Changing the light', r'veloc|speed'), ('DN07', 'Changing the light', r'twice|doubled|K_1|K_2|2f_0|frequency.*2'), ('DN07', 'Changing the light', None),
 ('DN10', 'Experimental observations', r'graph'), ('DN10', 'Experimental', None), ('DN10', 'Current versus', None),
 ('DN11', 'Graphs of', None), ('DN12', 'Photocurrent', None), ('DN13', 'Photoelectrons in a magnetic', None),
 ('DN02', 'Number of photons', None), ('DN03', 'Radiation pressure', None), ('DN04', 'Work function', None), ('DN01', 'Photon energy and momentum', None),
 ('DN23', 'Photon energy from accelerating', None), ('AT15', 'Photon energy from atomic', r'Fran|Frank|bombard'), ('AT18', 'Photon energy from atomic', r'free electron|approaching'), ('AT12', 'Photon energy from atomic', None),
 ('DN17', 'Comparing de Broglie', r'same de.?Broglie|equal|associated with the same'), ('DN16', 'Comparing de Broglie', r'accelerat|potential'), ('DN15', 'Comparing de Broglie', None),
 ('DN18', 'Photon versus', None), ('AT17', 'de Broglie wavelength with conservation', r'recoil'), ('DN19', 'de Broglie wavelength with conservation', None),
 ('AT06', 'Bohr orbits as standing', None), ('DN20', 'Thermal', None), ('DN21b', 'de Broglie wavelength of a particle whose', r'magnetic'), ('DN21a', 'de Broglie wavelength of a particle whose', None), ('DN14', 'de Broglie wavelength', None),
 ('DN22', 'Wave-particle', None), ('DN22', 'Davisson', None),
 ('AT01b', 'Alpha-particle', r'impact'), ('AT01a', 'Alpha-particle', r'closest|MeV'), ('AT02', 'Alpha-particle', None), ('AT02', 'Limits of the Rutherford', None),
 ('AT06', 'Angular momentum', r'Broglie|wavelength'), ('AT08a', 'Angular momentum', r'potential|U\(r\)'), ('AT08a', 'Angular momentum', r'magnetic field'), ('AT05', 'Angular momentum', None),
 ('AT04', 'Radius, speed', r'kinetic|K, P|total energy'), ('AT08a', 'Radius, speed', r'U_0|potential field'), ('AT03', 'Radius, speed', None),
 ('AT03', 'Hydrogen-like', r'radius|speed|ratio for the speed'), ('AT13', 'Hydrogen-like', None),
 ('AT15', 'Ionisation', r'electron beam|bombarded|electrons'), ('AT16', 'Ionisation', r'collides'), ('AT19', 'Ionisation', r'series'), ('AT09', 'Ionisation', None),
 ('AT07', 'Orbital period', None), ('AT08b', 'Other Bohr', r'muon'), ('AT08a', 'Other Bohr', None),
 ('AT11', 'Spectral series', r'shortest|lowest|smallest|limit|longest|largest|maximum wavelength|minimum'), ('AT12', 'Spectral series', r'different wavelengths|number of|maximum n'), ('AT10', 'Spectral series', None),
 ('AT12', 'Energy levels', r'number of'), ('AT09', 'Energy levels', None), ('AT17', 'Recoil', None), ('DN23', 'X-ray', None),
 ('NU01', 'Nuclear size', r'radius|R_0|size|\\ln'), ('NU02', 'Nuclear size', r'densit'), ('NU09b', 'Nuclear size', None),
 ('NU03', 'Mass defect', r'energy equivalent|mass defect in a particular|1 g|E and momentum'), ('NU05', 'Mass defect', r'binding energy for the following|fuse|combine|combined|break'), ('NU04', 'Mass defect', None),
 ('NU07', 'Nuclear fission', r'kg|reactor|days|gram|\bg\b|star'), ('NU09a', 'Nuclear fission', r'Match'), ('NU05', 'Nuclear fission', None),
 ('NU08', 'Nuclear reactions', r'rest|ratio 2'), ('NU09a', 'Nuclear reactions', r'fragments|hypothetical|explosive'), ('NU07', 'Nuclear reactions', r' kg'), ('NU06', 'Nuclear reactions', None),
 ('NU08', 'Alpha, beta', r'Q.value|Q value'), ('NU11', 'Alpha, beta', r'proton to neutron|correct nuclear process'), ('NU10', 'Alpha, beta', None),
 ('NU09b', 'Nuclear forces', None),
 ('NU17', 'Radioactive', r'first decays|in turn|disintegrates to another'), ('NU15', 'Radioactive', r'two different processes|two independent|simultaneous'),
 ('NU14', 'Radioactive', r'mean life|average life'), ('NU16', 'Radioactive', r'two radioactive|Two radioactive|N_A|N_1|n_2'), ('NU13', 'Radioactive', r'activity|Ci|disintegration rate|atomic weight'),
 ('NU12', 'Radioactive', None),
]
def classify(r):
    for t, pre, rx in RULES:
        if r['skill'].startswith(pre) and (rx is None or re.search(rx, r['question'])):
            return t
    return None
if __name__ == '__main__':
    rows = [r for r in csv.DictReader(open(SRC)) if r['exam'] == 'JEE Main' and r['subject'] == 'Physics' and r['chapter'] in CH]
    by = collections.defaultdict(list); un = []
    for r in rows:
        t = classify(r)
        (by[t].append(r) if t else un.append(r))
    out = []
    for t, (name, idea, trap) in T.items():
        ys = sorted(int(r['year']) for r in by[t] if r['year'][:4].isdigit())
        imp = sum(0.8 ** (2026 - y) * (1.25 if y >= 2025 else 1) for y in ys)
        out.append(dict(id=t, name=name, deciding_idea=idea, trap=trap, n_all=len(ys), n_2019_26=sum(y >= 2019 for y in ys),
                        years=dict(collections.Counter(ys)), last=max(ys) if ys else None, importance=round(imp, 3),
                        asked_2019_26=any(y >= 2019 for y in ys)))
    out.sort(key=lambda x: -x['importance'])
    json.dump(dict(chapter='Modern Physics', source='Bhokal JEE Main Physics: Dual Nature, Atoms, Nuclei', types=out,
                   unclassified=len(un)), open(os.path.join(D, 'types.json'), 'w'), indent=1)
    for o in out:
        print(f"{o['id']:6} {o['importance']:6.2f} {o['n_2019_26']:3} {o['n_all']:3} last {o['last']}  {o['name'][:55]}")
    print('unclassified', len(un), collections.Counter(r['skill'][:30] for r in un).most_common(8))
