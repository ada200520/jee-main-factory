# Builds chemical_bonding_chapter_test.json (the question data lives here). Run: python3 build_json.py
# Adapted from tests/modern-physics/build_json.py (same mcq()/num() helpers and output fields; ncert_line added per question).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = []
def mcq(types, level, shape, ideas, q, opts, ans, sol, oi, ncert=''):
    Q.append(dict(kind='mcq', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  options=dict(zip('ABCD', opts)), answer=ans, worked_solution=sol, option_ideas=oi, ncert_line=ncert))
def num(types, level, shape, ideas, q, ans, sol, slips, ncert=''):
    Q.append(dict(kind='numerical', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  answer_int=ans, worked_solution=sol, slip_answers=[dict(value=v, idea=i) for v, i in slips], ncert_line=ncert))
SI = ['Both Statement I and Statement II are correct', 'Both Statement I and Statement II are incorrect',
      'Statement I is correct but Statement II is incorrect', 'Statement I is incorrect but Statement II is correct']

# ---------------- MCQ: Lewis, octet, ionic, bond parameters ----------------
mcq(['KL04'], 2, 'single', ['formal charge = V - L - S/2'],
 r"In the Lewis structure of $\mathrm{N_2O}$ written as $\mathrm{N{\equiv}N{-}O}$ (the terminal N triply bonded to the central N, the central N singly bonded to O, every atom with an octet), the formal charges on the terminal N, the central N and the O atom are, respectively",
 [r'$-3,\ -3,\ -2$', r'$0,\ -1,\ +1$', r'$0,\ +1,\ -1$', r'$+1,\ +1,\ +2$'], 'C',
 r"1. Lone pairs: terminal N has one, central N none, O has three ($16$ valence electrons, $8$ in the four bonds). 2. Terminal N: $5 - 2 - \frac{6}{2} = 0$. Central N: $5 - 0 - \frac{8}{2} = +1$. O: $6 - 6 - \frac{2}{2} = -1$. 3. Answer $0, +1, -1$ (the charges add up to $0$, as they must for a neutral molecule).",
 {'A': 'subtracted all the shared electrons instead of half of them', 'B': 'reversed the sign of the formula (L + S/2 - V)', 'D': 'subtracted the number of lone PAIRS and the number of bonds instead of lone-pair electrons and half the shared electrons'},
 'NCERT Class 11 Ch. 4: formal charge on an atom = total valence electrons in the free atom - non-bonding (lone pair) electrons - (1/2) bonding (shared) electrons.')
mcq(['KL05'], 2, 'single', ['an odd total of valence electrons leaves one atom without an octet'],
 r"Which one of the following sets contains only odd-electron molecules?",
 [r'$\mathrm{NO,\ N_2O,\ ClO_2}$', r'$\mathrm{NO_2,\ N_2O_4,\ ClO_2}$', r'$\mathrm{Cl_2O,\ NO,\ NO_2}$', r'$\mathrm{NO,\ NO_2,\ ClO_2}$'], 'D',
 r"1. Count valence electrons: $\mathrm{NO}$ $5+6 = 11$, $\mathrm{NO_2}$ $5+12 = 17$, $\mathrm{ClO_2}$ $7+12 = 19$: all odd. 2. $\mathrm{N_2O}$ $10+6 = 16$, $\mathrm{N_2O_4}$ $34$, $\mathrm{Cl_2O}$ $14+6 = 20$: even. 3. Only set D is all odd.",
 {'A': 'took N2O as odd because N has an odd number of valence electrons (two N atoms make it even)', 'B': 'took the dimer N2O4 as odd like NO2', 'C': 'took Cl2O as odd like ClO2'},
 'NCERT Class 11 Ch. 4 (limitations of the octet rule): odd-electron molecules such as nitric oxide (NO) and nitrogen dioxide (NO2) cannot satisfy the octet rule for all atoms.')
mcq(['KL06'], 1, 'single', ['electron-deficient centres (Be, B, Al) have fewer than eight electrons'],
 r"In which one of the following molecules does the central atom have fewer than eight electrons in its valence shell?",
 [r'$\mathrm{NCl_3}$', r'$\mathrm{BCl_3}$', r'$\mathrm{PCl_5}$', r'$\mathrm{SCl_2}$'], 'B',
 r"1. B has 3 valence electrons; in $\mathrm{BCl_3}$ it forms three bonds and holds only $6$ electrons: incomplete octet. 2. $\mathrm{NCl_3}$: 3 bond pairs + 1 lone pair = 8; $\mathrm{SCl_2}$: 2 bond pairs + 2 lone pairs = 8; $\mathrm{PCl_5}$: 10 (expanded, not incomplete).",
 {'A': 'counted only the three bond pairs of N and forgot its lone pair', 'C': 'confused an expanded octet (10 electrons) with an incomplete one', 'D': 'counted only the two bond pairs of S and forgot its two lone pairs'},
 'NCERT Class 11 Ch. 4: incomplete octet of the central atom: in some compounds the number of electrons around the central atom is less than eight, as in LiCl, BeH2 and BCl3.')
mcq(['KL07'], 1, 'single', ['expanded octet needs vacant d orbitals: only from period 3 onwards'],
 r"Which one of the following molecules does NOT exist?",
 [r'$\mathrm{NF_5}$', r'$\mathrm{PF_5}$', r'$\mathrm{SF_4}$', r'$\mathrm{XeF_4}$'], 'A',
 r"1. Five bonds need ten electrons on the central atom, an expanded octet, which needs vacant d orbitals. 2. N is in period 2: it has no 2d orbitals, so $\mathrm{NF_5}$ cannot form. 3. P, S and Xe (period 3 and beyond) can expand: $\mathrm{PF_5}$, $\mathrm{SF_4}$, $\mathrm{XeF_4}$ are known.",
 {'B': 'thought P, like N, cannot go beyond an octet', 'C': 'thought S cannot hold 10 electrons', 'D': 'thought noble gases form no compounds'},
 'NCERT Class 11 Ch. 4 (expanded octet): elements in and beyond the third period have 3d orbitals available for bonding besides 3s and 3p, e.g. PF5, SF6, H2SO4.')
mcq(['KL08', 'BP02'], 3, 'side_by_side', ['resonance: bond order of equivalent bonds = total bond order / number of equivalent bonds (HCOO- 3/2, CO3^2- 4/3)', 'higher bond order = shorter bond'],
 r"Which one of the following is the correct increasing order of the carbon-oxygen bond length in $\mathrm{CO}$, $\mathrm{CO_2}$, $\mathrm{HCOO^-}$ (formate ion), $\mathrm{CO_3^{2-}}$ and $\mathrm{CH_3OH}$?",
 [r'$\mathrm{CO < CO_2 < HCOO^- < CO_3^{2-} < CH_3OH}$', r'$\mathrm{CO < CO_2 < CO_3^{2-} < HCOO^- < CH_3OH}$', r'$\mathrm{CH_3OH < CO_3^{2-} < HCOO^- < CO_2 < CO}$', r'$\mathrm{CO_2 < CO < HCOO^- < CO_3^{2-} < CH_3OH}$'], 'A',
 r"1. Bond orders: $\mathrm{CO}$ triple bond, $3$; $\mathrm{CO_2}$ two C=O, $2$. 2. Resonance: in $\mathrm{HCOO^-}$ one C=O and one C$-$O$^-$ are shared by two equivalent C$-$O bonds, bond order $(2+1)/2 = 1.5$; in $\mathrm{CO_3^{2-}}$ one C=O and two C$-$O$^-$ spread over three bonds, $(2+1+1)/3 = 4/3$. 3. $\mathrm{CH_3OH}$: single bond, $1$. 4. Higher bond order, shorter bond: $3 > 2 > 1.5 > 1.33 > 1$ gives $\mathrm{CO < CO_2 < HCOO^- < CO_3^{2-} < CH_3OH}$.",
 {'B': 'resonance step failed: took the carbonate bond as the stronger one (more equivalent structures read as more double-bond character)', 'C': 'bond-length rule failed: thought a higher bond order gives a longer bond (order reversed)', 'D': 'Lewis step failed: took CO as a double bond like CO2 (missed the triple bond of CO)'},
 'NCERT Class 11 Ch. 4 (resonance): CO3^2- and CO2 are resonance hybrids, all equivalent bonds identical and intermediate; NCERT Class 11 Ch. 4 (bond order): with increase in bond order, bond length decreases (CO triple bond, CO2 double bonds).')
mcq(['CC01'], 2, 'single', ["Fajans: a larger anion, a smaller cation and a higher cation charge all raise covalent character"],
 r"Consider the following statements. I. $\mathrm{LiI}$ has more covalent character than $\mathrm{LiF}$. II. $\mathrm{NaCl}$ has more covalent character than $\mathrm{AlCl_3}$. III. $\mathrm{SnCl_4}$ has more covalent character than $\mathrm{SnCl_2}$. The correct statements are",
 [r'I and III only', r'I and II only', r'III only', r'I only'], 'A',
 r"1. I: the same cation $\mathrm{Li^+}$ distorts the large, soft $\mathrm{I^-}$ far more than the small $\mathrm{F^-}$: $\mathrm{LiI}$ is more covalent (true). 2. II: $\mathrm{Al^{3+}}$ is smaller and more highly charged than $\mathrm{Na^+}$, so it polarises $\mathrm{Cl^-}$ much more: $\mathrm{AlCl_3}$ is the more covalent (false). 3. III: $\mathrm{Sn^{4+}}$ carries a higher charge (and is smaller) than $\mathrm{Sn^{2+}}$: more polarising, $\mathrm{SnCl_4}$ more covalent (true). 4. I and III only.",
 {'B': 'reversed the cation-charge side of the rule: judged II true and III false', 'C': 'reversed the anion side of the rule: judged I false (thought the smaller anion gives more covalent character)', 'D': 'thought the oxidation state of the same metal does not change its polarising power (judged III false)'},
 "NCERT Class 11 Ch. 4 (polarity of bonds, Fajans): the smaller the size of the cation and the larger the size of the anion, the greater the covalent character; the greater the charge on the cation, the greater the covalent character.")
mcq(['BP01'], 2, 'single', ['energy minimum of the H2 curve = bond length and bond enthalpy; energy is released'],
 r"Two hydrogen atoms approach each other from a large distance. Which statement about the potential energy curve of the system is correct?",
 [r'At $74\ \mathrm{pm}$ the energy is zero, because attraction and repulsion cancel there; $435.8\ \mathrm{kJ\,mol^{-1}}$ is released when $1$ mol of $\mathrm{H_2}$ forms.',
  r'The energy keeps falling as the nuclei come closer than $74\ \mathrm{pm}$, so the full $435.8\ \mathrm{kJ\,mol^{-1}}$ is released only when the nuclei are as close as they can get.',
  r'At $74\ \mathrm{pm}$ the energy is minimum, but $435.8\ \mathrm{kJ\,mol^{-1}}$ must be supplied to the atoms to bring them to this minimum.',
  r'At $74\ \mathrm{pm}$ the energy is minimum; $435.8\ \mathrm{kJ\,mol^{-1}}$ is released when $1$ mol of $\mathrm{H_2}$ forms, which is its bond enthalpy.'], 'D',
 r"1. As the atoms approach, attraction (electron-nucleus) first wins and the energy falls. 2. At $74\ \mathrm{pm}$ attraction balances repulsion: energy minimum, the bond length. 3. Energy is RELEASED in reaching the minimum ($435.8\ \mathrm{kJ\,mol^{-1}}$), equal to the bond dissociation enthalpy; closer than $74\ \mathrm{pm}$ the energy rises steeply.",
 {'A': 'took the zero of energy (separated atoms) as the bond-length point instead of the minimum', 'B': 'forgot that nucleus-nucleus repulsion makes the energy rise steeply at short distance', 'C': 'thought bond formation absorbs energy'},
 'NCERT Class 11 Ch. 4 (orbital overlap concept, H2): at 74 pm the net force of attraction balances the repulsion and the system has minimum energy; 435.8 kJ/mol of energy is released, and the same is the bond enthalpy of H2.')
mcq(['BP04', 'BP03'], 3, 'side_by_side', ['F2 bond enthalpy is below Cl2 (lone-pair repulsion in small F2)', 'C-X bond enthalpy falls from C-F to C-I (larger atom, longer bond)'],
 r"Given below are two statements. Statement I: The bond dissociation enthalpy of $\mathrm{Cl_2}$ is greater than that of $\mathrm{F_2}$. Statement II: The bond enthalpy of carbon-halogen bonds increases from C$-$F to C$-$I, because a larger halogen atom forms a longer bond. In the light of the above statements, choose the correct answer.",
 SI, 'C',
 r"1. Statement I: F atoms are very small; the lone pairs on the two F atoms repel strongly, weakening F$-$F, so $\mathrm{Cl_2} > \mathrm{F_2}$ (NCERT order $\mathrm{Cl_2 > Br_2 > F_2 > I_2}$): correct. 2. Statement II: a larger atom gives a longer bond with poorer overlap, hence a WEAKER bond: C$-$F $>$ C$-$Cl $>$ C$-$Br $>$ C$-$I: incorrect. 3. I correct, II incorrect.",
 {'A': 'judged Statement II correct: thought a longer bond is stronger', 'B': 'failed both ideas', 'D': 'judged Statement I wrong: applied the size rule to F2 and missed its lone-pair repulsion exception'},
 'NCERT Class 12 p-block (group 17): bond dissociation enthalpy order Cl2 > Br2 > F2 > I2; the smaller enthalpy of F2 is due to large electron-electron repulsion among the lone pairs; NCERT Class 11 Ch. 4: bond length increases and bond enthalpy decreases with atomic size.')

# ---------------- MCQ: VSEPR and shapes ----------------
mcq(['VS01'], 3, 'single', ['the shape names only atom positions; lone pairs take positions of the electron geometry'],
 r"Among $\mathrm{H_2O,\ NH_3,\ BF_3,\ PCl_3,\ SCl_2,\ SiH_4}$ and $\mathrm{AsH_3}$, the numbers of molecules that are trigonal pyramidal and bent are, respectively",
 [r'$0$ and $0$', r'$3$ and $2$', r'$4$ and $2$', r'$5$ and $0$'], 'B',
 r"1. Electron pairs on the centre: $\mathrm{H_2O}$ 2 bp + 2 lp (bent); $\mathrm{NH_3}$, $\mathrm{PCl_3}$, $\mathrm{AsH_3}$ 3 bp + 1 lp (trigonal pyramidal); $\mathrm{BF_3}$ 3 bp, no lone pair (trigonal planar); $\mathrm{SCl_2}$ 2 bp + 2 lp (bent); $\mathrm{SiH_4}$ 4 bp (tetrahedral). 2. Pyramidal $3$, bent $2$.",
 {'A': 'named the electron-pair geometry (tetrahedral) instead of the shape, so nothing is pyramidal or bent', 'C': 'took every AB3 molecule as pyramidal (missed that B in BF3 has no lone pair)', 'D': 'called every molecule with a lone pair on the centre pyramidal (missed that two lone pairs give a bent shape)'},
 'NCERT Table 4.7: AB3E (NH3) trigonal pyramidal, AB2E2 (H2O) bent; NCERT Table 4.6: AB3 (BF3) trigonal planar, AB4 (CH4) tetrahedral; the shape describes the positions of the atoms only.')
mcq(['VS03'], 2, 'single', ['six electron pairs: two lone pairs sit trans, square planar'],
 r"In $\mathrm{XeF_4}$ the two lone pairs on Xe occupy positions that are",
 [r'opposite each other ($180^\circ$ apart), leaving the four F atoms in a square plane',
  r'adjacent ($90^\circ$ apart), giving a see-saw shape',
  r'in the equatorial plane of a trigonal bipyramid ($120^\circ$ apart)',
  r'$109.5^\circ$ apart, in a tetrahedral arrangement'], 'A',
 r"1. Xe: $8$ valence electrons, $4$ used in Xe$-$F bonds, $2$ lone pairs: $6$ electron pairs, octahedral arrangement. 2. Two lone pairs repel least when trans ($180^\circ$). 3. The four F atoms lie in a square plane: square planar.",
 {'B': 'placed the lone pairs cis (90 degrees), where lone pair-lone pair repulsion is largest', 'C': 'used five electron pairs (trigonal bipyramid) instead of six', 'D': 'used four electron pairs (tetrahedron)'},
 'NCERT Class 12 p-block (group 18) and NCERT Table 4.7: XeF4 (AB4E2) has square planar shape.')
mcq(['VS05'], 3, 'single', ['add the anion charge / subtract the cation charge before counting lone pairs'],
 r"The shapes of $\mathrm{ClF_2^+}$, $\mathrm{H_3O^+}$ and $\mathrm{IF_6^+}$ are, respectively",
 [r'bent, trigonal planar, octahedral', r'linear, T-shaped, distorted octahedral', r'bent, trigonal pyramidal, octahedral', r'tetrahedral, tetrahedral, octahedral'], 'C',
 r"1. $\mathrm{ClF_2^+}$: Cl has $7 - 1 = 6$ electrons, $2$ in bonds, $2$ lone pairs: 4 pairs, bent. 2. $\mathrm{H_3O^+}$: O has $6 - 1 = 5$, $3$ in bonds, $1$ lone pair: 4 pairs, trigonal pyramidal. 3. $\mathrm{IF_6^+}$: $7 - 1 = 6$, all $6$ in bonds, no lone pair: octahedral.",
 {'B': 'added the cation charges instead of subtracting them', 'A': 'named H3O+ from its three H atoms and missed the lone pair on O', 'D': 'named the electron-pair geometry instead of the shape'},
 'NCERT Class 11 Ch. 4 (Lewis structures): for cations one electron is subtracted for each positive charge; NCERT Table 4.7: AB2E2 bent, AB3E trigonal pyramidal; NCERT Table 4.6: AB6 octahedral.')
mcq(['VS06'], 2, 'single', ['seven electron pairs: IF7 pentagonal bipyramidal; XeF6 (six F + one lone pair) distorted octahedral'],
 r"The shapes of $\mathrm{IF_7}$ and $\mathrm{XeF_6}$ are, respectively",
 [r'pentagonal bipyramidal, distorted octahedral', r'pentagonal bipyramidal, regular octahedral', r'distorted octahedral, pentagonal bipyramidal', r'pentagonal planar, distorted octahedral'], 'A',
 r"1. $\mathrm{IF_7}$: 7 bond pairs, no lone pair: pentagonal bipyramidal. 2. $\mathrm{XeF_6}$: 6 bond pairs + 1 lone pair = 7 pairs; the lone pair distorts the octahedron: distorted octahedral.",
 {'B': 'ignored the lone pair on Xe in XeF6', 'C': 'swapped the two shapes', 'D': 'used the shape of XeF5^- (five F + two lone pairs) for IF7'},
 'NCERT Class 12 p-block: IF7 is pentagonal bipyramidal (interhalogen table); XeF6 has seven electron pairs (6 bonding + 1 lone pair) and a distorted octahedral structure.')
mcq(['VS07'], 3, 'single', ['same number of atoms and same total valence electrons = same shape'],
 r"How many of the following pairs consist of two species with the same shape? $(\mathrm{CO_3^{2-}},\ \mathrm{NO_3^-})$, $(\mathrm{NH_3},\ \mathrm{BF_3})$, $(\mathrm{CH_4},\ \mathrm{NH_4^+})$, $(\mathrm{CO_2},\ \mathrm{N_2O})$, $(\mathrm{SO_2},\ \mathrm{CO_2})$, $(\mathrm{H_3O^+},\ \mathrm{NH_3})$",
 [r'$1$', r'$3$', r'$4$', r'$6$'], 'C',
 r"1. Count atoms and total valence electrons: $\mathrm{CO_3^{2-}}$, $\mathrm{NO_3^-}$ 4 atoms, 24 e (both trigonal planar); $\mathrm{CH_4}$, $\mathrm{NH_4^+}$ 5 atoms, 8 e (tetrahedral); $\mathrm{CO_2}$, $\mathrm{N_2O}$ 3 atoms, 16 e (linear); $\mathrm{H_3O^+}$, $\mathrm{NH_3}$ 4 atoms, 8 e (pyramidal). 2. $\mathrm{NH_3}$ (8 e) vs $\mathrm{BF_3}$ (24 e): pyramidal vs planar; $\mathrm{SO_2}$ (18 e) vs $\mathrm{CO_2}$ (16 e): bent vs linear. 3. Four pairs.",
 {'A': 'rejected every pair whose charges differ (kept only CO2 and N2O)', 'B': 'missed that N2O (16 electrons, like CO2) is linear', 'D': 'judged by the formula type alone (counted NH3/BF3 and SO2/CO2 as well)'},
 'NCERT Class 11 Ch. 4: CO3^2- and NO3^- are trigonal planar, CH4 and NH4+ tetrahedral, NH3 pyramidal, CO2 linear, SO2 angular; species with the same number of atoms and valence electrons have similar Lewis structures.')
mcq(['VS08'], 2, 'single', ['in a trigonal bipyramid each axial bond pair has three bond pairs at 90 degrees, each equatorial only two: axial bonds are longer'],
 r"Which statement about the P$-$Cl bonds in a $\mathrm{PCl_5}$ molecule (gas phase) is correct?",
 [r'All five P$-$Cl bonds are equal in length.', r'The three equatorial P$-$Cl bonds are longer than the two axial ones.', r'The two axial P$-$Cl bonds are longer because they have a higher bond order than the equatorial bonds.', r'The two axial P$-$Cl bonds are longer because each axial bond pair has three bond pairs at $90^\circ$, while each equatorial bond pair has only two.'], 'D',
 r"1. $\mathrm{PCl_5}$ is trigonal bipyramidal: three equatorial bonds at $120^\circ$ in a plane, two axial bonds perpendicular to it. 2. Each axial bond pair is at $90^\circ$ to the three equatorial pairs; each equatorial pair is at $90^\circ$ to only the two axial pairs. 3. More repulsion pushes the axial bonds out: they are slightly longer. All bonds are single (same bond order).",
 {'A': 'ignored the axial-equatorial difference of a trigonal bipyramid', 'B': 'reversed the repulsion argument (thought equatorial bond pairs feel more repulsion)', 'C': 'gave the right fact with a bond-order reason (all P-Cl bonds are single)'},
 'NCERT Class 11 Ch. 4 (hybridisation, PCl5): the two axial bonds suffer more repulsion from the equatorial bond pairs and are therefore slightly longer and weaker than the equatorial bonds.')
mcq(['VS10', 'VS12'], 2, 'side_by_side', ['lone-pair rule (CH4 > NH3 > H2O)', 'centre atom down the group (NH3 > PH3)'],
 r"Consider the following statements about bond angles. I. The H$-$C$-$H angle in $\mathrm{CH_4}$ is larger than the H$-$N$-$H angle in $\mathrm{NH_3}$. II. The H$-$O$-$H angle in $\mathrm{H_2O}$ is larger than the H$-$N$-$H angle in $\mathrm{NH_3}$. III. The H$-$N$-$H angle in $\mathrm{NH_3}$ is larger than the H$-$P$-$H angle in $\mathrm{PH_3}$. The correct statements are",
 [r'II and III only', r'I and III only', r'I only', r'II only'], 'B',
 r"1. I and II (lone-pair rule, four electron pairs each): $\mathrm{CH_4}$ no lone pair ($109.5^\circ$) $>$ $\mathrm{NH_3}$ one ($107.8^\circ$) $>$ $\mathrm{H_2O}$ two ($104.5^\circ$): I true, II false. 2. III (centre atom down the group): the larger, less electronegative P holds the bond pairs farther apart, $\mathrm{NH_3}$ $107.8^\circ$ $>$ $\mathrm{PH_3}$ $93.6^\circ$: true. 3. I and III only.",
 {'A': 'reversed the lone-pair rule (judged I false and II true)', 'C': 'reversed the centre-atom rule (judged III false)', 'D': 'reversed both rules (two failed ideas: the house "both wrong" option)'},
 'NCERT Class 11 Ch. 4 (VSEPR): lone pair-lone pair > lone pair-bond pair > bond pair-bond pair repulsion; CH4 109.5 deg, H2O 104.5 deg; NCERT Class 12 p-block (group 15 hydrides): H-M-H angle NH3 107.8 deg, PH3 93.6 deg.')
mcq(['VS13'], 2, 'single', ['compare the base angle of the electron geometry first (180 > 120 > 109.5 > 90)'],
 r"Which one of the following is the correct decreasing order of bond angle: O$-$C$-$O in $\mathrm{CO_2}$, O$-$S$-$O in $\mathrm{SO_2}$, H$-$C$-$H in $\mathrm{CH_4}$, and the smallest F$-$S$-$F angle in $\mathrm{SF_6}$?",
 [r'$\mathrm{CO_2 > CH_4 > SO_2 > SF_6}$', r'$\mathrm{CO_2 > SO_2 > CH_4 > SF_6}$', r'$\mathrm{SO_2 > CO_2 > CH_4 > SF_6}$', r'$\mathrm{CO_2 = SF_6 > SO_2 > CH_4}$'], 'B',
 r"1. Electron geometries: $\mathrm{CO_2}$ linear ($180^\circ$), $\mathrm{SO_2}$ trigonal planar arrangement (base $120^\circ$; the lone pair closes it only slightly, about $119^\circ$), $\mathrm{CH_4}$ tetrahedral ($109.5^\circ$), $\mathrm{SF_6}$ octahedral ($90^\circ$). 2. A lone pair trims a few degrees; it cannot carry $\mathrm{SO_2}$ from the $120^\circ$ family below the $109.5^\circ$ family. 3. $\mathrm{CO_2 > SO_2 > CH_4 > SF_6}$.",
 {'A': 'ranked by lone pairs across different electron geometries (put SO2 below CH4 because of its lone pair)', 'C': 'put bent SO2 above linear CO2 (thought the lone pair opens the angle)', 'D': 'took the 180 degree trans angle of the octahedron for SF6'},
 'NCERT Table 4.6/4.7: BeCl2 linear 180 deg, BF3 trigonal planar 120 deg, CH4 109.5 deg, SF6 octahedral 90 deg; NCERT Class 12 p-block: SO2 angular, O-S-O 119.5 deg.')

# ---------------- MCQ: hybridisation, VBT ----------------
mcq(['HY01'], 2, 'single', ['hybrid orbitals = sigma bonds + lone pairs on the atom; pi bonds do not count'],
 r"In which one of the following sets is every named atom $sp^2$ hybridised?",
 [r'$\mathrm{BCl_3}$ (B), $\mathrm{NH_3}$ (N), $\mathrm{C_2H_4}$ (each C)', r'$\mathrm{BCl_3}$ (B), $\mathrm{C_2H_4}$ (each C), $\mathrm{HCHO}$ (C)', r'$\mathrm{BF_3}$ (B), $\mathrm{C_2H_4}$ (each C), $\mathrm{C_2H_2}$ (each C)', r'$\mathrm{BCl_3}$ (B), $\mathrm{C_2H_4}$ (each C), $\mathrm{H_2O}$ (O)'], 'B',
 r"1. Steric number = sigma bonds + lone pairs: B in $\mathrm{BCl_3}$/$\mathrm{BF_3}$ $3 + 0$; each C of $\mathrm{C_2H_4}$ $3 + 0$; C of HCHO $3 + 0$: all $sp^2$. 2. N in $\mathrm{NH_3}$ $3 + 1$ ($sp^3$); C of $\mathrm{C_2H_2}$ $2 + 0$ ($sp$); O in $\mathrm{H_2O}$ $2 + 2$ ($sp^3$).",
 {'A': 'counted the attached atoms only and missed the lone pair on N', 'C': 'counted the pi bond of ethyne as a third domain (pi bonds take no hybrid orbital)', 'D': 'took the bent shape of H2O as sp2 (missed that its two lone pairs make four pairs)'},
 'NCERT Class 11 Ch. 4 (hybridisation): sp2 in BCl3 and C2H4, sp in C2H2, sp3 in NH3 and H2O (lone pairs occupy hybrid orbitals); pi bonds are formed by unhybridised p orbitals.')
mcq(['HY02'], 2, 'single', ['steric number 5 = sp3d, 6 = sp3d2; lone pairs count'],
 r"The hybridisations of the central atoms in $\mathrm{ClF_3}$ and $\mathrm{BrF_5}$ are, respectively",
 [r'$sp^2$ and $sp^3d^2$', r'$sp^3d$ and $sp^3d$', r'$sp^3d$ and $sp^3d^2$', r'$sp^3d^2$ and $sp^3d^2$'], 'C',
 r"1. $\mathrm{ClF_3}$: Cl has $7$ valence electrons, $3$ in bonds, $2$ lone pairs: $3 + 2 = 5$ pairs, $sp^3d$. 2. $\mathrm{BrF_5}$: $7 - 5 = 2$ electrons, $1$ lone pair: $5 + 1 = 6$ pairs, $sp^3d^2$.",
 {'A': 'ignored the two lone pairs of Cl in ClF3', 'B': 'ignored the lone pair of Br in BrF5', 'D': 'put three lone pairs on Cl (treated ClF3 like a six-pair molecule)'},
 'NCERT Class 11 Ch. 4 (hybridisation involving d orbitals): five pairs sp3d (PCl5), six pairs sp3d2 (SF6); lone pairs occupy hybrid orbitals as in NH3 and H2O.')
mcq(['HY03'], 2, 'single', ['a new sigma bond to an electron-deficient centre changes its hybridisation; a lone pair turned into a bond pair does not'],
 r"In which one of the following changes does the hybridisation of the atom named in brackets remain the same? (Take $\mathrm{BeCl_2}$ as the gaseous, monomeric molecule.)",
 [r'$\mathrm{BF_3 + NH_3 \to F_3B{-}NH_3}$ (B)', r'$\mathrm{BeCl_2(g) + 2Cl^- \to BeCl_4^{2-}}$ (Be)', r'$\mathrm{SiF_4 + 2F^- \to SiF_6^{2-}}$ (Si)', r'$\mathrm{H_2O + H^+ \to H_3O^+}$ (O)'], 'D',
 r"1. O in $\mathrm{H_2O}$: 2 bond pairs + 2 lone pairs ($sp^3$); in $\mathrm{H_3O^+}$: 3 bond pairs + 1 lone pair ($sp^3$): a lone pair became a bond pair, the count stays $4$. 2. B: $sp^2 \to sp^3$; Be: $sp \to sp^3$; Si: $sp^3 \to sp^3d^2$: a new bond is added in each.",
 {'A': 'thought accepting a lone pair leaves B unchanged (looked at the donor N instead)', 'B': 'thought anion addition does not alter Be', 'C': 'thought Si stays sp3 because it keeps four of its old bonds'},
 'NCERT Class 11 Ch. 4 (hybridisation): the number of hybrid orbitals on an atom equals its electron pairs (bond pairs + lone pairs); each reaction is written in the question.')
mcq(['VB02'], 2, 'single', ['positive (in-phase) end-on overlap gives sigma; zero overlap = wrong symmetry; sigma stronger than pi'],
 r"Which statement about the overlap of atomic orbitals is correct ($z$ = internuclear axis)?",
 [r'End-on overlap of a $1s$ orbital with a $2p_z$ orbital along the $z$ axis, with lobes of the same sign facing each other, is a positive (in-phase) overlap and gives a $\sigma$ bond.',
  r'Zero overlap means that the two orbitals overlap with opposite phases.',
  r'Sideways overlap of two $2p_x$ orbitals gives a $\sigma$ bond.',
  r'A $\pi$ bond is stronger than a $\sigma$ bond because it has two regions of overlap.'], 'A',
 r"1. $s$ with $p_z$ along $z$: same sign lobes meet head-on, positive overlap: $\sigma$ bond (true). 2. Opposite phases = negative overlap; zero overlap is no net overlap (wrong orientation/symmetry). 3. Sideways $p_x$-$p_x$ overlap gives a $\pi$ bond. 4. $\pi$ overlap is smaller, so $\pi$ bonds are weaker than $\sigma$.",
 {'B': 'confused zero overlap with negative (out-of-phase) overlap', 'C': 'confused sideways (pi) with end-on (sigma) overlap', 'D': 'reversed sigma and pi strength'},
 'NCERT Class 11 Ch. 4 and Fig. 4.9: positive, negative and zero overlaps of s and p orbitals; NCERT Class 11 Ch. 4: sigma bond is formed by head-on overlap and is stronger than a pi bond, where overlap is to a smaller extent.')

# ---------------- MCQ: MO theory ----------------
mcq(['MO02'], 3, 'single', ['heteronuclear diatomic: bond order of the homonuclear species with the same total electrons'],
 r"Assume each heteronuclear species has the MO energy order and bond order of the homonuclear second-period species with the same total number of electrons. Which one of the following pairs contains two species with the same bond order?",
 [r'$\mathrm{CN^-}$ and $\mathrm{NO}$', r'$\mathrm{CO^+}$ and $\mathrm{NO}$', r'$\mathrm{NO^+}$ and $\mathrm{NO}$', r'$\mathrm{CO}$ and $\mathrm{NO^-}$'], 'B',
 r"1. Total electrons: $\mathrm{CN^-}$ $14$, $\mathrm{NO}$ $15$, $\mathrm{CO^+}$ $13$, $\mathrm{NO^+}$ $14$, $\mathrm{CO}$ $14$, $\mathrm{NO^-}$ $16$. 2. Bond orders like the homonuclear species with the same count: $13 \to 2.5$ (like $\mathrm{N_2^+}$), $14 \to 3$ ($\mathrm{N_2}$), $15 \to 2.5$ ($\mathrm{O_2^+}$), $16 \to 2$ ($\mathrm{O_2}$). 3. $\mathrm{CO^+}$ and $\mathrm{NO}$: both $2.5$.",
 {'A': 'ignored the charge of CN^- (took 13 electrons, bond order 2.5)', 'C': 'thought removing an electron does not change the bond order', 'D': 'added the charge of NO^- the wrong way (took 14 electrons, bond order 3)'},
 'NCERT Class 11 Ch. 4 (MOT): bond order = (Nb - Na)/2 with the energy order of the second-period homonuclear diatomics; the heteronuclear assumption is given in the question.')
mcq(['MO04'], 2, 'single', ['up to 14 electrons pi2p lies below sigma2p_z: B2 two unpaired pi electrons, C2 none'],
 r"Which of the molecules $\mathrm{B_2}$, $\mathrm{C_2}$, $\mathrm{N_2}$ and $\mathrm{O_2}$ are paramagnetic?",
 [r'$\mathrm{O_2}$ only', r'$\mathrm{C_2}$ and $\mathrm{O_2}$', r'$\mathrm{B_2}$, $\mathrm{C_2}$ and $\mathrm{O_2}$', r'$\mathrm{B_2}$ and $\mathrm{O_2}$'], 'D',
 r"1. Up to $\mathrm{N_2}$ the order is $\sigma_{2s}, \sigma^*_{2s}, (\pi_{2p_x} = \pi_{2p_y}), \sigma_{2p_z}$. 2. $\mathrm{B_2}$ (6 valence e): $\ldots\pi^1_{2p_x}\pi^1_{2p_y}$: 2 unpaired, paramagnetic. $\mathrm{C_2}$ (8): $\pi^2\pi^2$: diamagnetic. $\mathrm{N_2}$: diamagnetic. 3. $\mathrm{O_2}$: $\pi^{*1}_{2p_x}\pi^{*1}_{2p_y}$: paramagnetic. Answer $\mathrm{B_2}$ and $\mathrm{O_2}$.",
 {'A': 'forgot the two unpaired pi electrons of B2', 'B': 'used the O2-type order (sigma2p_z below pi2p) for B2 and C2', 'C': 'thought C2 also has unpaired electrons'},
 'NCERT Class 11 Ch. 4: for B2, C2, N2 the energy order is sigma2s < sigma*2s < (pi2px = pi2py) < sigma2pz; NCERT Class 11 Ch. 4: C2 is diamagnetic, O2 is paramagnetic.')
mcq(['VS11'], 1, 'single', ['same centre and lone pairs: more electronegative end atoms close the angle'],
 r"With the same central atom and the same number of lone pairs, more electronegative end atoms pull the bond pairs away from the central atom, so the bond pairs repel less and the bond angle closes. Using this rule (Pauling electronegativity: H $2.1$, F $4.0$), the correct pair of BOND ANGLE comparisons (F$-$N$-$F vs H$-$N$-$H, and F$-$O$-$F vs H$-$O$-$H) is",
 [r'bond angle $\mathrm{NF_3 > NH_3}$ and bond angle $\mathrm{OF_2 > H_2O}$', r'bond angle $\mathrm{NH_3 > NF_3}$ and bond angle $\mathrm{OF_2 > H_2O}$', r'bond angle $\mathrm{NH_3 > NF_3}$ and bond angle $\mathrm{H_2O > OF_2}$', r'bond angle $\mathrm{NH_3 = NF_3}$ and bond angle $\mathrm{H_2O = OF_2}$'], 'C',
 r"1. $\mathrm{NH_3}$ and $\mathrm{NF_3}$: same centre N with one lone pair; F ($4.0$) is far more electronegative than H ($2.1$), so the F$-$N$-$F angle is smaller: $\mathrm{NH_3 > NF_3}$. 2. $\mathrm{H_2O}$ and $\mathrm{OF_2}$: same centre O with two lone pairs; by the same rule $\mathrm{H_2O > OF_2}$.",
 {'A': 'used the rule backwards (thought electronegative end atoms widen the angle)', 'B': 'applied the rule to the one-lone-pair centre only (thought the two lone pairs on O reverse it)', 'D': 'thought the same central atom with the same lone pairs fixes the angle'},
 'Rule given in the question; NCERT Class 11 Ch. 4 (VSEPR): the bond angle is set by the repulsion between electron pairs on the central atom; NCERT Pauling electronegativities H 2.1, F 4.0. (Real values agree: NH3 107 > NF3 102 deg, H2O 104.5 > OF2 103 deg.)')
mcq(['MO06'], 2, 'single', ['LCAO: similar energy, same symmetry about the axis; n AOs give n MOs'],
 r"Consider the statements ($z$ = internuclear axis). I. A $2p_x$ orbital of one atom and a $2p_y$ orbital of the other atom do not combine to form a molecular orbital. II. From the $2s$ and $2p$ orbitals of two identical atoms, $8$ molecular orbitals are formed, of which $4$ are of $\pi$ type. III. Atomic orbitals of very different energies combine most effectively. The correct statements are",
 [r'I and II only', r'I, II and III', r'II only', r'I only'], 'A',
 r"1. I: $p_x$ and $p_y$ have different symmetry about $z$: zero net overlap, no MO (true). 2. II: $2 \times 4 = 8$ AOs give $8$ MOs: $\sigma_{2s}, \sigma^*_{2s}, \sigma_{2p_z}, \sigma^*_{2p_z}$ and $\pi_{2p_x}, \pi_{2p_y}, \pi^*_{2p_x}, \pi^*_{2p_y}$: four of $\pi$ type (true). 3. III: AOs must have the same or nearly the same energy (false).",
 {'B': 'thought a large energy gap helps combination', 'C': 'thought px and py of the two atoms combine', 'D': 'counted only the two bonding pi MOs (forgot pi*)'},
 'NCERT Class 11 Ch. 4: conditions for combination: same or nearly the same energy, same symmetry about the molecular axis, maximum overlap; the number of MOs formed equals the number of combining AOs.')
mcq(['MO07'], 2, 'single', ['sigma = psiA + psiB, sigma* = psiA - psiB (node between nuclei); pi density above and below the axis'],
 r"Which statement about molecular orbitals is correct ($z$ = internuclear axis)?",
 [r'$\sigma^*_{1s}$ has its greatest electron density between the two nuclei.',
  r'The $\pi_{2p_x}$ bonding MO has zero electron density on the internuclear axis; its density lies above and below the axis.',
  r'The bonding MO $\sigma$ is represented by $\psi_A - \psi_B$.',
  r'The $\pi^*_{2p_x}$ MO has no nodal plane perpendicular to the internuclear axis.'], 'B',
 r"1. $\pi_{2p_x}$ comes from sideways overlap of $p_x$ orbitals; the internuclear axis lies in their nodal plane, so density is above and below it (true). 2. $\sigma^*$ has a node between the nuclei; $\sigma = \psi_A + \psi_B$; $\pi^*$ has an extra nodal plane between the nuclei, perpendicular to the axis.",
 {'A': 'put antibonding density between the nuclei', 'C': 'swapped the signs of the bonding and antibonding combinations', 'D': 'missed the extra node of an antibonding pi MO'},
 'NCERT Class 11 Ch. 4: sigma = psiA + psiB, sigma* = psiA - psiB; pi bonding MO has electron density above and below the internuclear axis; antibonding MOs have a node between the nuclei.')

# ---------------- MCQ: polarity, H-bonding ----------------
mcq(['PO02'], 2, 'single', ['lone-pair moment adds to bond moments in NH3, opposes them when bond moments point away from the centre (NF3)'],
 r"In which one of the following molecules does the lone-pair moment on the central atom point in the SAME direction as the resultant of the bond moments?",
 [r'$\mathrm{NF_3}$', r'$\mathrm{BF_3}$', r'$\mathrm{PCl_3}$', r'$\mathrm{NH_3}$'], 'D',
 r"1. The lone-pair moment points from the central atom towards the lone pair. 2. $\mathrm{NH_3}$: N is more electronegative than H, so each N$-$H moment points towards N, and their resultant points the same way as the lone pair: they add ($\mu = 4.90\times10^{-30}$ C m). 3. $\mathrm{NF_3}$, $\mathrm{PCl_3}$: the halogen is more electronegative, bond moments point away from the centre and oppose the lone pair. $\mathrm{BF_3}$ has no lone pair.",
 {'A': "used electronegativity alone (F most electronegative) and missed that NF3's bond moments point away from N", 'B': 'thought B carries a lone pair', 'C': 'thought a lone pair always adds to the bond moments'},
 'NCERT Class 11 Ch. 4 (dipole moment): in NH3 the orbital dipole due to the lone pair is in the same direction as the resultant dipole of the N-H bonds, whereas in NF3 it is in the opposite direction; NH3 4.90e-30 C m, NF3 0.80e-30 C m.')
mcq(['HB02'], 1, 'single', ['an intramolecular H-bond stops association (o-nitrophenol); para isomer bonds intermolecularly'],
 r"Of 2-nitrophenol and 4-nitrophenol, the one with the higher boiling point and the kind of hydrogen bonding responsible are, respectively",
 [r'2-nitrophenol; intramolecular', r'2-nitrophenol; intermolecular', r'4-nitrophenol; intermolecular', r'4-nitrophenol; intramolecular'], 'C',
 r"1. In 2-nitrophenol the OH and $\mathrm{NO_2}$ groups are neighbours and form an H-bond inside the molecule; the molecules do not associate: lower boiling point. 2. In 4-nitrophenol the groups are far apart, so H-bonds form between molecules: association, higher boiling point.",
 {'A': 'thought an intramolecular H-bond raises the boiling point', 'B': 'thought the ortho isomer H-bonds with neighbouring molecules', 'D': 'gave the para isomer an H-bond within the molecule (its groups are too far apart)'},
 'NCERT Class 11 Ch. 4: intramolecular hydrogen bond, e.g. in o-nitrophenol, H is in between the two oxygen atoms; intermolecular H-bonding (association) raises the boiling point.')
mcq(['HB03'], 1, 'single', ['the more electronegative the atom bonded to H (more polar X-H bond), the stronger the H-bond'],
 r"A hydrogen bond X$-$H$\cdots$X between two molecules of the same compound becomes stronger as X, the atom to which H is covalently bonded, becomes more electronegative, because the X$-$H bond becomes more polar. On this basis, in which liquid is a single hydrogen bond between neighbouring molecules the strongest?",
 [r'$\mathrm{HF}$', r'$\mathrm{H_2O}$', r'$\mathrm{NH_3}$', r'$\mathrm{H_2S}$'], 'A',
 r"1. Electronegativity (Pauling, NCERT): F $4.0$ $>$ O $3.5$ $>$ N $3.0$ $>$ S $2.5$. 2. The most polar X$-$H bond is H$-$F, so $\mathrm{F{-}H\cdots F}$ is the strongest single H-bond.",
 {'B': 'confused the number of H-bonds per molecule (water forms more) with the strength of one bond', 'C': 'ordered by atom size or basicity instead of electronegativity', 'D': 'thought the larger S atom gives a stronger H-bond'},
 'NCERT Class 11 Ch. 4 (hydrogen bonding): when H is attached to a highly electronegative atom the electron pair is displaced towards that atom and H acquires a partial positive charge, which attracts the electronegative atom of another molecule; NCERT Pauling values F 4.0, O 3.5, N 3.0.')
mcq(['HB04'], 1, 'single', ['H-bonding is maximum in the solid and minimum in the gas'],
 r"The correct decreasing order of the extent of hydrogen bonding is",
 [r'liquid water at $373\ \mathrm{K}$ $>$ ice at $273\ \mathrm{K}$ $>$ water vapour at $373\ \mathrm{K}$', r'ice at $273\ \mathrm{K}$ $>$ liquid water at $373\ \mathrm{K}$ $>$ water vapour at $373\ \mathrm{K}$',
  r'water vapour at $373\ \mathrm{K}$ $>$ liquid water at $373\ \mathrm{K}$ $>$ ice at $273\ \mathrm{K}$', r'ice at $273\ \mathrm{K}$ $>$ water vapour at $373\ \mathrm{K}$ $>$ liquid water at $373\ \mathrm{K}$'], 'B',
 r"1. In ice every molecule is H-bonded in a fixed network: maximum. 2. On melting part of the network breaks; at $373\ \mathrm{K}$ even more. 3. In the vapour the molecules are far apart: minimum.",
 {'A': 'thought liquid water, being denser, has more H-bonds than ice', 'C': 'reversed the order', 'D': 'thought the vapour keeps more H-bonded pairs than the hot liquid'},
 'NCERT Class 11 Ch. 4: the magnitude of H-bonding depends on the physical state of the compound: it is maximum in the solid state and minimum in the gaseous state.')
mcq(['IM01', 'HB01'], 2, 'side_by_side', ['dispersion forces grow with molecular size (HCl < HBr < HI)', 'H-bonding (H on F, O, N) raises the boiling point far above heavier analogues'],
 r"London (dispersion) forces between similar molecules grow with molecular size. Given below are two statements. Statement I: The boiling points of the hydrogen halides $\mathrm{HCl}$, $\mathrm{HBr}$ and $\mathrm{HI}$ decrease in that order ($\mathrm{HCl > HBr > HI}$). Statement II: $\mathrm{H_2O}$ boils far above $\mathrm{H_2Se}$ although $\mathrm{H_2Se}$ is heavier, because of intermolecular hydrogen bonding in water. In the light of the above statements, choose the correct answer.",
 SI, 'D',
 r"1. Statement I: HCl, HBr, HI do not H-bond significantly; London forces grow with molecular size, so boiling points RISE: $\mathrm{HCl < HBr < HI}$: incorrect. 2. Statement II: O$-$H bonds make intermolecular H-bonds, absent in $\mathrm{H_2Se}$: correct. 3. I incorrect, II correct.",
 {'A': 'judged Statement I correct: thought the boiling point falls as the molecule gets larger', 'B': 'judged Statement II wrong: used molar mass alone and missed H-bonding in water', 'C': 'failed both ideas'},
 'NCERT Class 12 p-block (group 17 hydrogen halides table): boiling points HCl 189 K < HBr 206 K < HI 238 K, HF highest by H-bonding; the London-force rule is given in the question; NCERT Class 11 Ch. 4: H-bonding raises the boiling points of HF, H2O, NH3.')

# ---------------- INTEGER ----------------
num(['KL01'], 2, 'single', ['valence electrons = 8 - |lowest oxidation number|: Lewis symbol dots'],
 r"Two p-block elements Q and R form the ionic compounds $\mathrm{CaQ_2}$ and $\mathrm{Na_2R}$, in which Q and R show their lowest oxidation numbers. The total number of dots in the Lewis symbols of one Q atom and one R atom is ______.",
 13,
 r"1. In $\mathrm{CaQ_2}$, $\mathrm{Ca^{2+}}$ needs two $\mathrm{Q^-}$: lowest oxidation number $-1$, so the p-block element Q (a halogen) has $8 - 1 = 7$ valence electrons. 2. In $\mathrm{Na_2R}$, $\mathrm{R^{2-}}$: $8 - 2 = 6$ valence electrons. 3. Dots $= 7 + 6 = 13$.",
 [(3, 'took the size of the oxidation number (1 and 2) as the number of valence electrons'), (16, 'counted the electrons of the ions Q^- and R^2- (8 each) instead of the atoms')],
 'NCERT Class 11 Ch. 4 (Kossel-Lewis approach): the number of dots in a Lewis symbol equals the number of valence electrons; the common valence is 8 minus the number of dots.')
num(['KL02'], 3, 'single', ['full Lewis structure (charge in the electron total); count non-bonded electrons on every atom'],
 r"The total number of non-bonded (lone-pair) electrons on all the atoms in the Lewis structures of $\mathrm{CO_3^{2-}}$ and $\mathrm{CN^-}$ taken together is ______.",
 20,
 r"1. $\mathrm{CO_3^{2-}}$: $4 + 18 + 2 = 24$ valence electrons; one C=O and two C$-$O$^-$ use $8$, leaving $16$ non-bonded (C none; O: $4 + 6 + 6$). 2. $\mathrm{CN^-}$: $4 + 5 + 1 = 10$; the triple bond uses $6$, leaving $4$ (one lone pair on C, one on N). 3. $16 + 4 = 20$.",
 [(10, 'counted lone PAIRS instead of electrons'), (34, 'counted all the valence electrons, bonding ones included')],
 'NCERT Class 11 Ch. 4 (Lewis structures): total valence electrons (add for negative charge), single bonds first, then lone pairs to complete octets, multiple bonds where needed (CO3^2- and CN- shown in NCERT).')
num(['VS04'], 3, 'single', ['a doubly bonded O uses 2 electrons of the centre; lone pairs = (valence e - electrons used in bonds)/2'],
 r"The number of molecules from the following in which the central atom carries exactly ONE lone pair of electrons is ______. $\mathrm{SO_2,\ SO_3,\ SOCl_2,\ SO_2Cl_2,\ XeO_4,\ XeO_2F_2,\ POCl_3,\ ClO_2F}$",
 4,
 r"1. Electrons used by the centre: 2 for each =O, 1 for each Cl or F. 2. $\mathrm{SO_2}$ $6-4 = 2$ (1 lp); $\mathrm{SO_3}$ $0$; $\mathrm{SOCl_2}$ $6-2-2 = 2$ (1 lp); $\mathrm{SO_2Cl_2}$ $0$; $\mathrm{XeO_4}$ $0$; $\mathrm{XeO_2F_2}$ $8-4-2 = 2$ (1 lp); $\mathrm{POCl_3}$ $5-2-3 = 0$; $\mathrm{ClO_2F}$ $7-4-1 = 2$ (1 lp). 3. Four molecules.",
 [(1, 'counted each =O as using only one electron of the centre (like Cl or F)')],
 'NCERT Class 11 Ch. 4 (VSEPR): the shape depends on the number of valence shell electron pairs (bonded or non-bonded) around the central atom; a multiple bond is treated as a single super pair.')
num(['HY04'], 2, 'single', ['every hybridised atom contributes all its hybrid orbitals'],
 r"The total number of hybrid orbitals on all the carbon atoms of but-1-en-3-yne, $\mathrm{CH_2{=}CH{-}C{\equiv}CH}$, is ______.",
 10,
 r"1. The two $=$C atoms are $sp^2$: $3 + 3$ hybrid orbitals. 2. The two $\equiv$C atoms are $sp$: $2 + 2$. 3. Total $10$.",
 [(7, 'counted sigma bonds (7) instead of hybrid orbitals'), (4, 'counted hybridised atoms instead of orbitals'), (16, 'counted all four valence orbitals of each carbon, unhybridised p orbitals included')],
 'NCERT Class 11 Ch. 4: sp hybridisation gives two and sp2 three hybrid orbitals (ethyne, ethene); the number of hybrid orbitals equals the number of atomic orbitals that mix.')
num(['VB01'], 2, 'single', ['single = 1 sigma; double = 1 sigma + 1 pi; triple = 1 sigma + 2 pi; C-H bonds count'],
 r"The total number of $\sigma$ and $\pi$ bonds in the molecule $\mathrm{CH_2{=}C(C{\equiv}N){-}CH{=}O}$ is ______.",
 12,
 r"1. $\sigma$: C$-$H $3$; C=C $1$; C$-$CN $1$; C$\equiv$N $1$; C$-$CHO $1$; C=O $1$: $8$. 2. $\pi$: C=C $1$, C$\equiv$N $2$, C=O $1$: $4$. 3. $8 + 4 = 12$.",
 [(8, 'counted only sigma bonds'), (4, 'counted only pi bonds'), (9, 'forgot the three C-H sigma bonds')],
 'NCERT Class 11 Ch. 4: a single bond is a sigma bond; a double bond has one sigma and one pi, a triple bond one sigma and two pi bonds.')
num(['MO01'], 3, 'single', ['bond order = (Nb - Na)/2; bond order zero means the molecule does not exist, any positive value (even 0.5) means it can exist'],
 r"The number of species from the following that have a bond order of zero is ______. $\mathrm{He_2,\ He_2^+,\ H_2^-,\ Be_2,\ Li_2,\ Ne_2,\ B_2,\ Be_2^+}$",
 3,
 r"1. Bond orders $(N_b - N_a)/2$: $\mathrm{He_2}$ $(2-2)/2 = 0$; $\mathrm{He_2^+}$ $(2-1)/2 = 0.5$; $\mathrm{H_2^-}$ $(2-1)/2 = 0.5$; $\mathrm{Be_2}$ $(4-4)/2 = 0$; $\mathrm{Li_2}$ $1$; $\mathrm{Ne_2}$ $(10-10)/2 = 0$; $\mathrm{B_2}$ $1$; $\mathrm{Be_2^+}$ $(4-3)/2 = 0.5$. 2. Zero: $\mathrm{He_2}$, $\mathrm{Be_2}$, $\mathrm{Ne_2}$: $3$.",
 [(6, 'also counted the species with bond order 0.5 (He2+, H2-, Be2+), taking one antibonding electron as cancelling the bond'), (2, 'gave Ne2 a non-zero bond order (counted only its bonding 2p electrons)')],
 'NCERT Class 11 Ch. 4 (MOT, bond order): a positive bond order means a stable molecule, a negative or zero bond order means an unstable molecule; He2 and Be2 have bond order zero and do not exist.')
num(['IB01'], 2, 'single', ['the lattice enthalpy released pays for ionisation; electron gain releases energy'],
 r"For $\mathrm{Na(g) + Cl(g) \to NaCl(s)}$: ionisation enthalpy of Na $= 496\ \mathrm{kJ\,mol^{-1}}$, electron gain enthalpy of Cl $= -349\ \mathrm{kJ\,mol^{-1}}$, lattice enthalpy of NaCl $= 788\ \mathrm{kJ\,mol^{-1}}$. The energy released per mole of $\mathrm{NaCl(s)}$ formed is ______ kJ (nearest integer).",
 641,
 r"1. Steps: $\mathrm{Na(g) \to Na^+(g)}$ absorbs $496$; $\mathrm{Cl(g) \to Cl^-(g)}$ releases $349$; $\mathrm{Na^+(g) + Cl^-(g) \to NaCl(s)}$ releases the lattice enthalpy $788$. 2. Net released $= 788 + 349 - 496 = 641$ kJ.",
 [(292, 'left out the electron gain step'), (1633, 'added all three values as energy released'), (57, 'took the electron gain step as absorbed (|788 - 496 - 349|)')],
 'NCERT Class 11 Ch. 4 (ionic bond): the energy released in forming the crystal lattice (lattice enthalpy, NaCl 788 kJ/mol) pays for the ionisation enthalpy, and electron gain enthalpy may release energy.')
num(['MO03', 'MO08'], 3, 'chain', ['pi* electrons: O2 2, O2+ 1, O2- 1, O2^2- 0 unpaired', 'spin-only mu = sqrt(n(n+2)) BM'],
 r"The sum of the spin-only magnetic moments of $\mathrm{O_2}$, $\mathrm{O_2^+}$, $\mathrm{O_2^-}$ and $\mathrm{O_2^{2-}}$ is $x\times10^{-1}$ BM. The value of $x$ (nearest integer) is ______. (Spin-only moment $\mu = \sqrt{n(n+2)}$ BM, where $n$ = number of unpaired electrons; given $\sqrt2 = 1.414$, $\sqrt3 = 1.732$)",
 63,
 r"1. Electrons in $\pi^*_{2p}$: $\mathrm{O_2}$ $2$ (one in each, unpaired), $\mathrm{O_2^+}$ $1$, $\mathrm{O_2^-}$ $3$ (one unpaired), $\mathrm{O_2^{2-}}$ $4$ (paired): $n = 2, 1, 1, 0$. 2. $\mu = \sqrt{n(n+2)}$: $\sqrt8 = 2.828$, $\sqrt3 = 1.732$, $1.732$, $0$. 3. Sum $6.292$ BM $= 62.9\times10^{-1}$ BM, $x = 63$.",
 [(40, 'used mu = n instead of sqrt(n(n+2))'), (35, 'paired the two pi* electrons of O2'), (91, 'gave O2^2- two unpaired electrons')],
 'NCERT Class 11 Ch. 4: O2 has two unpaired electrons in pi*2px and pi*2py (paramagnetic); spin-only formula mu = sqrt(n(n+2)) BM (NCERT Class 12 d- and f-block).')
num(['VS02', 'PO01'], 4, 'chain', ['steric number 5: lone pairs equatorial (XeF2 linear, ClF3 and BrF3 T-shaped, SF4 see-saw)', 'symmetric shapes (linear, trigonal bipyramidal with identical atoms) are non-polar'],
 r"The number of polar molecules among the following is ______. $\mathrm{XeF_2,\ ClF_3,\ SF_4,\ PCl_5,\ PF_5,\ BrF_3}$",
 3,
 r"1. Shapes (lone pairs equatorial): $\mathrm{XeF_2}$ AB$_2$E$_3$ linear; $\mathrm{ClF_3}$, $\mathrm{BrF_3}$ AB$_3$E$_2$ T-shaped; $\mathrm{SF_4}$ AB$_4$E see-saw; $\mathrm{PCl_5}$, $\mathrm{PF_5}$ trigonal bipyramidal. 2. Linear XeF$_2$ and the trigonal bipyramids (identical atoms; axial and equatorial moments cancel separately) are non-polar. 3. Polar: $\mathrm{ClF_3}$, $\mathrm{SF_4}$, $\mathrm{BrF_3}$: $3$.",
 [(2, 'put the lone pairs axial: XeF2 bent (polar), ClF3 and BrF3 trigonal planar (non-polar)'), (4, 'thought every molecule with lone pairs on the centre is polar (counted XeF2)'), (5, 'thought unequal axial and equatorial bonds make PCl5 and PF5 polar')],
 'NCERT Table 4.7: AB2E3 linear (XeF2), AB3E2 T-shape (ClF3), AB4E see-saw (SF4); NCERT Class 11 Ch. 4 dipole moment: symmetrical molecules have zero dipole moment as bond dipoles cancel.')
num(['PO03'], 3, 'single', ['bond moment = q x d for each bond', 'net moment = vector sum: two equal moments at 120 degrees give one moment along their bisector, opposite to the third bond'],
 r"A hypothetical planar molecule $\mathrm{XY_2Z}$ has all three bond angles equal to $120^\circ$. Each X$-$Y bond carries partial charges $\pm0.20e$ separated by $150\ \mathrm{pm}$; the X$-$Z bond carries $\pm0.40e$ separated by $125\ \mathrm{pm}$; in every bond the outer atom carries the negative charge. Taking each bond moment as $q\times d$, the magnitude of the net dipole moment of the molecule is ______ $\times10^{-31}$ C m (nearest integer). ($e = 1.6\times10^{-19}$ C)",
 32,
 r"1. X$-$Y moment $= 0.20\times1.6\times10^{-19}\times1.50\times10^{-10} = 4.8\times10^{-30}$ C m; X$-$Z moment $= 0.40\times1.6\times10^{-19}\times1.25\times10^{-10} = 8.0\times10^{-30}$ C m. 2. The two X$-$Y moments at $120^\circ$ add to $2\times4.8\times\cos60^\circ = 4.8\times10^{-30}$ C m along their bisector, which points exactly opposite to X$-$Z. 3. Net $= 8.0 - 4.8 = 3.2\times10^{-30}$ C m $= 32\times10^{-31}$ C m.",
 [(176, 'added the three bond moments as numbers'), (80, 'thought the two X-Y moments cancel each other'), (16, 'took the two X-Y moments as adding to 2 x 4.8 along the bisector (ignored the 120 degree angle)')],
 'NCERT Class 11 Ch. 4 (polarity of bonds): dipole moment = charge x distance of separation (C m); in a polyatomic molecule the dipole moment is the vector sum of the bond dipoles (BF3 zero by cancellation).')

hdr = dict(title='JEE Main Chapter Test: Chemical Bonding and Molecular Structure', section='JEE Main', **{'class': '12'}, subject='Chemistry',
           chapter='Chemical Bonding and Molecular Structure', exam_target='jee_main', duration_minutes=150,
           marks=dict(correct=4, wrong=-1, blank=0), author='claude', date='2026-11-28',
           note='40 new questions covering 48 types (types.json), each type once; numerical answers are integers, wrong = -1.')
assert len(Q) == 40 and all(q['kind'] == 'mcq' for q in Q[:30]) and all(q['kind'] == 'numerical' for q in Q[30:])
for i, q in enumerate(Q, 1):
    q['id'] = f'cb-ct-{i:02d}'; q['number'] = i
    q['subject'] = 'Chemistry'; q['chapter'] = 'Chemical Bonding and Molecular Structure'; q['type'] = q['type_ids'][0]
    q['inspired_by'] = []
    q['originality_note'] = 'New question written for the type; not a copy or number swap of any Bhokal PYQ.'
json.dump(dict(header=hdr, questions=Q), open(os.path.join(D, 'chemical_bonding_chapter_test.json'), 'w'), indent=1, ensure_ascii=False)
print(len(Q), 'questions written')
