#!/usr/bin/env python3
"""Editorial EN translations of FCL-081 through FCL-262, source-pinned."""
from __future__ import annotations
import hashlib,json
from pathlib import Path

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
SOURCE=LAB/"scope/inventory_sol.json"
SOURCE_SHA="b6b90b69dd75d3e901268d8d7b211a649374240d0b5134c7b1fdbbaf0b477e32"
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_SHA
claims=json.loads(SOURCE.read_text(encoding="utf-8"))["claims"]
ROWS:dict[int,tuple[str,str,str]]={}
IG_CONTRACT=("One encoder and one transducer are shared by all preparations and adaptive policies; "
             "the action precedes the observation; all m persistent states are charged; the clock "
             "is external and no persistent seed is free. Parameters m,T,r are fixed before q tends to infinity.")

ROWS[81]=(
"For fixed m=2 and odd T=2k+1>=3 with n=2q+1, set c=T/(T^2-1), theta={k(q-k)/T}, v=T theta(1-theta), and tau={k theta}. In every residue class modulo T with theta>0, q^3(M_q-lambda_q) converges to C=c^2 v/[2(T-4 tau(1-tau)/v)]. If theta=0, GH is attained exactly for q>=k+1, equivalently q≡k (mod T). Together with CG, the binary coefficient is explicit at every fixed T: zero when T≡2 (mod 4) and 1/(8T^2) when T≡0 (mod 4). Relative and absolute success deficits on scales q^4 and q^(T+4) have coefficient T C.",
"Fix T before q. The l_T norm is optimized over nonnegative binary integer tensors. One encoder and one transducer serve every preparation and adaptive policy; action before observation; two persistent states, external clock, no free persistent seed. Probabilities are optimized. No general exact finite-q value or uniformity as T grows.",
"A: analytic proof with same-agent review; no compiled Lean statement of this formula."
)
ROWS[82]=(
"For fixed m=2 and odd T=2k+1, every integer minimizer eventually has its high degrees in layer k equal to the floor or ceiling of k(q-k)/T. In an obstructed class, exactly s=T theta modes take the ceiling. Any normalized limit of such optima concentrates the number of marked modes, within each layer after complementing the upper layer, on the two integers adjacent to k theta.",
"Eventual result with a threshold depending on T and the class; theta={k(q-k)/T}. The necessary limiting-support conditions are not claimed sufficient. No count of schedules or classification for every q.",
"A: analytic corollary with same-agent review; no compiled Lean statement."
)
ROWS[83]=(
"At T=5 and theta=3/5, exchanging four pairs of weight 1/30 and their complements preserves each layer degree and the law of the marked count J, with variance 4/25. It preserves the Rayleigh quotient 67/15 but breaks the eigenvector equation. The exact inverse energy becomes 3844575/658224704, strictly above 25/4288. Marginals and minimum variance therefore do not imply quadratic optimality.",
"Rational limiting tensor with 18 cells and high profile (2/5,2/5,2/5,-3/5,-3/5). The inverse equation is checked exactly. This concerns Phi, not a classification of finite-q spectral optima.",
"CE/A/X: analytic counterexample checked by an independent rational program. Lp: a compiled Lean core covers the 18 cells, universal minimum variance, Rayleigh quotient, eigenvector defect, and real energy; the before/after exchange comparison is not packaged as a full compiled theorem."
)
ROWS[84]=(
"Twenty-four exact witnesses cover every q class modulo T for T=3,5,7,9, with 2560 dominant cells and 328 seed cells. An independent checker verifies layer degrees, profiles, eigenvector directions, constants, and integer increments. The FCL-083 counterexample is checked as well.",
"Finite instances using Python standard-library exact fractions. The universal BO proof does not depend on these instances. Combinatorial certificates do not include optimized kernels and do not alone certify an asymptotic limit.",
"X: exact finite certificates and deterministic regeneration, including targeted and global checks; no compiled Lean theorem for this certificate family."
)
ROWS[85]=(
"For every nonzero realizable centered IG profile delta and B in its layer-degree polytope, let N=||delta||^2 and D=sum_j w_j frac((T-j)d*_L+j d*_H)(1-frac((T-j)d*_L+j d*_H)). Then T N>=D and Phi>=c^2 N^2/[2m(T N-D)] when T N>D. If T N=D, Phi is infinite. Finite equality holds exactly when every cell sum occupies the two adjacent integer translates around zero and L_B delta=(T-D/N)delta.",
IG_CONTRACT+" The profile is realizable and centered, B obeys the degree constraint for each layer, and N>0.",
"A: analytic proof with internal review; no compiled Lean statement."
)
ROWS[86]=(
"For m=3,T=4,r=1,n=3q+1, the limit of q^3(M_q-lambda_q) is 16/2025, 0, 16/2025, or 64/10125 when q modulo 4 is 0,1,2,3, respectively. In class 1, GH is attained exactly. Relative and absolute success deficits on scales q^4 and q^8 have coefficient 4C. No general exact finite-q value or classification of finite optima is asserted.",
IG_CONTRACT+" Here m=3,T=4,r=1,n=3q+1 and q is restricted to its stated class modulo 4.",
"A/X: analytic proof with independent review and exact rational witness checks; no compiled Lean statement of these constants."
)
ROWS[87]=(
"Four seeds, one period-four increment, three limiting witnesses, and nine regularizations are exactly certified. A checker independent of the generator recomputes 2592 recovery schedules and complete eigenvector equations.",
IG_CONTRACT+" This is a finite exact certificate for the m=3,T=4,r=1 classes, not an independent proof of the universal IG limit or a general finite-q formula.",
"X: exact finite certificates and byte-identical regeneration, with targeted and global checks; no compiled Lean theorem for these instance certificates."
)
ROWS[88]=(
"For a nonzero realizable rational profile delta, let D* be the minimum scalar variance over P and assume T N>D*. Equality in the lower bound c^2 N^2/[2m(T N-D*)] is equivalent to feasibility, on the minimum-variance face, of an invariant tensor satisfying dim(W^G)-1 covariance equations orthogonal to delta. Here W=U intersect eta-perp, and G preserves types and delta. If dim(W^G)=1, attainment is automatic; that dimension condition is sufficient, not necessary. Infeasibility has a rational Farkas certificate.",
IG_CONTRACT+" Parameters and profile are fixed; asymptotic use requires IG and integer recovery. The statement gives no general exact finite-q value.",
"A: analytic proof reviewed and corrected after independent criticism; no compiled Lean statement."
)
ROWS[89]=(
"For m=5,T=3,r=2 and q≡4 (mod 9), q^3(M_q-lambda_q) converges to 11502/978125, strictly above the scalar lower bound 324/27875. The minimum profile is unique up to symmetry. Minimum variance is feasible under the degree constraints, but no tensor attaining it for this profile satisfies the eigenvector equation. The optimal energy witness retains that variance. A forced incidence covariance is 34/81 instead of the required 188/405. A dual certificate on all 90 central cells and a 63-cell witness prove the constant; other profiles have strictly higher bounds. A seed and period-nine increment recover the full class. Relative and absolute success deficits on scales q^4 and q^7 have coefficient 3C.",
IG_CONTRACT+" Here m=5,T=3,r=2 and q≡4 (mod 9); asymptotic scope uses IG and integer recovery. No general exact finite-q value.",
"A/X: analytic proof with an independently checked rational certificate; no compiled Lean theorem for this instance."
)
ROWS[90]=(
"For m=3,T=5,r=1,n=3q+1, the limiting coefficient q^3(M_q-lambda_q) is 0,25/5184,175/41472,175/41472,25/5184 for t=(q-3) mod 5 equal to 0,1,2,3,4. AC is attained at the minimum profile, with L_B delta=(24/5)delta. Strict growth of AC excludes nonminimum profiles. Seeds cover all five classes with an increment of five; class 0 attains GH in the stabilized regime. Success-deficit coefficients are five times these values on scales q^4 and q^9.",
IG_CONTRACT+" Here m=3,T=5,r=1; asymptotic scope requires IG and integer recovery. No general exact finite-q value.",
"A/X: analytic proof with exact witnesses and independent checking; no compiled Lean theorem for these values."
)
ROWS[91]=(
"Two deterministic certificates regenerate byte for byte. Checks cover 90 dual inequalities, 15 inverse equations, 864 schedules, four ternary witnesses, and five seeds. Independent rechecking of 702 exploratory systems finds 671 feasible, 21 degree obstructions, and 10 eigenvector obstructions.",
IG_CONTRACT+" Finite exact systems and the preceding instance classes only. Checking exploratory systems does not certify that the generator covers all parameters or orbits; asymptotic claims still require IG and integer recovery.",
"X: independent exact finite checking and deterministic regeneration, including a deliberately corrupted off-support dual rejected by the tests; no compiled Lean theorem."
)
ROWS[92]=(
"For T=3, m=2r+1, even r>=2, and q≡1+3r/2 modulo 3r(r+1)/gcd(r+2,6), a covariance forced at a marked vertex prevents scalar equality at the minimum profile, despite a nonempty minimum-variance face and integer seeds.",
IG_CONTRACT+" r is even and fixed before q; m=2r+1,T=3, with q in the stated arithmetic class.",
"A/X: analytic proof with independent finite rational checks; no compiled Lean scope identified."
)
ROWS[93]=(
"For the FCL-092 family with even r>=4, q^3(M_q-lambda_q) converges to C(r)=3r^2(r+1)^2(108r^4+5r^3-160r^2-28r+48)/[16(2r+1)^5(12r^4+13r^3-12r^2-18r-4)], strictly above AC. Nonminimum profiles are eventually excluded.",
"Fix even r>=4 and T=3 before q; use the full stated arithmetic class. The r=2 case is treated separately by VO. No general exact finite-q value.",
"A/X: analytic proof with a universal rational identity-and-sign certificate; no compiled Lean statement."
)
ROWS[94]=(
"When 0<=L<=Lambda I, eigenvector defect and excess variance quantitatively bound the gap above the scalar bound. The reciprocal inequality E>=N^2/(Lambda N-V-rho/Lambda) yields the VO bound 5832/498575 by projection onto six classes.",
"Nonzero delta, extended inverse energy, and the convention for a zero denominator. Finite equality in the reciprocal bound requires rho=0.",
"A/X: analytic proof corrected after review, with independent rational calculations; no compiled Lean scope identified."
)
ROWS[95]=(
"The FX certificate checks thirteen central orbits, 29 signs, and all rational identities for r>=4 by a polynomial degree bound <=352 and 353 distinct exact roots. Ten tests include eight deliberately corrupted inputs that are rejected.",
"The operational theorem still requires even integer r, FC, and IG. Universal scope of the identities explicitly uses the degree bound; scope of the signs uses translated coefficients.",
"X: independent deterministic certificate for a bounded algebraic reduction, not a standalone universal IG theorem; no compiled Lean scope identified."
)
ROWS[96]=(
"Central integer profiles are exactly those whose degrees are integral in [0,q+sigma], whose centered sums vanish in each mode, and whose total high centered sum vanishes. A layer-by-layer construction realizes them.",
IG_CONTRACT+" m,T>=2, 0<r<m, q>=0, and central layer masses a,b>=0.",
"A: constructive analytic proof with independent integer checks; no compiled Lean statement of this historical formulation."
)
ROWS[97]=(
"The IG profile list D_s has an explicit finite description through congruences, zero sums, a norm bound, and persistent constraints when u=0 or 1. P_deg=lcm(den u_L,den u_H) is a sufficient period for the limit q^3(M_q-lambda_q).",
IG_CONTRACT+" Apply the CP.5 threshold. P_deg need not be minimal; when h=0 the complementary constraints remain in force.",
"A: analytic proof; no compiled Lean statement of this particular period identification."
)
ROWS[98]=(
"For m=3,T=2,r=1, odd q, and fixed profile (a,-a,0),(b,-b,0) with integral a,b, the optimal energy leaves the minimum-variance face strictly if and only if 0<min(|a|,|b|)<max(|a|,|b|)/2.",
"The minimization is constrained to the stated fixed profile, which is not a minimum profile. The zero profile retains the global GH optimum. No new global constant is claimed.",
"A/X: analytic fixed-profile proof with an independent rational certificate; no compiled Lean scope identified."
)
ROWS[99]=(
"For T=2 and delta=(u,v), the extended inverse energy is at least max(||u||^2,||v||^2). If ||v||>=||u||, equality at ||v||^2 is equivalent to Bv=-u.",
"B is doubly stochastic; singularities are allowed; any layer constraints present remain imposed.",
"A: analytic proof; no compiled Lean scope identified."
)
ROWS[100]=(
"A global IG minimum can be attained by a profile whose degrees differ by at most one within each mode/type block. Such a profile is parameterized by T high totals with a prescribed sum.",
"Fix m,T,r; use eventual CP profiles and the IG bound. This does not restrict the search to minimum-norm profiles.",
"A/X: reviewed analytic proof with an independent rational certificate; no compiled Lean scope identified."
)

ROWS[101]=(
"At fixed T, every asymptotic IG constant is a real algebraic number of degree at most D(T), independent of m,r,s; D(T) may be chosen of the form (4T+1)^[O(4^T)].",
"IG contract in a class modulo P_deg, with m>=2, 0<r<m, T>=2. The T=2, r=m/2 case has coefficient zero. No general rationality or finite-q value is asserted.",
"A: reviewed analytic proof; the classical real-elimination step was not executed. No compiled Lean scope is claimed."
)
ROWS[102]=(
"A theoretical exact algorithm computes IG constants in time polynomial in the numerical value of m when horizon T is fixed.",
"No practical efficiency or polynomial complexity in log(m) is claimed. Quantifier elimination was not implemented; finite tests check only the rational compression.",
"A: reviewed complexity/existence proof; no implemented general exact solver or compiled Lean theorem."
)
ROWS[103]=(
"On a rational face where the circuit quadratics factor into rational linear forms, a finite optimum in the relative interior has rational energy and a rational witness.",
"Fix a rational profile; all circuits in a basis factor as stated, and the optimum lies in the relative interior of the face considered. A boundary optimum requires passage to its minimal face.",
"A: reviewed analytic proof; no compiled Lean scope identified."
)
ROWS[104]=(
"For the archived fixed minimum profile m=24,T=12,r=5,q≡74 (mod 95), min_P E=min_face E=22447514/22539019 although V_min=71336/9025 exceeds D_AC=12816/9025.",
"This is the certificate's fixed profile, not the minimum over all profiles. Its profile coefficient is 101294406925/688278891631104; no new global IG constant is computed.",
"X: independent rational certificate, deterministic reproduction, and corruption rejection. Fixed-profile result, not a global analytic or Lean theorem."
)
ROWS[105]=(
"Two equal-norm profiles outside the same orbit are incomparable under the class of all invariant convex functions: each can have the larger value for a suitable function in that class.",
"The acting group is the finite group of allowed permutations. The observation does not compare the values of IG energy itself.",
"A: direct analytic proof after review; no compiled Lean scope identified."
)
ROWS[106]=(
"At two rounds, every eventually realizable rational CP profile has rational optimal energy and a rational coupling B.",
"T=2, m>=2, 0<r<m; persistent CP constraints, zero modal sums, and zero total high charge. The minimum is continuous over B at a fixed profile, not a finite-q spectral optimum.",
"A/X: analytic proof with independent rational certificates; no compiled Lean theorem for this fixed-profile result."
)
ROWS[107]=(
"Optimal energy of CP profiles at two rounds is a piecewise rational quadratic form on a rational polyhedral conic subdivision of the centered charges.",
"Fix m,r and alpha=|m-2r|/max(r,m-r)<1. The description covers all centered charges; CP selects the eventually integral profiles. No polynomial-time complexity is claimed for the implemented enumeration.",
"A/X: reviewed analytic proof with eleven strict-positive-multiplier cases; no compiled Lean scope identified."
)
ROWS[108]=(
"Irrational optimal energy requires that, on every optimal support, parallelogram exchanges fail to span the full kernel of the layer-marginal constraints.",
"Fixed rational profile and finite energy; use a minimal optimal support in the full compressed polytope. A nonfactorable arbitrary basis is insufficient. This is a necessary condition only.",
"A: reviewed analytic proof; no compiled Lean scope identified."
)
ROWS[109]=(
"For the archived profile m=8,T=3,r=3,q≡1 (mod 45), optimal energy is 213083/95243, and all optima lie in a proper subface of the minimum-variance face.",
"Certificate-specific profile, not the minimum over all profiles in the class. Orbit 18 is forced to zero by a strict dual gap 6006600/221249489.",
"X: independent rational certificate for a fixed profile; no global IG or compiled Lean theorem."
)
ROWS[110]=(
"If stationary circuit quadratics on a support face successively factor into rational subspaces on which they vanish, then every optimum in that face's relative interior has rational energy.",
"Rational profile, finite energy, and a complete exact factorization tree; factorization follows restriction at each branch. A single chain suffices if it contains the optimal potential. Failure of one factorization order does not prove that no tree exists.",
"A/X: reviewed analytic proof with a finite exact factorization tree and structural corruption tests; no compiled Lean scope identified."
)
ROWS[111]=(
"All optima of the compressed boundary-profile problem m=8,T=3,r=3,q≡1 (mod 45) form a two-dimensional rational trapezoid with maximal support 14 and four vertices.",
"Fix the AO.3 profile and numbering: x=w9, y=w14, 0<=y<=1/15, 0<=x<=1/9+y. This does not classify nonsymmetrized lifts or finite-q integer schedules.",
"A/X: reviewed analytic proof with exact primal/dual coordinate bounds and corruption tests; no compiled Lean scope identified."
)
ROWS[112]=(
"The factorization criterion for rationality needs only to span the image of the stationary quadratics; directions that vanish as forms on gauge classes may be quotiented out.",
"Rational profile; finite optimum in the relative interior of the chosen support; rational factors and a positive rational reference point. Use complete forms after mode compression.",
"A: analytic proof of a corrected proposal; no compiled Lean scope identified."
)
ROWS[113]=(
"For m=4,T=3,r=1,q≡2 (mod 3), profiles with zero high charge and the same centered integral low triple in each mode have an explicit rational energy with three branches.",
"Let d1<=d2<=d3 and sum d=0. Interior branch: ||d||^2+6d2^2/5; if 11d2<5d1: 27d3^2/16; if 5d3<11d2: 27d1^2/16. Eventually CP-realizable; fixed-profile result, not a new global constant.",
"A/X: reviewed analytic formula with rational certificates and 540 dual inequalities; no compiled Lean scope identified."
)
ROWS[114]=(
"At an IG saddle point, bipartition exchanges preserving the high counts in both parts force the two potential sums to be countermonotone.",
"Positive labelled cells remain in the same layers after crossing. The condition is necessary only. Its three-round forest corollary requires potentials to be injective within each block.",
"A: direct analytic proof with a related primary antecedent audited; no compiled Lean scope identified."
)
ROWS[115]=(
"There exists a three-round CP profile whose minimum energy is irrational of degree four: m=4,T=3,r=1,q≡2 (mod 3), with low triples (-10,0,10),(-11,0,11),(-14,0,14) and zero high charges.",
"q>=44 in the stated class. The continuous minimum is over all 54 central cells at this fixed profile. E is approximately 282.8098347301651; its quartic is given in the IP proof. The zero profile is admissible and the global constant in this class is zero.",
"A/X: algebraic analytic certificate with independent exact checking of 54 inequalities; fixed-profile irrationality, not global IG irrationality. No compiled Lean theorem."
)
ROWS[116]=(
"The optimal coupling for the IP profile is unique, has 18 positive cells, and admits no entirely rational optimal coupling.",
"Same fixed profile as FCL-115. The 20 dual-tight cells satisfy a column-rank-20 system of marginal and inverse equations.",
"A/X: reviewed analytic proof with exact rank and two modular checks; no compiled Lean scope identified."
)
ROWS[117]=(
"The IP profile has a rational-mass witness and a global rational dual that enclose its optimal energy within an exact interval narrower than 2^-100.",
"The masses are limiting incidences, not operational kernels. The interval alone does not prove irrationality; that conclusion uses the IP algebraic certificate.",
"X: independent Fraction certificate with primal, dual, polynomial, root, and bound corruption tests; no compiled Lean scope identified."
)
ROWS[118]=(
"The optimal energy of a rational G-invariant profile is rational if dim(U^G)<=2, or if dim(U^G)=3 and G fixes a mode.",
"P is a compact rational polytope with per-layer marginals; G preserves types and modes; delta in U is rational and G-invariant; a B0 positive definite on U exists. Exclude T=2,r=m/2. The conclusion is about the value, not a general rational realizing coupling.",
"A: reviewed analytic proof; no compiled Lean scope identified."
)
ROWS[119]=(
"At m=2,T=5,r=1,q≡3 (mod 5), the fixed profile with high charges (3,3,3,-2,-7)/5 has optimal Phi equal to 2675/164016.",
"Low charges are the opposites. This is a nonminimum fixed profile with complete primal/dual checks on 20 cells and integer seeds q=23,28; it does not replace the global constant.",
"A/X: exact reconstruction and an independent 40-inequality checker; no compiled Lean scope identified."
)
ROWS[120]=(
"The IP counterexample reduces to low triples (-4,0,4),(-5,0,5),(-6,0,6): optimal energy has degree four, E approximately 52.4033740715007, and the unique coupling has 18 positive cells.",
"m=4,T=3,r=1,q≡2 (mod 3); exact feasibility begins at q=20, with seeds q=20,26. The minimal polynomial is 2025E^4-406701E^3+30389427E^2-999141867E+12161336473. The profile is nonminimum and global IG equals zero. No minimality in memory, horizon, or amplitude is asserted.",
"A/X: reviewed algebraic proof with independent exact bounds narrower than 2^-100, integer seeds, and corruption tests; no compiled Lean scope identified."
)

ROWS[121]=(
"Two global three-round IG energies are determined: (m,r,q class)=(11,4,29 or 39 mod 42) gives C=63438732/5486524417, and (12,5,2 mod 35) gives C=848578325/72370962432.",
"All eventual CP profiles are considered, with norm bounds and exhaustive comparison of minimum profiles. These are asymptotic constants, not exact finite-q spectral values.",
"A/X: reviewed analytic proofs with independent rational checks whose finite scope is explicit; no compiled Lean instance theorem identified."
)
ROWS[122]=(
"Fifteen of eighteen formerly open archived profiles are strictly excluded from the global minimum, and the other three are closed rationally; twelve fixed-profile energies remain open.",
"Only the named round-23 archive, using fourteen Farkas certificates, one variance obstruction, and exact competitors. No universal extrapolation.",
"A/X: reviewed analytic finite-case arguments with independent rational checks; no general Lean closure claim."
)
ROWS[123]=(
"For T>=3, every globally optimal profile satisfies N<=T E0<=(T-1)N0/(T-2), where E0 is also the exact minimum when B is fixed at B0.",
"Fix m,T,r and a CP class; B0 is uniform within each layer. Minimization at fixed B0 does not assert that B0 is optimal over B.",
"A/X: reviewed analytic proof with independent finite rational checks; no compiled Lean scope identified."
)
ROWS[124]=(
"At fixed T>=3, O_T(m^(T-1)) BR profiles suffice; together with FA, the theoretical exact cost is O_T(m^(T-1) poly(log m)).",
"m is measured numerically. No quantifier-elimination engine was run, no general finite-q optimum is obtained, and no general rationality is inferred.",
"A: reviewed theoretical algorithmic bound with finite rational checks only; no implemented solver or compiled Lean theorem."
)
ROWS[125]=(
"The Lambda norm bound is attained if f_L=f_H=f and l f, r f, T f are integers. A noncommensurate infinite family obeys formula SE.4.",
"The necessary conditions f_L=f_H and integral T f when h>0 are not by themselves a general sufficiency statement. Two examples have certificates; the universal product proof is separate.",
"A/X: reviewed analytic proof and independent finite rational checks; no compiled Lean scope identified."
)
ROWS[126]=(
"The integer hull of binary axial 2x2x2 tables with integer marginals is characterized exactly by the two parity cuts PG.4.",
"T>=1, marginals in [0,T], including degenerate margins. The proof uses vertices and truncations.",
"A/X: reviewed analytic proof with independent finite rational checks; no compiled Lean scope identified."
)
ROWS[127]=(
"For the balanced two-group profile, PG.1-2 exactly characterize feasibility of zero charge sums, with a rational decomposition into at most five tables per layer.",
"h>0, f_L=f_H=f in (0,1), integral T f, and nonintegral r f. The statement concerns eight compressed counts, not a bound on labelled cells.",
"A/X: reviewed analytic proof with independent finite rational checks; no compiled Lean scope identified."
)
ROWS[128]=(
"When h>0, the global constant attains the Lambda norm bound if and only if f_L=f_H=f and T f is integral. Then C_s=c_IG^2 f(1-f)/2 with a rational limiting witness.",
"Fix m,T,r and a CP class of q under the full IG contract, including all preparations and adaptive policies. The f=0 case is direct. This does not decide rationality in strict classes or their finite-q optima.",
"A/X: reviewed analytic iff proof and independent rational checks; no compiled Lean statement of this special equality criterion identified."
)
ROWS[129]=(
"Three classes have exact global witnesses; two other minimum profiles for m=9,T=3,r=4,q≡4 (mod 10) are infeasible on the zero-charge face. Thus not every minimum profile attains equality.",
"The classes are m=9,T=3,r=4,q≡4 (mod 10); m=8,T=4,r=3,q≡9 (mod 15); and m=10,T=15,r=1,q≡8 (mod 27). Evidence includes three primal witnesses, two Farkas certificates, six seeds, and 279 dual orbits.",
"A/X: reviewed analytic class arguments with independent exact rational checks; no compiled Lean scope identified."
)
ROWS[130]=(
"At T=3, h>0, f_L=f_H=f, and integral 3f, all minimum profiles attaining the Lambda norm bound are exactly those in interval S3.1 after normalizing to f=1/3.",
"CP-admissible profiles; complement marked indices when f=2/3; apply the criterion mode by mode.",
"A/X: reviewed and sharpened analytic proof with exact comparison to three earlier certificates; no compiled Lean scope identified."
)
ROWS[131]=(
"Global equality C_s=Lambda is equivalent to f_L=f_H. This equality implies integral T f and den(f) divides gcd(m/gcd(m,r),T).",
"All IG parameters, including h=0. No classification of strict classes follows.",
"A/X: reviewed analytic proof with exact finite checks; no compiled Lean scope identified."
)
ROWS[132]=(
"For T>=3, N0>0, and T N0>2D, g(N)=N^2/(T N-D) is strictly increasing for N>=N0. Nonminimum profiles have energy at least g(N0+2).",
"A strict upper bound below that threshold eventually forces every integer optimum onto the two adjacent roundings. The threshold is existential.",
"A/X: reviewed analytic proof with finite exact checks; no compiled Lean scope identified."
)
ROWS[133]=(
"For k=0 or k=T-1, global energy equals g(N0), every minimizer has norm N0, and a rational witness exists.",
"T>=2 under CP/IG; N0=0 is direct. Eight finite checks are separate from the proof.",
"A/X: reviewed analytic proof with distinct finite checks; no compiled Lean special-case claim."
)
ROWS[134]=(
"The class m=14,T=3,r=5,q≡31 (mod 135) has global energy 71407/18176. In two further classes, with m=15 and m=33, all nonminimum profiles are excluded.",
"The energies 288/107 and 1567500/247501 for m=15 and m=33 are optimal only for the same specified fixed profile; the global minima of those classes remain open.",
"A/X: reviewed analytic and finite exact checks. The m=15 and m=33 values are fixed-profile only; no compiled Lean scope identified."
)
ROWS[135]=(
"A balanced CP profile of norm N0+2 can have a convex permutation orbit hull containing no minimum profile.",
"The counterexample is m=11,T=3,r=4,q≡29 (mod 42). It refutes this reduction method, not global sufficiency of N0.",
"CE/A/X/L: analytic counterexample and exact checks; a compiled Lean counterexample covers the whole eventual CP class and excludes all minimum CP profiles from the full orbitope."
)
ROWS[136]=(
"At any horizon, every rational profile identical across modes, with at most two charges per type and zero mean within each type, has rational optimal energy, potential, and coupling.",
"B0 is positive on U. This is fixed-profile rationality, not global CP optimality. Computation uses O(T^2) two-dimensional quadratics and O(T^8) rational operations, excluding bit complexity and reconstruction.",
"A/X: reviewed analytic proof with finite exact checks; no compiled Lean scope identified."
)
ROWS[137]=(
"At T=3, F(delta)>=W/(2+alpha) by projection onto block means. Every block-constant profile with norm greater than N0 is strictly dominated.",
"IG layer marginals are retained. The continuous projection is not claimed to preserve CP and gives no additive bound.",
"A/X: reviewed analytic proof with finite exact checks; no compiled Lean scope identified."
)
ROWS[138]=(
"MB: minimum energy extended to rational charge populations is convex, positively homogeneous, and invariant under mode permutations.",
"IG marginals remain separate by layer; fix finite categories. For integer populations the extension is exactly equivalent to the original problem.",
"A/X: reviewed analytic proof with separate finite rational checks; no compiled Lean scope claimed for this historical statement."
)
ROWS[139]=(
"RP: if r f_H is integral, the identical minimum profile is globally optimal and has rational energy and rational witnesses at every horizon.",
"CP/IG contract; the case in which B0 already has zero energy is handled separately. Without divisibility, only a rational relaxation bound and values for dilations divisible by den(r f_H) are given.",
"A/X: reviewed analytic proof with separate finite rational checks; no compiled Lean theorem for the full RP conclusion identified."
)
ROWS[140]=(
"PB: the canonical profile of norm N0, with high counts floor(r f_H) or ceil(r f_H), always attains the global minimum over all CP profiles.",
"All IG parameters and an eventually admissible nonempty CP class. This is an existence result without general uniqueness; it asserts neither global rationality nor optimality of the AC face.",
"A/X/L: reviewed analytic proof and separate rational checks; the asymptotic PB.1 statement is compiled in Lean for every admissible nonempty eventual CP class. No classification of small-q optima."
)

ROWS[141]=(
"UD represents the global IG constant by a polynomial maximization with at most 24 real variables, O(T^5) quadratic constraints, and at most two linear gauges.",
"Use two canonical mode groups; omit empty categories. The maximum is attained. Joint convexity is not asserted.",
"A/X: reviewed analytic reduction with separate finite rational checks; no compiled Lean theorem for this exact representation identified."
)
ROWS[142]=(
"The algebraic degrees of global IG constants are bounded by an absolute constant independent of m,T,r,q. A theoretical exact algorithm is polynomial in numerical T and the bit lengths of the other parameters.",
"Consequence of UD and BPR 14.16. Exponents are not optimized; no quantifier-elimination engine was run. The claim is not polynomial in log T and implies no general rationality.",
"A/X: reviewed analytic and theoretical complexity proof with separate finite checks; no implemented general solver or compiled Lean statement."
)
ROWS[143]=(
"AM gives F(delta)>=E_rel^2/(E_rel-b)>=E_rel+b, where b=T(x-y)^2 sum_t(j_t-r f_H)^2/m.",
"Minimum profiles and an exchangeable dual with coordinates x,y; E_rel>0 and a positive denominator. Extension to nonbinary profiles is refuted.",
"A/X: reviewed analytic proof with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[144]=(
"The classes m=15,T=3,r=6,q≡4 (mod 9) and m=33,T=3,r=12,q≡29 (mod 42) have GLOBAL energies 288/107 and 1567500/247501 and a unique orbit of optimal profiles.",
"The respective constants are 3888/334375 and 41895000/3623662141. This closes the fixed-profile values of FCL-134; coupling uniqueness is not asserted.",
"A/X: reviewed analytic global comparisons and separate finite rational checks; no compiled Lean instance theorem identified."
)
ROWS[145]=(
"Three interior global witnesses for (m,T,r,q class)=(12,4,4,0),(8,5,3,4),(8,6,3,1) have energies 8/3, 275/184, 21/11 and constants 16/2025, 1546875/398688256, 4725/1362944, respectively.",
"Use the archived CP periods. RP/EP establishes asymptotic optimality; these are not exact finite-q spectral optima.",
"A/X: reviewed analytic proofs with separate rational checks; no compiled Lean instance theorem identified."
)
ROWS[146]=(
"CS: z_L=-r and z_H=m-r form a common eigenvector for every L_B, with eigenvalue lambda=T-h(m-h)/(T r l)>0. The global problem reduces to 17 real variables.",
"IG/PB contract; the T=2,r=m/2 exception already has zero coefficient. At most five useful potentials and six independent marginals per layer.",
"A/X: reviewed analytic reduction with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[147]=(
"CS: every global IG coefficient has an optimal limiting coupling supported on at most 16 orbits, independently of m and T.",
"Linear stationarity followed by complementarity on tight LP columns. The bound 16 does not apply to labelled cells, simulator memory, or finite schedules; minimality of 16 is not proved.",
"A/X: reviewed analytic proof with separate finite rational checks; no compiled Lean universal statement."
)
ROWS[148]=(
"CS: such an optimal witness can be chosen over a real algebraic field of absolutely bounded degree.",
"Apply BPR sampling to the maximizers of a 17-variable problem, then solve a linear system. The theoretical algorithm is polynomial in numerical T and parameter bit lengths; no quantifier-elimination engine was run.",
"A/X: reviewed analytic existence proof with separate rational checks; no compiled Lean universal degree theorem."
)
ROWS[149]=(
"CS: for every epsilon>0, rational couplings with the same marginals approximate optimal energy on the same support of at most 16 orbits.",
"Weights are strictly positive on the chosen support, so the PSD kernel is constant and energy is continuous. No general rational optimum follows.",
"A/X: reviewed analytic approximation proof with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[150]=(
"NX: at T=3,k=1 with canonical mode groups 2+1 and eight positive categories, two sparse-marking inequalities imply rational global optimal value, potential, and coupling.",
"The inequalities are rho_A+alpha_S+min(1,2alpha_A)<=1 and alpha_A+rho_S+min(1,2rho_A)<=1. The example m=13,r=6,q≡26 (mod 63) has left sides 37/42 and 20/21; its numerical optimum was not computed.",
"A/X: reviewed analytic conditional theorem with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[151]=(
"The classes m=9,T=3,r=4,q≡6 and m=14,T=3,r=5,q≡93 (mod 135) have global energies 56/27 and 55473/20123. The second refutes equal optimal contrasts between the mode groups.",
"The constants are 2800/177147 and 1010995425/86581058816. The contrast difference is 57/40246 for each type. Connectivity certifies uniqueness of the potential modulo gauges, not of the coupling.",
"A/X: reviewed analytic global proofs with separate exact rational checks; the second is a counterexample to equal contrasts. No compiled Lean instance theorem identified."
)
ROWS[152]=(
"A canonical three-round transport circuit has an irreducible rank-four quadratic form and a feasible exposed edge.",
"This obstructs a global fan of linear sectors. It does not imply irrational optimal energy or that the circuit is active at a global maximizer.",
"A/X: reviewed analytic construction with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[153]=(
"CT-ext: for T=3,k=1, the invariant 2+1 transports restricted within each layer to zero/one marked or two/three marked have rational optimal energy and coupling when the restricted problem is feasible and finite.",
"Each restricted layer is a segment or point with a factorized circuit. Global rationality still requires a global optimum to lie in this restriction; that is not automatic.",
"A/X: reviewed analytic conditional theorem with exact rational identities; no compiled Lean scope identified."
)
ROWS[154]=(
"BX oracle: orbital transport at a rational potential can be optimized exactly in time polynomial in the full binary input length of the parameters and potential.",
"Canonical PB with eight integer category counts; separation uses a convex quadratic. The KP/GLS algorithm is theoretical and was not implemented.",
"A/X: reviewed analytic algorithmic proof with separate finite rational checks; no running general oracle or compiled Lean scope claimed."
)
ROWS[155]=(
"BX approximation: the global value can be approximated within epsilon in time polynomial in the input bit length and log(1/epsilon).",
"Use the centered hypograph with explicit radii; T>=3 uses UR, whereas T=2 has constant dimension. No generic oracle was executed.",
"A/X: reviewed theoretical approximation proof with separate finite checks; no implemented general oracle or compiled Lean theorem."
)
ROWS[156]=(
"BX height: E_IG/m has absolutely bounded algebraic degree and minimal-polynomial height of binary size O(L), where L is the parameter bit length.",
"Apply BPR 14.16 to a constant-dimensional quadratic formula. The quantifier-elimination time dependence on the number of constraints is distinct from the height bound.",
"A/X: reviewed analytic height proof with separate finite rational checks; no compiled Lean universal theorem."
)
ROWS[157]=(
"BX: E_IG and C_IG are exactly computable in time polynomial in the full binary length of m,T,r,q.",
"Output is a primitive minimal polynomial and isolating interval for an asymptotic value only. No practical exponent, complete software implementation, finite schedule, or universal rationality is claimed.",
"A/X: reviewed theoretical analytic algorithm with separate finite checks; no implemented complete solver or compiled Lean algorithm."
)
ROWS[158]=(
"LB/SW: tight accessible bases and same-sign contrasts suffice for localization; an exchange whose derivative is 2c(c-Delta)<0 suffices for an exit.",
"An existing restricted optimum, L invertible on U, and explicit two-level LB and H+ hypotheses. SW is not necessary. No general localization theorem or actual exit instance follows.",
"A: reviewed conditional analytic result; no compiled Lean scope identified."
)
ROWS[159]=(
"The two canonical central layers at T=3 have 24 circuits, eight of them irreducible rank four. An irreducible central edge is active in the transport face of an actual global optimum.",
"Layer marginals for m=7,r=3,q≡5 (mod 18). A separately exposed curved edge is not the energy-optimal potential; irrationality does not follow.",
"A/X: reviewed analytic result with rational certificates; no compiled Lean scope identified."
)
ROWS[160]=(
"Two additional global classes are closed: m=7,T=3,r=3,q≡5 (mod 18) has E=88/49 and C=14256/823543; m=11,T=3,r=4,q≡26 (mod 42) has E=320/121 and C=282240/19487171.",
"PB, a dual on every orbit, a connected rational coupling, and admissible CP seeds. These are asymptotic values, not exact finite-q spectral optima.",
"A/X: reviewed analytic global proofs with checked rational certificates; no compiled Lean instance theorem identified."
)

ROWS[161]=(
"CM: under central localization and monotonicity, quadratic variations on the optimal face reduce, after rational restrictions, to one quadratic form of rank at most four.",
"T=3,k=1 with mode groups 2+1. Monotonicity holds for a global optimum but must be assumed for a merely restricted problem. Factorized circuits are handled on their zero hyperplanes.",
"A/X: reviewed conditional analytic proof with exact rational identities; no universal localization or compiled Lean scope."
)
ROWS[162]=(
"CM: under the same hypotheses, optimal energy is algebraic of degree at most six.",
"The minimax problem is projected onto a rational space and rational interval after quotienting the common kernel; finite singular endpoints are rational. No universal localization, irrationality example, or general implementation is claimed.",
"A: reviewed conditional analytic proof; no compiled Lean scope identified."
)
ROWS[163]=(
"VF.1-2 give an exact feasibility criterion for V for the canonical T=3,k=1 profile with 2+1 mode groups. Positivity of all A categories is sufficient.",
"r f_H is nonintegral and both layers have positive mass. This is feasibility only, not energetic localization.",
"A/X: reviewed analytic feasibility proof with independently checked facets; no compiled Lean scope identified."
)
ROWS[164]=(
"VF.3 gives an infinite family of globally optimal canonical profiles for which V is empty, refuting universal canonical localization.",
"Odd l>=3 with l not congruent to 1 mod 3, r=l+1, and an explicit CRT class. Forced mass outside V is at least 2(l-1)/[3l(l+1)]. VF.4 also supplies m=8,r=5,q≡19 (mod 45), with forced masses 1/15 and 7/9. These obstructions do not calculate optimal energies.",
"CE/A/X: reviewed analytic infinite counterfamily and finite rational checks; no compiled Lean scope identified."
)
ROWS[165]=(
"CO.2: at the global category-invariant potential, every defined contrast lies in [0,1/(T-1)].",
"Both categories are present within the same mode/type; omit zero-slope contrasts. No ordering between mode groups or localization on V follows.",
"A/X: reviewed analytic proof with an independent rational certificate; no compiled Lean scope identified."
)
ROWS[166]=(
"CO.6: m=22,T=3,r=8,q≡29 (mod 42) has global energy 11419675/2704603 and coefficient 5036076675/435579017753. Its unique invariant coupling refutes separate-by-layer residual domination.",
"PB, a full dual on 28 orbits, 15 positive weights, rank 15 for marginals plus stationarity, and connectivity on 66 vertices. Contrasts satisfy x=u and z=w; this does not refute their weak ordering.",
"A/X/CE: reviewed analytic global proof and independent rational certificate; counterexample only to the stated residual domination. No compiled Lean instance theorem."
)
ROWS[167]=(
"CO.5: PB convexity imposes s(D_S-D_A)>=0 for the population subgradient including multipliers from both layers.",
"One may not substitute bare contrasts for the full derivatives. Complementing marks need not be realizable by a different IG class with the same parameters.",
"A/X: reviewed analytic proof with an independent rational certificate; no compiled Lean scope identified."
)
ROWS[168]=(
"SA: if T-1 identical modes are constant within each type, B0 is optimal for the fixed profile. For canonical fractions 1/(T l) and 1-1/(T r), the global value is (2-m/(l r))/(T-1)+(T-1)^2 m/[T^2(T-2)l r+h(m-h)].",
"T>=3. The fractions must actually be realizable in an IG class for the global PB conclusion. An explicit infinite family has T=3, odd l>=3 with l not congruent to 2 mod 3, r=l+2, and V empty in both layers. No general finite-q value.",
"A/X: reviewed analytic proof with separate exact rational checks; no compiled Lean instance theorem identified."
)
ROWS[169]=(
"RC.1: rational factorization of differences along edges of the active face guarantees a rational optimal dual potential; all optimal couplings form a rational polytope.",
"P is compact and rational; the rational profile is invariant; B0 is positive definite on U. Each active circuit quadratic Q_D is zero or a product of rational linear forms. Density in the active region is essential.",
"A/X: reviewed analytic proof with separate finite rational checks; no compiled Lean scope identified."
)
ROWS[170]=(
"RC.2-3: T-1 identical modes with at most three occupied categories and one singleton yield rational value, potential, and coupling. The PB application is global at T=3 when one category of the repeated group is absent; support uses at most 13 orbits if the singleton has at most four categories and delta is nonzero.",
"T>=3 with each layer's marginals and 0<r<m. For the canonical application, T=3,k=1,0<h<m and nonintegral r f_H. Irrationality in this regime would require all four A categories positive and V feasible; no energetic localization follows.",
"A/X: reviewed analytic conditional theorem with separate exact rational checks; no compiled Lean scope identified."
)
ROWS[171]=(
"OH: SA fractions 1/(T l) and 1-1/(T r) are impossible at every even horizon; every odd horizon T>=3 has infinitely many memories and IG classes realizing them.",
"Use the explicit progression l, r=l+2, compatible congruences, and slope period T l r. SA gives an explicit global value and V empty in both layers. Finite checks do not replace the CRT proof.",
"A/X: reviewed analytic arithmetic construction with separate finite exact checks; no compiled Lean scope identified."
)
ROWS[172]=(
"ID: for s=4+3n>=4, m=8s,T=3,r=5s,q≡19 (mod 45), global energy is 41s/64 and the coefficient is 83025/16777216. Every canonical-profile optimum lies in V, with unique potential p=(45/128)delta. The direct SA clone, of the same minimum norm, has strictly larger energy s*1021/1065.",
"Exact family and layerwise marginals; beta_s=beta_4+(s-4)beta' is positive, a full dual covers 28 orbits, and the seed is q_s=90s+19. No general localization or dilation principle is inferred.",
"A/X: reviewed analytic infinite-family proof with an independent rational certificate; no compiled Lean scope identified."
)
ROWS[173]=(
"CI: an explicit interval for each layer characterizes Cov(X,M) on the arithmetic minimum-variance face. Their weighted sum must contain (D/N)T l f_L(1-f_L) to attain AC. The condition is necessary for every minimum profile and globally sufficient when r f_H is integral. CI.6 computes the test and a compressed witness in time polynomial in full bit length with a constant number of rational operations.",
"T>=3,N>0. Necessity does not depend on modal distribution; sufficiency uses the replicated PB profile. Equality has an explicit rational witness on at most eight orbits. Failure implies E_global>B_AC without giving the strict value.",
"A/X: reviewed analytic criterion and complexity proof with separate rational checks; no compiled Lean scope identified."
)
ROWS[174]=(
"CI.5: d0=den(r f_H) divides T. The CI test is invariant under dilation (m,r)->(s m,s r); a multiple s of d0 attains AC exactly when the test passes. A negative test excludes AC for every integer dilation.",
"Keep T and the q class fixed; fractions and slopes are unchanged, while N,D, and masses scale by s. A positive test is not sufficient when s is not a multiple of d0; the VF.4 obstruction remains.",
"A/X: reviewed analytic dilation proof with separate rational checks; no compiled Lean scope identified."
)
ROWS[175]=(
"COX refutes global weak order x<=u,z<=w. In the class m=28,T=3,r=10,q≡93 (mod 135), the unique global potential has x-u=z-w=627/901876>0; E=2486187/450938 and C=45310758075/3880404462592.",
"Canonical PB profile with eight positive categories and rare-layer masses mu_1=86/135, mu_2=97/135. This does not refute conditional central ordering.",
"CE/A/X: reviewed analytic global counterexample with independent rational checking; no compiled Lean scope identified."
)
ROWS[176]=(
"OV: at T=3,k=1, if both mean mark counts lie outside (1,2) and ONE global optimum lies on V, then the global value and a globally optimal coupling are rational, without any weak-order assumption.",
"Localization is explicitly required. The constructed rational potential is dual for the restricted problem; no global dual validity for that particular potential or localization of every optimum is asserted.",
"A/X: reviewed conditional analytic proof with independent rational checking; no compiled Lean scope identified."
)
ROWS[177]=(
"FD.1: at T=3,k=1,h>0 with nonintegral r f_H, if a global invariant potential satisfies x,z,u>0 => x<=max(z,u) and z,x,w>0 => z<=max(x,w), then the value, an optimal potential, and an optimal coupling are rational. All optimal couplings form a rational polytope.",
"Neither localization on V nor weak ordering is required. This criterion is sufficient but not necessary, as COX shows. Missing A categories are covered by RC; missing S categories by deleting columns.",
"A/X: fully reviewed analytic proof with exact rational circuit classification; no compiled Lean scope identified."
)
ROWS[178]=(
"FD: at T=3,k=1,h>0 with nonintegral r f_H, global energy E and C_IG have algebraic degree at most six over Q, without localization on V or weak ordering.",
"The complete classification has 115 circuits per layer. Rational restrictions contain an optimal potential; the image of variations has dimension at most one and rank at most four. Use the projected problem, not arbitrary inversion of the full Laplacian. Irrationality is not established by this bound.",
"A/X: fully reviewed analytic proof with exact rational finite classification; no compiled Lean universal degree theorem."
)
ROWS[179]=(
"AW: in the FD regime, an optimal global potential and an optimal global coupling exist in one real number field K of degree at most six. All optimal couplings of the fixed canonical profile form a polytope over K, and K-points are dense at fixed optimal support.",
"T=3,k=1,h>0, nonintegral r f_H. At rational endpoints or constant energy, K=Q suffices. For a nonconstant interior minimum, K=Q(theta*) and [K:Q(E)]<=2. Rational energy alone does not imply rational witnesses here.",
"A/X: fully reviewed analytic existence proof with separate exact abstract checks, not new IG instances; no compiled Lean scope identified."
)
ROWS[180]=(
"At three rounds, for every admissible IG parameter choice, the global value and optimal witnesses lie in a common real field of degree at most six. An invariant coupling can be chosen on at most 16 orbits.",
"Four exhaustive branches: GM-ext for k=0 or 2, CG for k=1,h=0, RP/EP for k=1,h>0 with integral r f_H, and FD/AW otherwise. IT gives a canonical witness on at most nine types for C=1/81 already proved by CG when m=3r; no new boundary value.",
"A/X: fully reviewed analytic corollary with seven independently checked rational witnesses; no compiled Lean theorem for this full three-round degree statement."
)

ROWS[181]=(
"HM: three strict inequalities for each motif exactly characterize marginals and exposure of a usable hard face in layer 1. Motif 1000 requires 3f_L<2, 2alpha+rho<2, 3f_L+rho>1; motif 1110 requires 3f_L>1, 2alpha+rho>1, 3f_L+rho<3. Mirror tests apply to layer 2. Simultaneous failure suffices for global rationality.",
"FD regime with all four A categories and both S categories of cube type present; the other S type may lack a category. This concerns a transport face exposed at a fixed potential, without energetic stationarity or an irrationality claim. Rationality criterion is sufficient only.",
"A/X: fully reviewed analytic conditional criterion with an independent rational checker; no compiled Lean scope identified."
)
ROWS[182]=(
"ST: every global canonical saddle at T=3,k=1,h>0 obeys w>=1/2-x+h(x-z)/(3r) and u>=1/2-z-(m-h)(x-z)/(3l) for present singleton categories. A strict hard face with two usable pairs forces w=x; motifs P00/P11 at w=0 are energetically impossible. On P10, no mixed soft circuit survives. If u=z at an optimal potential, a common witness field of degree at most four suffices. With one hard pair, mixed soft connections force K!=L_h; their nonzero differences permit only u=z or x=u+z. Each equality, when actually established, gives degree at most four; both together yield rational global witnesses.",
"T=3,k=1,0<h<m, canonical PB profile, all four A categories present. Each inequality needs both relevant S categories. The degree-four bound conditional on u=z requires that equality to hold. The face restriction does not exclude an accidental quadratic value. Neither localization on V nor IG irrationality is proved.",
"A/X: fully reviewed analytic branch result with separately checked exact coefficients; no compiled Lean scope identified."
)
ROWS[183]=(
"CH: on branch 1000/P10 with soft triangle M2/P10, u=z and w=x, global stationarity reduces exactly to a rational critical polynomial of degree at most four and unique reconstruction of three masses. This branch is excluded for l=3n,r=5n,f=1/9,g=14/15, with s=-1 and n>=4 or s=+1 and n>=5, by forty strictly positive Bernstein coefficients.",
"Canonical T=3,k=1,h>0 regime with eight present categories. The criterion includes A,B>0, 0<lambda<1, and feasibility of every reconstructed mass. The IG families have q≡19 (mod 45), with n≡1 (mod 3) for s=-1 and n≡2 (mod 3) for s=+1. Other supports are not excluded and no new global energy is computed.",
"A/X: fully reviewed analytic branch proof with a frozen independent polynomial certificate; bounded support-family exclusion, not a universal degree theorem."
)
ROWS[184]=(
"For the IG class m=8,T=3,r=3,q≡20 (mod 45), the global value and optimal witnesses are rational. An EY-type stationarity equation excludes the exposable layer-1 tetrahedron 1000; HM excludes 1110, and the missing S_H1 category makes layer 2 factorable.",
"Canonical PB profile: l=5, a_L=a_H=1, s=-1, f=4/15, g=2/9, alpha=1/5, rho=1/3, alpha_S=2/5, rho_S=0. This is a classwise IG limit, not a finite-q result. No explicit energy or witness is calculated here. Bounds involving absent contrasts use a chosen extension, not a physical assertion for every extension.",
"A/X: corrected and independently reviewed analytic proof with exact constant checks; no compiled Lean instance theorem."
)
ROWS[185]=(
"HO: on strict exterior branch 1000/P2, the energy matrix is positive definite at every interior parameter. Stationarity reduces to the possible unique root of R'=2c(xy+zu)/3. Explicit masses and duals give a necessary-and-sufficient saddle criterion on this branch. Finite singular boundary limits are rational; a source outside the image gives an infinite limit.",
"T=3,k=1,c,h>0, canonical PB profile, eight positive categories, mu_1<=1, x>max(z,u)>0, w>0, nu>0, and P2 feasibility. The result covers neither amputated tetrahedra, nu=0, motif 1110, nor branches outside P2.",
"A/X: reviewed analytic branch theorem with an independent exact certificate; no global classification or compiled Lean scope."
)
ROWS[186]=(
"RP36: in the rare/rare regime mu_1,mu_2<=1 with eight present categories, stationary projection onto y=0 is unique and rational, and its four contrasts are at least 1/4. A positive-definite Schur complement and a certificate of 2400 positive Bernstein coefficients cover the full continuous domain.",
"T=3,k=1,c,h>0, canonical PB profile A2/S1, s=+/-1, l,r>=3. This is only the projection onto y=0; universal feasibility of the final stationarity equation is not proved. No universal global rationality follows.",
"A/X: analytic argument with independent review and exact Bernstein reconstruction; projection result only, no compiled Lean scope."
)
ROWS[187]=(
"OT36: both orientations of strict HO are excluded for m=13,T=3,r=5,q≡39 (mod 60). Boundary matrices are positive definite and the quadratic xy+zu is strictly positive at the left endpoint, so convexity excludes interior stationarity.",
"Target fractions f=1/3,g=4/15, counts a=3,b=1,s=+1, and a formal mirror. Only strict 1000/P2 branches are covered. No new global value or global rationality is computed.",
"A/X: analytic branch exclusion with exact rational checking; no compiled Lean instance theorem."
)
ROWS[188]=(
"RF37: every eight-category rare/rare RP36 projection satisfies R_y(U1,L2)<=0<=R_y(L1,U2). Rational interpolation solves full stationarity, including means equal to one and degenerate rectangles.",
"T=3,k=1,c,h>0, canonical PB A2/S1 profile, s=+/-1, strictly positive integer populations, mu_1=2f+g<=1 and mu_2=f+2g<=1. The enlarged continuous domain is covered exactly by two triangles and three size regions.",
"A/X: independently reviewed analytic proof and exact rational certificate; no compiled Lean scope identified."
)
ROWS[189]=(
"RC37: in the eight-category rare/rare regime, an explicit rational formula gives global energy of the PB profile, with rational potential and coupling. Every optimal coupling, including noninvariant ones, has no co-occurrence and belongs to a rational polytope. Complementing marks yields the dense/dense regime.",
"Assumptions of RF37. For a CP class, PB links the profile result to the global IG optimum. This is limiting energy, not an optimal finite-q kernel. A rational polytope need not consist only of rational points.",
"A/X: independently reviewed analytic global-profile proof with an exact rational certificate; no compiled Lean scope identified."
)
ROWS[190]=(
"RB37: the boundary with a missing singleton category admits the same global rational construction as RF37. Together with RC32 for at most three A categories, EP for identical modes, and mark complementation, every outer pair of means mu_1,mu_2 in [0,1] union [2,3] has rational global IG energy, constant C_IG, and witnesses. The full optimal polytope of the fixed canonical profile is rational.",
"T=3,k=1,c,h>0 in canonical PB. The new A4, s=+1 boundary is a=1,l>=3,r>=4,f=2/(3l), 4/(3r)<=g<=(1-f)/2; mirror for s=-1. Omit empty categories before inversion. No localization on V is asserted for the A<=3 case.",
"A/X: fully reviewed analytic classification with independent exact coefficient checks and mutation tests; no compiled Lean universal statement."
)

ROWS[191]=(
"CC38 refutes both weak order x<=u,z<=w and equality x=u,z=w between mode groups even when both means are strictly central. The CP class m=19,T=3,r=9,q≡91 (mod 135) has a unique optimal potential with x-u=206409060/81848099501>0 and z=w>x. A second witness m=15,T=3,r=7,q≡21 (mod 28) lies on the central boundary.",
"IG/CP/PB contract: action before observation, one encoder and transducer for every preparation and policy. These are limiting energies, not finite-q optimal kernels. Eight categories are present. The strict witness has mu_1=136/135 and mu_2=218/135.",
"CE/A/X: analytically reviewed counterexamples with independent exact rational certificates; no compiled Lean instance theorem."
)
ROWS[192]=(
"CU38: no global saddle with eight positive categories lies on CH branch 1000/P10 with x=w>z=u>0, y=x-z^2/x, and soft triangle 110/101/011/P10. Exclusion holds for all admissible integer parameters, not only the family l=3n,r=5n.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, with strictly positive integer populations A=(l-a,a,r-b,b), S=(l-a+s,a-s,r-b-s,b+s), l,r,a,b integers and s=+/-1. Preserve the CH support and equalities. The formal domain is broader than CP classes; IG/CP/PB applies only to realized classes.",
"A/X: fully reviewed analytic support exclusion with independently reconstructed exact Bernstein certificates and bounded-domain checks; no compiled Lean theorem."
)
ROWS[193]=(
"TP39.1-6 gives an exhaustive catalogue of 120 soft phases away from u=z for hard motifs 1000/P10 and 1110/P10. Masses are affine with compatibility equations; 72 cases have rank five, 48 have rank six, and eight have a one-dimensional kernel. When K is positive definite, stationary reduction is rational in one variable.",
"T=3,k=1,l=m-r,c,h>0, canonical A2/S1 profile with eight positive categories; x=w>max(z,u)>0. Preserve the hard-motif equality and exposed support. This catalogue precedes removal of forced-zero masses. General inversion requires K>0; no general exclusion of an active soft-line collision.",
"A/X: reviewed analytic finite phase classification with independent exact rational identities and bounded checks; no universal global exclusion or compiled Lean scope."
)
ROWS[194]=(
"TP39.7 excludes a saddle whose coupling is contained in the soft support at price pi=lambda=z/x, with hard motif 1000/P10 or 1110/P10 and x=w>max(z,u)>0. It covers all admissible integer parameters with eight positive categories, including u=z and singular K. By support inclusion it also excludes both neighboring intervals, 24 noncollision phases.",
"T=3,k=1,c,h>0, strictly positive integer populations A=(l-a,a,r-b,b), S=(l-a+s,a-s,r-b-s,b+s), with s=+/-1. Hard-motif equalities remain; zero masses are allowed. The neighboring intervals are p00<pi<min(p10,p01) for 1000 and max(p10,p01)<pi<p11 for 1110. Boundary events are covered only when all extra columns have zero mass.",
"A/X: reviewed analytic support exclusion with independently checked exact Bernstein and geometric coverage certificates; no compiled Lean universal statement."
)
ROWS[195]=(
"EG40: on the upper soft support at price pi=2lambda for hard motif 1000/P10, every global saddle with two usable pairs must have lambda<1/4. Thus nu<=lambda is excluded, including equality, as is the complementary 1110 support. Singular reduced matrices are included.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, eight positive integer population categories, s=+/-1, X=x=w>max(z,u)>0, lambda=z/X, nu=u/X. The soft coupling is contained in cube 110/101/011/111 and lines 20/21. At other events, extra cells must be zero for this result to apply.",
"A/X: reviewed analytic branch exclusion with independently checked exact polynomial identities and domain coverage; no compiled Lean scope."
)
ROWS[196]=(
"CL40.3: no global saddle of hard motif 1000/P10 with x=w>max(z,u)>0 and u<=z can have its soft coupling contained in support p10/A>B, for either triangle or sign. The complementary 1110/p01 support is also excluded. Singular matrices and collisions under contained support are included.",
"T=3,k=1,c,h>0 with eight positive integer populations. Soft support: lower cube 100/110/101 or upper cube 110/101/011, with lines 10/20/11. Zero masses are allowed. At u=z, additional collision columns must be zero. No conclusion for u>z or a fully active collision.",
"A/X: reviewed analytic support exclusion with independently reconstructed exact certificates, inverse identities, and geometric coverage; no compiled Lean statement."
)
ROWS[197]=(
"CL41.1: no global saddle of 1000/P10 with x=w>max(z,u)>0 and u<=z is supported on soft support p01/A>B. Its sub-supports and complementary 1110/p10 are excluded, including zero masses and singular K.",
"T=3,k=1,c,h>0, eight strictly positive integer populations, s=+/-1; lower cube 100/110/101 or upper cube 110/101/011, with lines 10/01/11. At u=z, extra collision columns must be zero. No result for u>z or a fully active collision.",
"A/X: reviewed analytic support exclusion with independently reconstructed exact certificates and geometry; no compiled Lean statement."
)
ROWS[198]=(
"LD42: the projected determinant D is strictly positive for lambda in [0,1) on both lower supports pi0/p00. Inversion of the reduced y-system is therefore valid; this proves neither admissibility nor positive definiteness of the 4x4 matrix.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, s=+/-1, eight positive integer populations; motif 1000/P10, x=w=X>max(z,u)>0, lambda=z/X, nu=u/X. The soft support is contained in pi0 or p00 of the lower triangle, allowing zero masses. Both orders and nu=lambda are covered; complementation gives 1110/twoA,p11.",
"A/X: reviewed analytic determinant proof with independent exact coefficient and geometric checks; no compiled Lean scope."
)
ROWS[199]=(
"LP42: for a fixed profile, C=N' D-N D' has at most one root in (0,1), existing exactly when C(1)<0. It is simple and lies in (1/2,1). Full stationarity on the lower supports must use that root, whose admissibility remains open.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, s=+/-1, eight positive integer populations; motif 1000/P10, x=w=X>max(z,u)>0, lambda=z/X, nu=u/X. Soft support contained in lower pi0 or p00 with zero masses allowed. Both orders and nu=lambda are covered; complementation gives 1110/twoA,p11.",
"A/X: reviewed analytic fixed-profile root analysis with independently checked exact coefficients, endpoint, and coverage; not an existence proof of a saddle or a compiled Lean theorem."
)
ROWS[200]=(
"The strong conjecture C>0 throughout lambda in (0,1) is refuted on each lower support by a genuine IG fraction class. The checked points have nu>1 and are not admissible saddles.",
"For pi0: (l,r,a,b,s)=(28,55,15,2,-1), Q≡1380 (mod 2310). For p00: (330001,462001,113333,151667,-1), Q≡200105441376 (mod 457382376003). Evaluations use lambda=1 and 999999/1000000 in the normalized CL40 reduced model.",
"CE/X: exact rational evaluations with directly checked schedule classes. They refute only the strong sign conjecture; no global saddle or energy conclusion follows."
)

ROWS[201]=(
"LB43: no complete stationary coupling of motif 1000/P10 with x=w>max(z,u)>0 can be supported on lower soft supports pi0 or p00. Both contrast orders, collision nu=lambda, zero masses, sub-supports, and complementary upper supports 1110/twoA,p11 are included.",
"T=3,k=1,c=2l-r>0,h=2r-l>0,s=+/-1, eight positive integer populations. Soft supports are cube 000/100/010/001 with lines 00/01, or cube 100/010/001 with lines 00/10/01. Extra columns at another price, missing categories, and a single hard pair are outside scope.",
"A/X: independently reviewed analytic support exclusion with exact polynomial and boundary certificates; no compiled Lean universal statement."
)
ROWS[202]=(
"MD44: the projected-system determinant on soft support p10/A<B is strictly positive for every lambda in [0,1] on all four required domains (two triangles and s=+/-1).",
"T=3,k=1,c=2l-r>0,h=2r-l>0; eight positive integer populations; hard motif 1000/P10, x=w=X>max(z,u)>0 and nu>lambda. Soft support contained in p10/A<B, with zero masses allowed. Normalization is Mhat=9pq(p+q)M and bhat=3pq b.",
"A/X: reviewed analytic determinant proof with independent exact model and coverage checks; determinant positivity alone does not prove a global exclusion."
)
ROWS[203]=(
"MP45 excludes a global saddle of 1000/P10 with lambda<nu, sign s=-1, and the upper soft triangle from p10/A<B and its sub-supports. The complementary 1110 case with s=+1, lower triangle, p01/A<B is also excluded.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, eight positive integer populations, x=w=X>max(z,u)>0. Zero masses are allowed. Physical ST bounds and X<=1/2 are necessary. A lambda=nu collision is covered only for contained supports without extra active columns.",
"A/X: reviewed analytic signed-branch exclusion with independent exact coefficient and coverage checks; no compiled Lean scope."
)
ROWS[204]=(
"MS46 excludes the 1000/P10, p10/A<B saddle regionally on 17 lower/s=-1 simplices and 11 upper/s=+1 simplices, with a complementary marked-case transfer.",
"T=3,k=1,c,h>0, eight positive integer populations, x=w=X>u>z>0, ST and X<=1/2. Zero masses and contained sub-supports are allowed. Only the explicitly listed regions are covered, not the remaining simplices.",
"A/X: reviewed regional analytic exclusion with independent exact checks; no new full integer phase exclusion or compiled Lean scope."
)
ROWS[205]=(
"MR46 excludes the lower/s=+1 p10/A<B branch of 1000/P10 on simplex 0 of its marginal domain and on the complementary region.",
"Same physical contract as MS46, restricted to the simplex with vertices 0,1,2,3,4 in the lower/s=+1 domain; 1/3<nu<1. Simplex 1 and fully active collisions remain separate.",
"A/X: reviewed regional analytic exclusion with independent exact model and coverage checks; no compiled Lean scope."
)
ROWS[206]=(
"ML47 completely excludes the middle 1000/P10, p10/A<B, lower/s=+1 branch and its complementary 1110/p01 upper/s=-1 branch.",
"T=3,k=1, eight positive integer populations, c,h>0, x=w=X>u>z>0, ST and X<=1/2. Zero masses and contained sub-supports are allowed. Fully active collisions lie outside strict lambda<nu.",
"A/X: reviewed analytic branch exclusion with independent exact coefficients and boundary checks; no compiled Lean scope."
)
ROWS[207]=(
"MH48 completely excludes p10/A<B in the upper/s=+1 branch of 1000/P10; with MS46 it also excludes complementary 1110/p01 lower/s=-1.",
"T=3,k=1,c,h>0, eight positive integer populations, x=w=X>u>z>0, ST. Zero masses and contained sub-supports are allowed; fully active collisions remain separate.",
"A/X: reviewed analytic support exclusion with independently reconstructed exact certificates; no compiled Lean scope."
)
ROWS[208]=(
"P11H48 excludes upper soft support p11 for both signs and both orders under motif 1000/P10 and its complement.",
"T=3,k=1,c,h>0, eight positive integer populations, x=w=X>max(z,u)>0, y=X-zu/X. Soft support is contained in p11 and zero masses are allowed. The z=u collision is covered only with contained support, not with extra active columns.",
"A/X: independently reviewed analytic support exclusion with exact count-model and geometry checks; no compiled Lean scope."
)
ROWS[209]=(
"ML49, together with MS46, completely excludes p10/A<B in the lower/s=-1 branch by a quadratic mass constraint without division.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, hard motif 1000/P10 or its complement, x=w=X>u>z>0. Soft support contained in the theorem's support; zero masses allowed.",
"A/X: analytic support exclusion with independent exact rational certificate; no compiled Lean scope."
)
ROWS[210]=(
"P01L49 excludes lower p01/A<B on all 17 required maps.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, hard motif 1000/P10 or its complement, x=w=X>u>z>0. Soft support contained in the theorem's support; zero masses allowed.",
"A/X: analytic finite-map exclusion with independently reconstructed exact coefficients and geometry; no compiled Lean scope."
)

ROWS[211]=(
"P01H49 excludes upper p01/A<B for both signs, using line-11 and cube-001 correctors.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, hard motif 1000/P10 or its complement, x=w=X>u>z>0. Soft support contained in the theorem's support; zero masses allowed.",
"A/X: independently reviewed analytic support exclusion with exact projection and marginal identities; no compiled Lean scope."
)
ROWS[212]=(
"EX49 excludes extreme upper support twoA for both signs and all orders by the contradiction X>=2/3 and X<=1/2.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, hard motif 1000/P10 or its complement, x=w=X>max(z,u)>0. Soft support contained in cube 110/101/011/111 and lines 20/21; zero masses allowed.",
"A/X: reviewed analytic support exclusion with independently reconstructed rational identities. Together with ML49, P01L49, and P01H49, it closes noncollision cases in that catalogue; no compiled Lean scope."
)
ROWS[213]=(
"LC50 excludes the full lower collision support u=z, including all four soft lines and their free mass.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, TP39 contract: hard motif 1000/P10 or complementary 1110, x=w=X>max(z,u)>0. Zero masses and singular matrices are allowed. Set u=z=lambda X with 0<lambda<1; soft support is cube 100/110/101 plus lines 10/20/01/11, or its complement.",
"A/X: independently reviewed analytic full-collision exclusion with exact certificates and parametric-face coverage; no compiled Lean scope."
)
ROWS[214]=(
"TP50 completely excludes the two-hard-pair branch under TP39, including collisions.",
"IG/CP interface unchanged; T=3,k=1,c,h>0, eight positive integer populations, hard motif 1000/P10 or complementary 1110, x=w=X>max(z,u)>0. Zero masses and singular matrices are allowed. Soft support may be any exposed support in the TP39 catalogue.",
"A/X: analytic synthesis with exact coverage and Farkas checks, independently reviewed. It closes only this two-hard-pair branch, not all possible hard faces; no compiled Lean scope."
)
ROWS[215]=(
"SP51 inserts tight line columns and reduces mixed soft connections for a single hard pair. One soft connection determines a unique fiber; two distinct connections force u=z and soft P10.",
"Keep IG/CP/PB. T=3,k=1,c,h>0, eight positive populations, a strictly hard layer 1 with x>max(z,u)>0, tetrahedron 1000 or 1110 having four usable columns, and exactly one usable hard pair.",
"A/X: reviewed analytic single-pair reduction with exact rank, direction, and collision checks; no compiled Lean scope."
)
ROWS[216]=(
"SC51 completely enumerates soft supports through two triangles and weak extensions of eight thresholds, without imposing w=x.",
"Keep IG/CP/PB with the same positive categories; hard layer 1 has motif 1000, 0<a=z/x<1, b=u/x<1, t=w/x>0, and one hard pair (epsilon_h,L_h) with y/x=epsilon_h+L_h t-ab. General complement gives motif 1110.",
"A/X: reviewed analytic bounded combinatorial classification with independent exact phase/support checks; it is not a universal energetic exclusion or compiled Lean theorem."
)
ROWS[217]=(
"CK51 exactly classifies the freedoms of 64 seven- or eight-column SC51 soft supports and their vanishing after rational restrictions.",
"SP51/SC51 contract with z>0. Circuit implications require exposure of the support being studied; one may not transfer a super-support circuit to a sub-support that does not expose it. Two pure-cube supports are excluded from the single-hard-pair branch, leaving 62 super-supports without a feasibility claim.",
"A/X: independently reviewed exact finite circuit classification (78 minimal circuits and 14 distinct rational forms); no general feasibility or compiled Lean claim."
)
ROWS[218]=(
"D6: for m=16,T=3,r=10 and q≡7 (mod 45), the asymptotic IG constant is algebraic of degree exactly six. Thus universal rationality fails and the FD degree-six bound is attained.",
"Uniform IG/CP contract with fixed parameters and q tending to infinity in the stated class; preserve each layer's marginals. The conclusion depends on analytic IG, CP, and PB theorems and exact algebraic certificates.",
"A/X/L within certified scope: analytic proof and two independent exact reconstructions; the D6 core has compiled Lean formalization. Historical priority is unestablished."
)
ROWS[219]=(
"AR52 gives an exact generalized-CRT criterion for realization of canonical three-round A2/S1 population counts by a CP class.",
"T=3,k=1,c=2l-r>0,h=2r-l>0, eight positive populations, s=+/-1. A numerical candidate failing parity is excluded before any IG claim.",
"A/X: independently reviewed analytic congruence proof with a bounded exact scan (1376 profiles and 79392 residues); the scan is not the universal proof."
)
ROWS[220]=(
"NP53.1-4 describes the collective field containing Q(E*) and a quantitative obstruction to attaining the optimal D6 IG coefficient with any fixed integer increment: separation is at least kappa N^-270 at fixed denominator.",
"Uniform IG/CP contract; m=16,T=3,r=10,q≡7 (mod 45), fixed parameters. Periodicity concerns the construction in q, not the time coordinate. Include singularities and non-estimability.",
"A/X/Lp: reviewed analytic proof and exact targeted field checks. Lean compiles NP53.1 for eventual CP optimal D6 couplings, affine rigidity, and den^-6 separation; complete NP53.2-4 remain open in Lean."
)

ROWS[221]=(
"NP53.5-6: no infinite subset of the graph of exactly optimal D6 schedules is semilinear or definable in additive Presburger arithmetic.",
"Uniform IG/CP contract; m=16,T=3,r=10,q≡7 (mod 45), with fixed parameters. Periodicity concerns construction in q, not time.",
"A/X: independently reviewed analytic proof with targeted exact arithmetic and field checks, including singular and non-estimable cases; no complete compiled Lean NP53.5-6 proof claimed."
)
ROWS[222]=(
"Q54: the minimum of a coercive finite maximum of rational polynomials of degree at most two on R^k is algebraic of degree at most max_a 2^a binom(k,a), including degeneracies.",
"The family is finite with rational coefficients and the maximum is coercive. Individual convexity is unnecessary; k=0 is direct.",
"A: independently reviewed analytic degree lemma. Provenance and finite arithmetic were audited; no universal computed certificate or compiled Lean theorem."
)
ROWS[223]=(
"DG54: every global asymptotic IG constant has algebraic degree at most 32, uniformly in m,T,r and the CP class.",
"Uniform IG/CP/PB contract; fix m,T>=2 and 0<r<m before q tends to infinity in a CP class. T does not vary with q in this limit.",
"A: independently reviewed analytic bound and IG connection; no universal computed certificate or compiled Lean theorem."
)
ROWS[224]=(
"JT55: a coercive finite maximum of rational polynomials of degree at most two on R^k has a minimizer whose JOINT field, including its value, has degree at most max_a 2^a binom(k,a).",
"Finite family and coercivity of its maximum; no individual convexity required. The assertion concerns one minimizer, not all minimizers.",
"A: independently reviewed analytic joint-field theorem, including zero and singular cases. No universal mechanical proof or compiled Lean statement."
)
ROWS[225]=(
"UW55: at every admissible IG horizon, an optimal potential and coupling lie in one real field K of degree at most 32, with coupling on at most 16 orbits. The polytope of all optima at a FIXED canonical profile is defined over K, has vertices in K, and has dense K-points at fixed support.",
"IG/CP/PB contract; m,T>=2 and 0<r<m fixed before q tends to infinity within a class. The polytope concerns one canonical profile, including its noninvariant couplings.",
"A: independently reviewed analytic joint-witness theorem; no universal mechanical certificate or compiled Lean theorem."
)
ROWS[226]=(
"CR55 finds a seven-orbit circuit in the layer-2 four-round 2+2-group setting for which the quadratic variation sum_c d_c c c^T has rank exactly five.",
"Abstract categorical transport, with two counts in each group and two high coordinates per cell. The constructed marginals are not claimed to come from IG/CP.",
"X: bounded exact discovery with an independent integer-determinant check; not an IG saddle, universal proof, or compiled Lean theorem."
)
ROWS[227]=(
"CR56: the CR55 circuit has positive CP marginals but cannot itself be the exact tight support of a quadratic minorant: an eighth orbit is forced. Its bilinear compression at exposing potentials has rank three; nontrivial weak saturation may remain possible.",
"Unchanged IG/CP/PB contract; two groups of two modes, nonempty L0,L1,H0,H1 categories, layer 2, and the UD.4 lower dual.",
"A/X: analytic obstruction plus separate exact finite certificates, independently reconstructed. No global energy saddle or compiled Lean theorem is claimed."
)
ROWS[228]=(
"EF56 constructs a different seven-orbit circuit of rank-five quadratic variation, with positive CP marginals m=9,T=4,r=5,q≡6 (mod 40), strictly exposed by a lower minorant of cost (c·x)^2. Seven slacks vanish and 27 are strictly positive in Q(t), where 303t^2-168t+5=0.",
"Unchanged IG/CP/PB contract; two groups of two modes, nonempty L0,L1,H0,H1 categories, layer 2, and UD.4 lower dual. Exposure does not establish an energy-optimal global saddle.",
"A/X: analytic construction with independent exact finite certificates; no global optimality or compiled Lean claim."
)
ROWS[229]=(
"SO57: the canonical profile m=9,T=4,r=5,q≡6 (mod 40) has exactly E=16854/7949 and C_IG=4494400/558234423, with a rational 16-orbit coupling and a unique optimal potential. Every completion on the closed EF56 face is separated by at least 15730400/63186601 in energy.",
"IG/CP/PB with m=9,T=4,r=5 fixed before q tends to infinity in class 6 mod 40. Preserve separate marginals for layers 2 and 3; include noninvariant couplings.",
"A/X: analytic global proof with independent exact finite checks; EF56's exposed circuit is not a global energy optimum. No compiled Lean instance theorem."
)
ROWS[230]=(
"EE57: no energy-optimal potential can have all seven EF56 orbits simultaneously tight, and no optimal coupling can assign strictly positive aggregate mass to all seven.",
"IG/CP/PB at T=4 with 2+2 groups, eight nonempty categories, and equal same-type mark marginals by layer. This result alone does not exclude six-orbit endpoints.",
"A/X: analytic exclusion with independent exact finite checks; no compiled Lean scope."
)

ROWS[231]=(
"NS58: the profile m=23,T=5,r=10,q≡81 (mod 325) has a unique nonscalar globally optimal potential, rational energy 704326304/218700093, and IG constant 37197232930000/12668659314119091. Both layer means are strictly central: 1<mu<T-1.",
"IG/CP/PB contract; fix m=23,T=5,r=10 before q tends to infinity in class 81 mod 325. Use the canonical 2+3 profile with eight nonempty categories, preserve separate marginals, and include noninvariant couplings.",
"A/X: analytic proof and distinct finite rational certificate, independently checking marginals, stationarity, and the full dual; no compiled Lean theorem."
)
ROWS[232]=(
"O59: the constraint y=(h_AH0-h_AL0)-(h_BH0-h_BL0)=0 does not universally preserve IG optima, even with eight positive categories. Two CP classes have unique optimal potentials with y≠0: m=29,T=5,r=23,q≡287 (mod 345), and the NS58 complement m=23,T=5,r=10,q≡229 (mod 325).",
"IG/CP/PB contract; fix m,T,r before q tends to infinity. Preserve separate marginals and canonical profiles; specify group order to determine the sign of y.",
"A/X: analytic proof and separate finite rational certificates with independent countercheck; no compiled Lean theorem."
)
ROWS[233]=(
"Local sufficient criterion: four columns forming a tight rectangle with strictly positive contrast force y=0 or Y=0. For the CT29 projected potential divided by 8, every completion of the exposed face violates AL stationarity by at least 151/640. An optimum in H0∪H1 has degree at most 12; universal coverage is not proved.",
"IG/CP/PB contract with separate layer marginals. Rectangles lie in one layer and under one minorant. The fixed CT29 potential has m=9,T=3,r=4,q≡6 (mod 10). The degree-12 bound is conditional on existence of an aligned optimum.",
"A/X conditional: local analytic criteria and exact finite witness checks; no general coverage or compiled Lean theorem."
)
ROWS[234]=(
"R61: no positive rescaling of the CT29 projected potential divided by 8 is an optimal energy potential. AL and AH transport-face contrast responses differ by at least 281/384, preventing simultaneous stationarity.",
"IG/CP/PB with m=9,T=3,r=4,q≡6 (mod 10), populations (4,1,1,3;3,2,2,2), groups 2+1, fixed direction v, and every scale s>0. Preserve every layer margin; noninvariant couplings are included by averaging.",
"A/X: analytic ray-rejection proof and 16 exact certificates without a solver; universal coverage and compiled Lean proof remain open."
)
ROWS[235]=(
"Among the 120 archived CP profiles of round 62, the four strict pure-cube cards 78,79,218,219 cannot be stationary: 450 cards have impossible margins, and the remaining 30 are excluded by exact rational polynomial signs. This is finite, not uniform.",
"IG/CP/PB, T=3, 2+1 groups, eight positive categories, hard motif 1000, w=x, 0<u<x and 0<z<x. Only profiles in experiments/round62_search/projected.json are quantified.",
"X bounded finite: independently reconstructed exact rational rejection for the archived scan; no general exclusion or compiled Lean theorem. These 450 rejected cards differ from the 450 OPEN closure obligations of FCL-261."
)
ROWS[236]=(
"PC62.79: no canonical global energy saddle under the strict pure-cube 1000 contract can use soft card 79, for either sign, including zero masses and singular matrices.",
"IG/CP/PB, T=3, groups A2/S1, eight positive integer populations, 2l>r and 2r>l, x=w>max(z,u)>0, y=-zu/x; hard and soft supports are specified in card79_obstruction.md.",
"A/X: uniform analytic obstruction for this card, with independent symbolic and matrix reconstructions and targeted exact checks; no compiled Lean theorem."
)
ROWS[237]=(
"PC63.218–219: neither strict pure-cube card 218 nor 219 can support a canonical global energy saddle, for either sign; zero masses and singular matrices are covered.",
"IG/CP/PB, T=3, groups A2/S1, eight positive integer populations, 2l>r and 2r>l, x=w=X>max(z,u)>0, y=2X-zu/X; supports are specified in uniform_obstruction.md.",
"A/X: uniform conditional-support analytic proof, independently reconstructed categorically and geometrically; no compiled Lean theorem."
)
ROWS[238]=(
"PC63.78 excludes strict pure-cube card 78 for both signs in CP classes. Together with PC62.79 and PC63.218–219, all four studied pure-cube 1000 cards are uniformly excluded; this does not cover every one-usable-hard-pair face.",
"IG/CP/PB, T=3, groups A2/S1, eight positive integer populations, 2l>r and 2r>l, x=w=X>max(z,u)>0, y=-zu/X; card78_obstruction.md specifies the supports. Zero masses and singular matrices are allowed; CP realizability is needed for the arithmetic rejection r=3.",
"A/X: uniform analytic card obstruction plus exact rational Bernstein/geometry checks; universal alignment and compiled Lean proof remain open."
)
ROWS[239]=(
"DL65 excludes the seven SC51 double-link cards 58,59,116,117,167,196,197 for both signs as global energy saddles in the strictly hard 1000 branch with one usable hard pair.",
"IG/CP/PB, T=3, eight positive integer populations, same encoder/transducer and quantifiers, circuit equalities imposed, x>max(z,u)>0 and w>0. Zero masses and singular matrices are allowed.",
"A/X: reviewed analytic card exclusions with independent exact rational reconstructions and finite sign-cell coverage; no compiled Lean theorem or universal alignment."
)
ROWS[240]=(
"PL66 excludes pure-line SC51 cards 166,194,195 for both signs as global energy saddles in the strictly hard 1000 branch with one usable hard pair. Margin constraints also exclude 57−; at this milestone 57+ and 56± remained open.",
"IG/CP/PB, T=3, eight positive integer populations, c=2l-r>0 and h=2r-l>0, common encoder/transducer, preparations and policies, all circuits tight, u=z=aX with 0<a<1 and w>0. Zero masses and singular matrices allowed.",
"A/X: reviewed analytic card exclusions and exact rational coverage; the historical open-card status was superseded by FCL-241. No compiled Lean theorem or universal H0∪H1 coverage."
)
ROWS[241]=(
"PL67 excludes pure-line SC51 cards 56 and 57 for both signs as global energy saddles in the strictly hard 1000 branch with one usable hard pair.",
"IG/CP/PB, T=3, eight positive integer populations, c=2l-r>0 and h=2r-l>0, common encoder/transducer, preparations and policies; seven soft columns tight, u=z=aX, hard 00, X>max(z,u)>0. Zero masses and singular matrices allowed.",
"A/X: reviewed analytic card exclusions with independent exact coverage and transformation checks; no compiled Lean theorem or universal H0∪H1 coverage."
)
ROWS[242]=(
"PL68 excludes pure-line SC51 cards 54 and 55 for both signs as global energy saddles in the strictly hard 1000 branch with one usable hard pair.",
"IG/CP/PB, T=3, eight positive integer populations, c=2l-r>0 and h=2r-l>0, common encoder/transducer, preparations and policies; seven soft columns tight and u=z=aX. CO excludes hard 00; hard 01 remains with 1/2≤a<1 and 1/2≤t≤1-a+a². Zero masses and singular matrices allowed.",
"A/X: reviewed analytic card exclusions with independent exact local matrices, coverage, and Bernstein basis checks; 114/115 remained open at this milestone. No compiled Lean theorem."
)
ROWS[243]=(
"PL69: any global saddle among pure-line cards 114/115 must lie in 114−, 114+, or 115+, with hard 10, t>1, and l≠r.",
"IG/CP/PB, T=3, eight positive integer populations, c=2l-r>0 and h=2r-l>0; strictly hard 1000 with exactly one usable hard pair, seven soft columns tight for the same dual, u=z=aX. Zero masses and singular matrices allowed.",
"A/X: reviewed analytic necessary reduction with independent exact coverage; it is not a saddle existence claim. Later exclusions FCL-244/245 supersede the historical remaining branches; no compiled Lean theorem."
)
ROWS[244]=(
"PL70 uniformly excludes pure-line cards 114+ and 115+ as global energy saddles. Together with PL66–PL69, only 114− with hard 10, t>1, l≠r remained open among the nine pure-line labels at this milestone.",
"IG/CP/PB, T=3, eight positive integer populations, c=2l-r>0 and h=2r-l>0; strictly hard 1000, exactly one usable hard pair, seven soft columns tight for the same dual, u=z=aX. Zero masses and singular matrices allowed; no automatic transfer to sub-supports.",
"A/X: reviewed analytic exclusion with exact finite coverage; the 114− branch was later excluded by FCL-245. No compiled Lean theorem."
)
ROWS[245]=(
"PL71 uniformly excludes 114− as a global energy saddle. With PL66–PL70, the nine pure-line labels 54,55,56,57,114,115,166,194,195 are excluded under the seven-tight-soft-column contract.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c=2l-r>0 and h=2r-l>0, strictly hard 1000, exactly one usable hard pair, seven soft columns tight for the same dual. Zero coupling masses and singular matrices allowed; no automatic transfer to sub-supports. Common encoder/transducer, every preparation and adaptive policy, action before observation, only initial hidden label, m persistent states, external clock, no free persistent seed; fix m,T,r and CP class before the IG limit.",
"A/X: reviewed uniform analytic exclusion with independent exact rational Bernstein and physical-domain certificates; no compiled Lean theorem. Other H0∪H1, mixed, and absent-population branches remain separate."
)
ROWS[246]=(
"CO72 uniformly excludes the 12 mixed cards 50,52,53,74,75,76,77,107,108,163,172,173 using CO conditional means. MX72 reconstructs all 14 masses with two independent contrasts.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c=2l-r>0 and h=2r-l>0, strictly hard 1000, exactly one usable hard pair, seven soft columns tight for the same dual. Zero coupling masses and singular matrices allowed. Common encoder/transducer for every preparation and adaptive policy, action before observation, only initial hidden label, m persistent states, external clock, no free persistent seed; fix m,T,r and CP class before the IG limit. Claims concern limiting couplings, not finite-size kernel optimality.",
"A/X: reviewed uniform conditional-support analytic obstruction and independent exact rational reconstruction; no compiled Lean theorem or universal mixed-support exclusion."
)
ROWS[247]=(
"Three finite rational counterexamples refute weakened transfers: marginal-only rather than joint laws in the replica lemma; fixing one seed uniformly from an averaged guarantee; and excluding stochastic kernels from deterministic-card nonrealizability.",
"Explicit finite examples with exact rational probabilities and dyadic entropies measured in bits. No correctly stated public lemma is refuted; no global Gaussian, Coulomb, or stability theorem is imported.",
"CE/X: three exact Fraction counterexamples and documentary audit; no additional mixed card is excluded, no external global theorem independently validated, and no compiled Lean theorem."
)
ROWS[248]=(
"Signed branches 49−,51−,109+,145−,165−,189−,191−,193−,207−,209− are uniformly excluded by ten Farkas margin identities; diagonal branch 109+ separately uses DL65.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c=2l-r>0 and h=2r-l>0, strictly hard 1000 with exactly one usable hard pair, seven soft columns tight for a common dual. Zero masses and singular matrices allowed. Independent angles a=z/X and b=u/X; no inclusion-only transfer to sub-supports.",
"A/X: analytic margin proof with independently verified exact rational column weights and coefficients; opposite signs are not closed by these identities alone, and no compiled Lean theorem."
)
ROWS[249]=(
"Mixed cards 144 and 145 are excluded for both signs: 144−/144+/145+ by contradiction of mass at the full stationary point and 145− by FCL-248. At this milestone 28 mixed cards remained, 24 outside H0∪H1.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c=2l-r>0 and h=2r-l>0, strictly hard 1000, exactly one usable hard pair, seven soft columns tight for a common dual. Zero masses and singular matrices allowed. Independent angles a=z/X,b=u/X; no inclusion-only transfer to sub-supports.",
"A/X: analytic mass-contradiction exclusion with exact rational Bernstein coverage and independent reconstruction; no general H0∪H1 coverage, no degree-bound change, and no compiled Lean theorem."
)
ROWS[250]=(
"Mixed cards 126,127,128,129,216,217 are excluded for both signs. At this milestone 22 mixed labels remained, 18 outside H0∪H1, with 35 signed obligations, 28 outside H0∪H1.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c,h>0, strictly hard 1000, exactly one usable hard pair and seven soft columns tight for a common dual. Angles independent; zero masses and singular matrices allowed. Effective coupling and diagonal DL65 bridge explicit; no automatic transfer to sub-supports.",
"A/X: analytic mass-numerator contradiction using both necessary gradients, independently checked exact rational Bernstein and categorical certificates; no compiled Lean theorem."
)

ROWS[251]=(
"At fixed categorical charges, full stationarity, nonnegative masses, and all valid physical reduced costs imply PB through a permutation identity expressed as a sum of nonnegative terms. A coercive bound makes it strict for eight positive populations and b<1.",
"Use the same stationary coupling and the same physical lower dual, all marginals and complementary-slackness equalities; exchange modes while preserving charges and types. Local reconstruction keeps singularities and zero masses. Numerical contrasts alone supply no PB sign.",
"A/X: reviewed analytic permutation/stationarity proof with explicit defect and exact symbolic checks. It yields no new support exclusion, rationality of 158 supports, or compiled Lean theorem."
)
ROWS[252]=(
"The classical Sloth polynomial retains a negative Bernstein coefficient at every degree on one cell of any finite closed triangular cover contained in its domain. In contrast, a factorization with a remainder strictly positive on the closed set is a sufficient termination condition.",
"Use the explicit public polynomial, nondegenerate triangles, and arbitrary finite degrees. The sufficient condition requires strict positivity on the CLOSED set, not only in its interior. The face criterion applies to an existing certificate with nonnegative coefficients.",
"A/X and scoped primary-source review: exact rational Gram identities, symbolic coefficient, and degree shifts checked. This is a certificate-method boundary, not a new card exclusion or compiled Lean theorem."
)
ROWS[253]=(
"The ten mixed cards 188–193 and 206–209 are excluded for both signs; 15 previously open obligations are certified and five negative signs use MM74. At this milestone 12 mixed labels remained, eight outside H0∪H1, and 20 signed obligations remained, 13 outside H0∪H1.",
"IG/CP/PB, T=3, eight STRICTLY positive integer populations, c,h>0, strictly hard 1000, exactly one usable hard pair and seven soft columns tight for the same dual. Keep the effective coupling and two independent angles; zero masses and singular matrices allowed. Extra diagonal columns connect to unions 196/197 through DL65.",
"A/X: analytic mass/scale/necessary-gradient contradictions with independently checked exact rational Bernstein and categorical certificates; no compiled Lean theorem."
)
ROWS[254]=(
"The 158 independent soft supports split into 55 of rank five and 103 of rank six; four margin compatibilities require a zero population. For a fixed rational profile and a POSITIVE-DEFINITE energy-matrix branch, remaining stationarity reduces to at most one admissible root of a polynomial of degree at most six.",
"T=3 A2/S1 branch with strictly hard 1000, one hard pair, same coupling and two complete lower duals. In rank five retain profile compatibility and a free dual price. The degree conclusion requires Mhat(theta) positive definite, which the inventory alone does not guarantee. Singular endpoints, degenerate intervals, and absent populations remain separate.",
"A/X conditional: analytic scalar-interval and linear-inequality reduction plus finite exact rational diagnostics; a local candidate was rejected exactly and gives no IG optimum. No general feasibility-by-grid theorem, forced rationality, singular closure, or compiled Lean claim."
)
ROWS[255]=(
"Two elementary rational semidefinite-program examples show that Slater feasibility and uniqueness of both optimizers force neither rational optimal solutions, strict complementarity, nor a zero-dimensional complex KKT variety.",
"Explicit public 2-by-2 and 3-by-3 SDPs; analytic uniqueness proof and exact rational or Q(sqrt(2)) verification of KKT identities, minors, and KKT lines. No automatic transfer to IG/CP/PB or generic degree claims.",
"CE/A/X: exact illustrative counterexamples and corrected analytic identities; no compiled Lean theorem or causal application is claimed."
)
ROWS[256]=(
"MM77 excludes the final eight mixed cards outside H0∪H1: 48,49,51,109,110,111,112,162; 13 signed obligations are newly certified. Four compatible mixed labels and seven signed obligations remain in this catalogue, none outside H0∪H1.",
"IG/CP/PB, T=3, eight positive integer populations, c,h>0, strictly hard 1000, exactly one usable hard pair, seven soft columns tight for the same dual AND the same effective coupling. Independent angles; zero masses and singular matrices allowed. Extra diagonal columns connect to DL65 on unions 59/116/117/167.",
"A/X: reviewed analytic mass/necessary-gradient exclusions with independently reconstructed exact rational certificates; no existence or optimality of 113/161/164/165, general closure, or compiled Lean theorem."
)
ROWS[257]=(
"SG77: every invariant two-layer categorical transport with CP margins and eight positive populations has a connected aggregate graph. Its projected five-dimensional physical energy matrix is positive definite, even when some transport masses vanish.",
"T=3,k=1 canonical A2/S1 profile; populations (l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)>0, s=±1, c=2l-r>0,h=2r-l>0. Two nonnegative effective transports with their respective layer margins, retaining the necessary CP congruence. Potentials invariant under interchange of the two A modes, projected under three physical constraints. No conclusion for the full all-mode/state Laplacian.",
"A/X: uniform analytic connectivity and positive-definiteness proof with exact bounded partition/cut checks, independently reconstructed; does not close the 154 independent supports, absent-population strata, or the global causal bridge. No compiled Lean theorem."
)
ROWS[258]=(
"Auxiliary tools 77: for a positive rational quotient from a PSD pencil on a nondegenerate interval, isolated critical points have degree at most 2 rank D−2; a SINGLE rational quadric with mixed rational linear constraints has a witness in one real field of degree at most two whenever it has a real witness, even with an indefinite Hessian.",
"The symmetric rational pencil is PSD on [a,b], a<b, and the right-hand side is orthogonal to its common kernel; require a nonflat branch and rank D>=2 for the critical-degree claim. For the quadric, allow finitely many weak/strict rational affine constraints, restrict the gradient to the active stratum, and use only one quadratic equation.",
"A/X: analytic auxiliary proofs with separate exact illustrative identities; no compiled Lean theorem, polynomial-time complexity claim, multi-quadric extension, or automatic causal application."
)
ROWS[259]=(
"D6→SC51[113]+: the previously established global D6 witness realizes strictly hard 1000 with context [0,1,-1,-1], 14 positive masses, 14 equalities, and 14 strict slacks. The energy and joint field of this constructed saddle have degree six. No optimal saddle in this CP class can have all its potentials or all its masses in a common real field of degree at most two.",
"Canonical IG/CP/PB, T=3,k=1,m=16,r=10,q≡7 (mod 45); action before observation, common encoder/transducer, m persistent states, external clock, no free persistent seed. Fix parameters before the IG limit; the full declared support is exposed by the same dual in each layer.",
"A/X with existing D6 bridge: analytic proof and exact computation distinguished; complement class q≡3 (mod 45) has soft 161 but hard 1110 and does not realize 161/hard 1000. No general alignment, new causal degree-six discovery, or compiled Lean theorem for this bridge."
)
ROWS[260]=(
"SG78: when at least one category is absent, the margins of both layers force connectivity of the graph of PRESENT categories throughout the canonical T=3,k=1,c,h>0 branch. No CP congruence is needed on this boundary. The physical block has dimension N−3 and positive-definite energy; physical stationarity is equivalent to full stationarity on present categories.",
"IG/CP/PB; transport invariant under exchange of the two A modes; nonnegative canonical populations, s=±1,l,r>0,c,h>0. Remove zero categories before W^{-1}; enforce two modal centerings and weighted orthogonality to the type direction. No five-dimensional PD claim when N<8.",
"A/X: uniform analytic proof with separate illustrative exact rational checks and independent counterreview. Rational potential only follows from rational transport; no support realization/exclusion, boundary-phase classification, new degree bound, or compiled Lean theorem."
)
ROWS[261]=(
"IC78 uniformly excludes 18 independent soft supports under strictly hard 1000: 16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151. All their physical SC51 phases and both signs are covered. This leaves 136 of the formerly 154 unclosed independent supports.",
"IG/CP/PB, T=3,k=1, eight STRICTLY positive integer populations, c,h>0, one hard pair; integer supports exposed by their common dual even at zero mass. Retain rank-five compatibility and free price zeta; fix parameters before the limit.",
"A/X: analytic exclusions plus independently reviewed exact finite certificates. Among 664 signed catalogue obligations, 214 are excluded and 450 support-CLOSURE obligations remain OPEN; those 450 are not unbounded algebraic degrees and differ from FCL-235's 450 finite rejected cards. No compiled Lean theorem."
)
ROWS[262]=(
"For a FIXED canonical CP profile, every COMPLETE saddle in the strictly hard 1000, one-hard-pair SP51 stratum with declared SC51 soft support 113/161/164/165 has contrasts, physical potential, 14 masses, and energy in a single real field of degree at most six; complete dual prices can be chosen in that field. A singleton marginal projection gives a rational witness.",
"IG/CP/PB, T=3,k=1,A2/S1, eight STRICTLY positive integer populations, c,h>0. All 14 declared cells stay tight under the same dual in their layer, including at zero mass. Fix profile and CP class before the limit; normalize Mp=b. All physical reduced costs remain required and two free prices per layer are global gauges.",
"A/X conditional to these four declared complete-saddle strata: reviewed analytic proof and exact Fraction checks of circuits, hard motifs, and compressions, without a population grid. It asserts no new saddle existence, card exclusion, all-horizons degree-six bound, or compiled Lean theorem."
)
