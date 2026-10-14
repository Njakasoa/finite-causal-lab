"""Generate four self-contained LaTeX-picture figures and exact-data certificate.

Only files in this figures/ directory are written. The plotting coordinates are
decimal display approximations; every scientific value is a Fraction.
"""

from __future__ import annotations

import argparse
import ast
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EXAMPLES = ROOT / "experiments/lab_scientific_review_20261014/examples"
CLAIMS = HERE.parent / "registry_before.json"
TEX = HERE / "figures.tex"
CERT = HERE / "checkcertificate.json"
SCRIPT = HERE / "figures.py"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def fs(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def read_bits() -> tuple[tuple[int, ...], ...]:
    tree = ast.parse((EXAMPLES / "check.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "BITS" for target in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError("BITS absent from examples/check.py")


def scientific_data() -> dict:
    source = json.loads((EXAMPLES / "certificate.json").read_text(encoding="utf-8"))
    claims = json.loads(CLAIMS.read_text(encoding="utf-8"))
    if isinstance(claims, dict):
        statements = {x["id"]: x["statement"] for x in claims["claims"]}
    else:
        statements = {x["id"]: x["statement"] for x in claims}
    assert "FCL-031" in statements and "FCL-033" in statements and "FCL-054" in statements

    bits = read_bits()
    assert bits == ((1, 1, 0), (1, 0, 1), (0, 1, 1))
    small = source["three_label_machine"]
    word_map = {str(i): "".join(map(str, word)) for i, word in enumerate(bits)}
    assert small["labels_to_cells"] == word_map
    tensor = {"".join(map(str, word)): 1 for word in bits}
    assert small["tensor"]["entries"] == tensor
    assert small["tensor"]["margins"] == [[1, 2]] * 3
    assert Fraction(small["optimal_success_from_GH_G041"]) == Fraction(1, 4)
    assert all(Fraction(item["ideal_transcript_mass"]) == Fraction(1, 4)
               for item in small["conditional_success"])
    partitions = []
    for t in range(3):
        low = [i for i, word in enumerate(bits) if word[t] == 0]
        high = [i for i, word in enumerate(bits) if word[t] == 1]
        assert len(low) == 1 and len(high) == 2
        partitions.append({"round": t + 1, "state_0_labels": low, "state_1_labels": high})

    curves = []
    with localcontext() as ctx:
        ctx.prec = 40
        ln2 = Decimal(2).ln()
        for q, m in ((2, 3), (3, 2)):
            points = []
            for t in range(2, 9):
                s = Fraction(1, q**t)
                assert s * q**t == 1
                log_ordinate = Decimal(t) * Decimal(q).ln() / ln2
                x = Decimal(29) + Decimal(t - 2) * Decimal(17)
                y = Decimal(17) + log_ordinate * Decimal(4)
                points.append({
                    "T": t, "success": fs(s),
                    "plot_minus_log2_success": str(log_ordinate.quantize(Decimal("0.000001"))),
                    "x_mm": str(x.quantize(Decimal("0.01"))),
                    "y_mm": str(y.quantize(Decimal("0.01"))),
                })
            curves.append({"n": 6, "m": m, "q": q, "r": 0, "points": points})

    sizing = source["twelve_label_sizing"]
    assert sizing["n"] == 12 and sizing["T"] == 3
    bars = []
    for m, expected in ((9, Fraction(1, 3)), (10, Fraction(1, 2))):
        entry = next(x for x in sizing["cases"] if x["states"] == m)
        assert Fraction(entry["success_from_FCL054"]) == expected
        assert Fraction(entry["error_from_FCL054"]) == 1 - expected
        bars.append({"class": "dynamic", "n": 12, "T": 3, "m": m, "success": fs(expected)})
    static = Fraction(sizing["static_success_at_m10_from_FCL033"])
    assert static == Fraction(1, 8)
    bars.append({"class": "static", "n": 12, "T": 3, "m": 10, "success": fs(static)})
    assert Fraction(sizing["error_tolerance"]) == Fraction(1, 2)
    assert sizing["minimum_states_from_FCL054"] == 10

    return {
        "figure_1": {"type": "causal_schematic", "proof_status": "schéma explicatif, non preuve",
                     "contract": "FCL-031; E reads the hidden label once; action precedes the joint kernel; tester history/private seed and external clock are not billed as transducer states"},
        "figure_2": {"type": "exact_rational_curves", "source_claim": "FCL-031 divisible case",
                     "display_scale": "minus_log2_success", "curves": curves,
                     "proof_status": "fractional points checked; graphical placement approximate; no new theorem"},
        "figure_3": {"type": "exact_three_label_witness", "source": "examples/check.py and certificate.json",
                     "labels_to_cells": word_map, "partitions": partitions, "tensor": tensor,
                     "margins_state_0_state_1": [[1, 2]] * 3,
                     "uniform_block_conditional_success": "1/4",
                     "proof_status": "exact witness; global optimality uses GH integer attainment and G041, not this figure"},
        "figure_4": {"type": "exact_rational_bars", "source_claims": ["FCL-054", "FCL-033"],
                     "n": 12, "T": 3, "bars": bars, "tolerance_tv": "1/2",
                     "minimum_dynamic_states_from_FCL054": 10,
                     "proof_status": "exact arithmetic conditional on historical analytic claims; no new Lean instance theorem"},
    }


def picture_segment(a: dict, b: dict) -> str:
    x1, y1 = Decimal(a["x_mm"]), Decimal(a["y_mm"])
    x2, y2 = Decimal(b["x_mm"]), Decimal(b["y_mm"])
    xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
    return f"\\qbezier({x1},{y1})({xm},{ym})({x2},{y2})"


def figure_one() -> str:
    return r"""
% Figure 1: causal diagram (explanatory only; no package or external asset).
\begin{figure}[htbp]
\centering
\setlength{\unitlength}{1mm}
\begin{picture}(150,71)
\put(3,60){\framebox(27,9){\scriptsize pr\'eparation $\rho$}}
\put(30,64.5){\rule{8mm}{0.2pt}}
\put(38,64.5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(38,60){\framebox(28,9){\scriptsize label cach\'e $I$}}
\put(66,64.5){\rule{8mm}{0.2pt}}
\put(74,64.5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(74,60){\framebox(23,9){\scriptsize encodeur $E$}}
\put(97,64.5){\rule{8mm}{0.2pt}}
\put(105,64.5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(105,60){\framebox(42,9){\scriptsize $S_0\sim E(\cdot\mid I)$}}
\put(105,54){\makebox(42,5){\scriptsize $m$ \`etats factur\'es}}
\put(109,42){\framebox(28,8){\scriptsize $S_{t-1}$}}
\put(123,50){\rule{0.2pt}{10mm}}
\put(123,50){\makebox(0,0){$\scriptstyle\downarrow$}}
\put(123,33){\rule{0.2pt}{9mm}}
\put(123,33){\makebox(0,0){$\scriptstyle\downarrow$}}
\put(3,42){\framebox(54,8){\scriptsize testeur $\pi_t(H_{t-1},U)$}}
\put(57,46){\rule{8mm}{0.2pt}}
\put(65,46){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(65,42){\framebox(28,8){\scriptsize action $A_t$}}
\put(93,46){\rule{4mm}{0.2pt}}
\put(97,30){\rule{0.2pt}{16mm}}
\put(97,30){\rule{4mm}{0.2pt}}
\put(101,30){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(101,24){\framebox(46,9){\scriptsize $Q_t(Y_t,S_t\mid S_{t-1},A_t)$}}
\put(9,24){\framebox(43,9){\scriptsize horloge externe $t$}}
\put(52,28.5){\rule{49mm}{0.2pt}}
\put(101,28.5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(124,14){\rule{0.2pt}{10mm}}
\put(124,14){\makebox(0,0){$\scriptstyle\downarrow$}}
\put(83,5){\framebox(64,9){\scriptsize sortie jointe $(Y_t,S_t)$}}
\put(54,16){\scriptsize seul $Y_t$ vers le testeur}
\put(4,8){\makebox(73,6)[l]{\scriptsize $H_t=(H_{t-1},A_t,Y_t)$ ; $U$ priv\'ee}}
\put(76,9){\rule{7mm}{0.2pt}}
\put(76,9){\makebox(0,0)[r]{$\scriptstyle\leftarrow$}}
\put(5,14){\rule{0.2pt}{28mm}}
\put(5,42){\makebox(0,0){$\scriptstyle\uparrow$}}
\end{picture}
\caption{Sch\'ema du cadre causal de la section~\ref{sec:contrats}. La pr\'eparation $\rho$ choisit le label cach\'e $I$ ; l'encodeur $E$ le lit une fois. Au tour $t$, le testeur choisit $A_t$ d'apr\`es son historique $H_{t-1}$ et sa graine priv\'ee $U$ avant l'application du noyau joint $Q_t$. Le testeur re\c{c}oit seulement $Y_t$ ; $S_t$ reste priv\'e et initialise le tour suivant. L'horloge externe et la m\'emoire du testeur sont distinctes des $m$ \`etats factur\'es du transducteur. Ce sch\'ema n'est pas une preuve.}
\label{fig:labreview-causal}
\end{figure}
""".strip()


def figure_two(curves: list[dict]) -> str:
    lines = [r"""
% Figure 2: exact fractions, logarithmic display coordinates.
\begin{figure}[htbp]
\centering
\setlength{\unitlength}{1mm}
\begin{picture}(150,84)
\put(5,75){\scriptsize $-\log_2 s$}
\put(21,17){\rule{120mm}{0.2pt}}
\put(141,17){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(21,17){\rule{0.2pt}{58mm}}
\put(21,75){\makebox(0,0){$\scriptstyle\uparrow$}}
\put(143,14){\scriptsize $T$}
""".strip()]
    for z in (0, 4, 8, 12):
        y = 17 + 4 * z
        lines.append(f"\\put(19,{y}){{\\rule{{2mm}}{{0.2pt}}}}")
        lines.append(f"\\put(9,{y-2}){{\\makebox(9,4)[r]{{\\scriptsize {z}}}}}")
    for t in range(2, 9):
        x = 29 + 17 * (t-2)
        lines.append(f"\\put({x},15){{\\rule{{0.2pt}}{{2mm}}}}")
        lines.append(f"\\put({x-2},9){{\\makebox(4,5){{\\scriptsize {t}}}}}")
    for curve in curves:
        points = curve["points"]
        lines.extend(picture_segment(a,b) for a,b in zip(points,points[1:]))
        for point in points:
            x, y = Decimal(point["x_mm"]), Decimal(point["y_mm"])
            if curve["q"] == 2:
                lines.append(f"\\put({x-Decimal('0.8')},{y-Decimal('0.8')}){{\\rule{{1.6mm}}{{1.6mm}}}}")
            else:
                lines.append(f"\\put({x-Decimal(1)},{y-Decimal(1)}){{\\framebox(2,2){{}}}}")
    lines.extend([r"""
\put(33.2,75.2){\rule{1.6mm}{1.6mm}}
\put(38,73){\makebox(44,6)[l]{\scriptsize $q=2$, $(n,m)=(6,3)$}}
\put(84,75){\framebox(2,2){}}
\put(89,73){\makebox(52,6)[l]{\scriptsize $q=3$, $(n,m)=(6,2)$}}
\end{picture}
\caption{Cas divisible $n=mq$ et $r=0$ du th\'eor\`eme~\ref{thm:identite} : pour $T=2,\ldots,8$, chaque succ\`es minimax est la fraction exacte $s=q^{-T}$, avec $(n,m)=(6,3)$ ou $(6,2)$. L'identit\'e $M=q$ suit de H\"older et du calendrier diagonal. L'ordonn\'ee $-\log_2 s$ sert uniquement \`a la lecture ; les fractions et les points sont conserv\'es dans le certificat de figure. Ce trac\'e n'ajoute aucun th\'eor\`eme.}
\label{fig:labreview-divisible}
\end{figure}
""".strip()])
    return "\n".join(lines)


def figure_three() -> str:
    return r"""
% Figure 3: exact three-label witness; no policy P0/P1/P2 notation is used.
\begin{figure}[htbp]
\centering
\setlength{\unitlength}{1mm}
\begin{picture}(150,69)
\put(2,60){\scriptsize $m=2,\ n=3,\ T=3$}
\put(17,49){\makebox(36,6){\scriptsize $t=1$}}
\put(57,49){\makebox(36,6){\scriptsize $t=2$}}
\put(97,49){\makebox(36,6){\scriptsize $t=3$}}
\put(3,41){\scriptsize $S=1$}
\put(3,32){\scriptsize $S=0$}
\put(17,40){\framebox(36,8){\scriptsize $\{0,1\}$}}
\put(57,40){\framebox(36,8){\scriptsize $\{0,2\}$}}
\put(97,40){\framebox(36,8){\scriptsize $\{1,2\}$}}
\put(17,31){\framebox(36,8){\scriptsize $\{2\}$}}
\put(57,31){\framebox(36,8){\scriptsize $\{1\}$}}
\put(97,31){\framebox(36,8){\scriptsize $\{0\}$}}
\put(75,25){\rule{0.2pt}{5mm}}
\put(75,25){\makebox(0,0){$\scriptstyle\downarrow$}}
\put(15,23){\scriptsize label}
\put(45,23){\scriptsize $b_1$}
\put(67,23){\scriptsize $b_2$}
\put(89,23){\scriptsize $b_3$}
\put(113,23){\scriptsize cellule}
\put(15,15){\scriptsize $0$}
\put(46,15){\scriptsize $1$}
\put(68,15){\scriptsize $1$}
\put(90,15){\scriptsize $0$}
\put(97,17){\rule{13mm}{0.2pt}}
\put(110,17){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(113,15){\scriptsize $A_{110}=1$}
\put(15,9){\scriptsize $1$}
\put(46,9){\scriptsize $1$}
\put(68,9){\scriptsize $0$}
\put(90,9){\scriptsize $1$}
\put(97,11){\rule{13mm}{0.2pt}}
\put(110,11){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(113,9){\scriptsize $A_{101}=1$}
\put(15,3){\scriptsize $2$}
\put(46,3){\scriptsize $0$}
\put(68,3){\scriptsize $1$}
\put(90,3){\scriptsize $1$}
\put(97,5){\rule{13mm}{0.2pt}}
\put(110,5){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(113,3){\scriptsize $A_{011}=1$}
\end{picture}
\caption{T\'emoin exact \`a trois labels de la section~\ref{sec:exemples}. Les blocs $S=1$ et $S=0$ sont affich\'es dans l'ordre temporel : les singletons bas sont $\{2\}$, $\{1\}$, $\{0\}$. Les mots des labels $0,1,2$ sont respectivement $110,101,011$, donc seules $A_{110}=A_{101}=A_{011}=1$ ; chaque marge vaut $(1,2)$. Le noyau uniforme dans chaque bloc donne un succ\`es conditionnel $1/4$ pour chaque label. L'optimalit\'e globale rel\`eve des th\'eor\`emes~\ref{thm:atteinte} et~\ref{thm:identite}, et non du dessin.}
\label{fig:labreview-three-label}
\end{figure}
""".strip()


def figure_four(bars: list[dict]) -> str:
    height = {"1/3": 32, "1/2": 48, "1/8": 12}
    xs = [36, 74, 112]
    lines = [r"""
% Figure 4: exact arithmetic conditional on historical FCL-054/FCL-033.
\begin{figure}[htbp]
\centering
\setlength{\unitlength}{1mm}
\begin{picture}(150,73)
\put(4,64){\scriptsize succ\`es $s$}
\put(24,15){\rule{120mm}{0.2pt}}
\put(144,15){\makebox(0,0)[l]{$\scriptstyle\rightarrow$}}
\put(24,15){\rule{0.2pt}{53mm}}
\put(24,68){\makebox(0,0){$\scriptstyle\uparrow$}}
""".strip()]
    for value, dy in (("0",0),("1/8",12),("1/3",32),("1/2",48)):
        y = 15+dy
        lines.append(f"\\put(22,{y}){{\\rule{{2mm}}{{0.2pt}}}}")
        lines.append(f"\\put(4,{y-2}){{\\makebox(17,4)[r]{{\\scriptsize ${value}$}}}}")
    for bar, x in zip(bars,xs):
        s = bar["success"]
        ytop = 15+height[s]
        lines.append(f"\\put({x},15){{\\framebox(19,{height[s]}){{}}}}")
        if bar["class"] == "dynamic":
            for offset in (4,8,12,16):
                lines.append(f"\\put({x+offset},15){{\\rule{{0.2pt}}{{{height[s]}mm}}}}")
        else:
            lines.append(f"\\put({x+4},15){{\\rule{{11mm}}{{{height[s]}mm}}}}")
        lines.append(f"\\put({x}, {ytop+2}){{\\makebox(19,5){{\\scriptsize ${s}$}}}}")
        kind = "dynamique" if bar["class"] == "dynamic" else "statique"
        lines.append(f"\\put({x-6},7){{\\makebox(31,5){{\\scriptsize {kind}}}}}")
        lines.append(f"\\put({x-6},2){{\\makebox(31,5){{\\scriptsize $m={bar['m']}$}}}}")
    lines.extend([r"""
\end{picture}
\caption{Dimensionnement exact pour $n=12$, $T=3$, dans la section~\ref{sec:exemples}. La proposition~\ref{prop:static} donne les succ\`es dynamiques $1/3$ \`a $m=9$ et $1/2$ \`a $m=10$, ainsi que le succ\`es statique $1/8$ \`a $m=10$. Les trois fractions sont rev\'erifi\'ees rationnellement. La tol\'erance TV $1/2$ requiert donc $m=10$ sous les hypoth\`eses de la formule analytique. Aucune nouvelle formalisation Lean d'instance n'est revendiqu\'ee.}
\label{fig:labreview-sizing}
\end{figure}
""".strip()])
    return "\n".join(lines)


def render(data: dict) -> str:
    tex = "\n\n".join((
        "% Autogenerated by figures.py; self-contained LaTeX picture environments.\n"
        "% Paste into main_v0_1.tex; no \\input or external image is required.\n"
        + figure_one(),
        figure_two(data["figure_2"]["curves"]),
        figure_three(),
        figure_four(data["figure_4"]["bars"]),
    )) + "\n"
    assert tex.count("\\begin{figure}") == tex.count("\\end{figure}") == 4
    assert tex.count("\\begin{picture}") == tex.count("\\end{picture}") == 4
    assert not any(token in tex for token in
                   ("\\includegraphics", "\\input{", "\\usepackage", "\\line(", "\\vector(", "\\circle"))
    assert all(Decimal(x) >= 0 and Decimal(y) >= 0 for x, y in
               re.findall(r"\\put\(([-.\d]+),\s*([-.\d]+)\)", tex))
    return tex


def certificate(data: dict, tex: str) -> dict:
    source_paths = (SCRIPT, EXAMPLES / "check.py", EXAMPLES / "certificate.json", CLAIMS)
    return {
        "schema": "lab-review-picture-figures-v1",
        "command_write": "python3 experiments/lab_scientific_review_20261014/figures/figures.py --write",
        "command_check": "python3 experiments/lab_scientific_review_20261014/figures/figures.py --check",
        "runtime_limit_seconds": 600,
        "source_sha256": {str(p.relative_to(ROOT)): digest(p) for p in source_paths},
        "figures_tex_sha256": sha256(tex.encode("utf-8")).hexdigest(),
        "figure_count": 4,
        "format": "monolithic LaTeX picture; no added package, includegraphics, or external input",
        "scientific_data": data,
        "scope": "Four explanatory/instance figures only; no new claim, global proof, or Lean theorem",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--write", action="store_true")
    action.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = scientific_data()
    tex = render(data)
    cert = certificate(data, tex)
    cert_text = json.dumps(cert, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.write:
        TEX.write_text(tex, encoding="utf-8")
        CERT.write_text(cert_text, encoding="utf-8")
    else:
        assert TEX.read_text(encoding="utf-8") == tex, "figures.tex drift"
        assert CERT.read_text(encoding="utf-8") == cert_text, "checkcertificate.json drift"
    print(json.dumps({"status": "ok", "action": "write" if args.write else "check",
                      "figure_count": 4, "figures_tex_sha256": cert["figures_tex_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
