"""Second pass of v0.2 corrections, after the independent check of the first pass.
Usage: edit_pass2.py main_v0_2.tex supplement_v0_2.tex. Each replacement must match exactly once."""
import sys, pathlib
def apply(path, R):
    p = pathlib.Path(path); s = p.read_text()
    for a, b in R:
        n = s.count(a)
        if n != 1: sys.exit(f"{path}: match count {n} for {a[:90]!r}")
        s = s.replace(a, b)
    p.write_text(s); print(path, len(R), "replacements")
MAIN = [
# Blocking: pseudoinverse formula is only valid on the orthogonality condition
(r"""where $E^\ast=(2m/c^2)\,C_s$ with $c=45/128$, that is,
$E^\ast=\min\delta^{\mathsf T}(L_B|_U)^\dagger\delta$ over the seeded
profiles and closed fibers of Theorem~\ref{thm:classe}.""",
r"""where $E^\ast=(2m/c^2)\,C_s$ with $c=45/128$, that is,
$E^\ast=\min_{(h,\delta)\in\Delta_s}\min_{B\in\mathcal F_h}F(B,\delta)$ as in
Theorem~\ref{thm:classe}, with $F(B,\delta)=\delta^{\mathsf T}(L_B|_U)^\dagger\delta$
when $\delta\perp\ker(L_B|_U)$ and $F(B,\delta)=+\infty$ otherwise
(Proposition~\ref{prop:energie})."""),
# Pointer to the stability bound
(r"""\path{DegreeSix.GeneralCausal.preparation_tv_le} (supplement,
subsection ``Finite-horizon causal bridge (G041)'').""",
r"""\path{DegreeSix.GeneralCausal.preparation_tv_le} (supplement,
subsection ``Budget robustness and rational approximations'' and the
index of G042--G044 additions)."""),
# Kubjas-Rosen gives the value, not irrationality/non-attainment
(r"""Theorem~4.1 of \cite{kubjas}, on the
diagonal of product laws, yields
Proposition~\ref{prop:bit} for every $T$.""",
r"""Theorem~4.1 of \cite{kubjas}, on the
diagonal of product laws, yields the
value in Proposition~\ref{prop:bit} for
every $T$."""),
]
SUPP = [
(r"""Version~0.2 incorporates the corrections of the independent local review""",
 r"""Version~0.2 incorporates corrections from the independent local review"""),
(r"""The lattice $(1/45)\mathbb Z$ of Lemma~\ref{lem:near} would suffice;""",
 r"""The lattice $(1/45)\mathbb Z$, fixed by the denominators $9$ and $15$ in~\eqref{eq:degrees}, would suffice;"""),
(r"""The same remark applies to the bounds quoted in FCL-242 and FCL-254.""",
 r"""The same remark applies to the conditional bounds of FCL-254 and FCL-262."""),
(r"""and outside
their zeros and poles specialization preserves the basis, the dimension
$N_a$ of the quotient algebra, and the characteristic polynomial.""",
 r"""and, outside
their zeros and poles and those of the cofactors expressing the basis in
terms of the KKT generators and conversely, specialization preserves the
basis, the dimension $N_a$ of the quotient algebra, and the characteristic
polynomial."""),
(r"""invariant, and $u\mapsto u\tr L_Bu$ is linear in $B$.""",
 r"""invariant, and $B\mapsto u\tr L_Bu$ is linear."""),
(r"""The margin functionals are
$c_l+\pi I+\kappa J+\rho K$ and $c_h+\pi n+\theta L$, of total rank six.""",
 r"""The margin functionals are
$c_l+\pi I+\kappa J+\pi_KK$ and $c_h+\pi n+\pi_LL$, of total rank six
(the prices $\pi_K,\pi_L$ are unrelated to the reduced costs $\rho$ and the
pencil parameter $\theta$ below)."""),
(r"""at $\theta_*$. The same argument applies at an endpoint.""",
 r"""at $\theta_*$. The same argument applies at an endpoint. This uniqueness
step is added in version~0.2 of this exposition; it is not spelled out in
the archived FD/AW notes."""),
]
apply(sys.argv[1], MAIN); apply(sys.argv[2], SUPP)
