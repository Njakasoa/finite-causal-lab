#!/usr/bin/env python3
"""Assemble the reviewed anonymous article from the archived Claude block."""
from __future__ import annotations
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CLAUDE = REPO / "experiments/claude_lab_review_20261014/response.md"
EXAMPLES = HERE / "examples/applications.tex"
REFERENCES = HERE / "references_review.tex"
FIGURES = HERE / "figures/figures.tex"
OUT = HERE / "drafts/main006.tex"
EXPECTED = {
    CLAUDE: "da854d77ea3c64c38447cfb328c1c3b1314a310e6d2d18aa42a6b834d58b490a",
    EXAMPLES: "90406c38923eb296956cc7cbe131c84739bae788385a91e7699820042044edd0",
    REFERENCES: "b48efbb4f54a89b8e48b629f9aa9e9b9e31e6d3a597fb148ebf919c4aef6badd",
    FIGURES: "d66307cef2f5b268c9a17e0d87e5c81d993e83bbdfd5b1cf1f042beb6da0bdab",
}
for source, expected in EXPECTED.items():
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != expected:
        raise SystemExit(f"Source changed; review required: {source}: {digest}")
raw = CLAUDE.read_text(encoding="utf-8")
fence = chr(96) * 3
assert raw.count(fence + "latex") == 1
source = raw.split(fence + "latex", 1)[1].split(fence, 1)[0]
assert "\\section{Cadre causal et trois contrats}" in source
assert EXAMPLES.read_text(encoding="utf-8").count("\\subsection{") == 4

def section(start: str, end: str) -> str:
    return source.split(start, 1)[1].split(end, 1)[0]

PREAMBLE = r"""
\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[french]{babel}
\usepackage{amsmath,amssymb,amsthm,booktabs,microtype}
\usepackage{hyperref}
\usepackage[a4paper,margin=30mm]{geometry}
\DeclareFontShape{T1}{lmr}{m}{sc}{<->ssub*lmr/m/n}{}
\linespread{1.25}
\setlength{\emergencystretch}{1em}
\setlength{\parskip}{0.35em}
\setlength{\parindent}{1.2em}
\allowdisplaybreaks
\hypersetup{hidelinks}
\theoremstyle{plain}
\newtheorem{theoreme}{Théorème}[section]
\newtheorem{proposition}[theoreme]{Proposition}
\newtheorem{lemme}[theoreme]{Lemme}
\newtheorem{corollaire}[theoreme]{Corollaire}
\theoremstyle{definition}
\newtheorem{definition}[theoreme]{Définition}
\newtheorem{exemple}[theoreme]{Exemple}
\theoremstyle{remark}
\newtheorem{remarque}[theoreme]{Remarque}
\newcommand{\TV}{\operatorname{TV}}
\newcommand{\Lab}{\mathsf{L}}
\newcommand{\Act}{\mathsf{A}}
\newcommand{\Obs}{\mathsf{O}}
\newcommand{\Sta}{\mathsf{S}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\ceil}[1]{\left\lceil#1\right\rceil}
\newcommand{\floor}[1]{\left\lfloor#1\right\rfloor}
\newcommand{\nT}[1]{\left\lVert#1\right\rVert_T}
\newcommand{\niv}[1]{\textup{\small[#1]}}
\title{Mémoire finie et simulation causale d'une source à labels :\\
valeurs exactes, défaut d'intégralité et frontières algébriques}
\author{}
\date{}
\begin{document}
\maketitle
\begin{abstract}
Nous étudions la simulation d'une source qui conserve un label parmi $n$
et répond pendant $T$ tours à un interlocuteur adaptatif. Le simulateur
ne lit le label qu'à l'initialisation, puis garde au plus $m$ états et
utilise une horloge externe. Nous séparons trois contrats: approximation
d'une loi diagonale sous préparation fixée; minimax robuste où une machine
commune sert toutes les préparations et politiques; asymptotique du défaut
d'intégralité lorsque $n=mq+r$ et $q$ croît dans une classe de congruence.
Dans le contrat robuste, l'erreur est $1-M(n,m,T)^{-T}$, avec $M$ minimum
d'une norme multilinéaire sur des tenseurs entiers. Une relaxation à
marges entières fournit sa valeur explicite et un critère complet
d'atteinte entière. Dans les classes réalisables, le défaut d'ordre
$q^{-3}$ converge vers une énergie quadratique de type laplacien.
Une classe à trois tours possède une constante de degré algébrique
exactement six. Quatre applications rationnelles illustrent une machine
optimale, deux verdicts d'intégralité, un budget mémoire et une garantie
de perturbation. Nous distinguons preuves analytiques, vérifications
finies exactes et formalisation compilée, sans revendiquer de priorité
sur la base d'un audit d'antériorité ciblé.
\end{abstract}
"""
INTRO = r"\section{Introduction}" + section(r"\section{Introduction}", r"\section{Cadre causal et trois contrats}")
INTRO = INTRO.replace("sans revendication.", "sans revendication de priorité.")
INTRO = INTRO.replace(
    "Chaque énoncé porte son niveau de validation (preuve analytique, vérification exacte,\nformalisation compilée en Lean) ; l'antériorité n'a fait l'objet que d'un\naudit ciblé et aucune priorité n'est revendiquée.",
    "Les niveaux de validation et les limites de l'audit sont indiqués explicitement."
)
INTRO = INTRO.replace(
    r"""  période suffisante vers une constante $C_s$, minimum d'une énergie
  quadratique de type laplacien (théorème~\ref{thm:classe}) ; pour une
  instance de référence, cette constante est algébrique de degré exactement""",
    r"""  période suffisante vers une constante $C_s$
  (théorème~\ref{thm:global-classes}). Dans les classes identifiées par
  une graine entière et des profils réalisables, cette constante est
  le minimum d'une énergie laplacienne
  (théorème~\ref{thm:classe}); pour une instance de référence,
  elle est algébrique de degré exactement"""
)
INTRO = INTRO.replace(
    "Les preuves détaillées, les certificats et la correspondance complète avec\nles énoncés formalisés figurent dans le supplément.",
    "Les preuves détaillées, les certificats et la correspondance avec\nles énoncés formalisés sont réunis dans le dossier technique décrit\nà la section~\\ref{sec:niveaux}."
)
CONTRACTS = r"""
\section{Cadre causal et trois contrats}\label{sec:contrats}
\subsection{Interface et loi effectivement comparée}
Soient $\Lab=\{1,\ldots,n\}$, un alphabet fini d'actions $\Act$,
$\Obs=\Lab$, et une réponse idéale $R:\Lab\times\Act\to\Lab$.
Une action neutre $a_0$ vérifie $R(i,a_0)=i$.
La préparation $\rho\in\Delta(\Lab)$ est choisie avant le jeu.
L'encodeur $E(s_0\mid i)$ lit le label une seule fois et initialise
un état $s_0\in\Sta$, $|\Sta|\le m$. Il n'existe ensuite ni copie
accessible du label, ni graine persistante commune hors de $\Sta$.
Au tour $t$, le testeur choisit $a_t$ selon
$\pi_t(\cdot\mid h_{t-1})$, puis le noyau joint
$Q_t(o_t,s_t\mid s_{t-1},a_t)$ tire l'observation et l'état suivant.
L'action précède l'observation; l'horloge $t$ est externe. Les tirages
de chaque ligne sont frais. Les politiques comportementales ont
rappel parfait et peuvent dépendre de tout le transcript
$h_{t-1}=((a_1,o_1),\ldots,(a_{t-1},o_{t-1}))$.

La loi \emph{marginale} de transcript de la machine est
\begin{equation}\label{eq:law-machine}
P_{\rho,\pi}^{E,Q}(h_T)=
\sum_{i,s_0,\ldots,s_T}\rho(i)E(s_0\mid i)
\prod_{t=1}^{T}\pi_t(a_t\mid h_{t-1})
Q_t(o_t,s_t\mid s_{t-1},a_t).
\end{equation}
La loi idéale est
\begin{equation}\label{eq:law-ideal}
P_{\rho,\pi}^{\star}(h_T)=
\sum_i\rho(i)\prod_{t=1}^{T}
\pi_t(a_t\mid h_{t-1})\mathbf1_{\{o_t=R(i,a_t)\}}.
\end{equation}
Dans les deux lois, le label caché est sommé. La loi jointe de
$(i,h_T)$ peut servir dans une preuve pour une préparation ponctuelle,
mais elle n'est pas la loi comparée dans le contrat ci-dessous.
La variation totale vaut
$\TV(P,Q)=\frac12\sum_h|P(h)-Q(h)|$.

\subsection{Préparation fixée, robustesse, limite de classe}
Dans le contrat C1, une loi $p$ sur $\Lab$ est fixée et connue lors du
choix du simulateur, dont l'état initial est libre mais n'est pas encodé
conditionnellement à un label caché. Sans actions, la cible est
$\Delta_p^{(T)}=\sum_i p_i\delta_{(i,\ldots,i)}$.
La machine émet une loi $\mu$ à comparer à cette cible. Elle ne lit
pas un label caché à chaque tour; une telle lecture modifierait le
contrat.

Dans le contrat C2, la \emph{même} machine est choisie avant la
préparation et la politique. L'erreur robuste est
\begin{equation}\label{eq:contract-c2}
\varepsilon^\star(n,m,T)=
\inf_{\substack{E,Q\\|\Sta|\le m}}
\sup_{\rho\in\Delta(\Lab)}
\sup_{\pi\text{ causale}}
\TV(P_{\rho,\pi}^{E,Q},P_{\rho,\pi}^{\star}).
\end{equation}
Le budget signifie au plus $m$ états. Les politiques peuvent être
adaptatives; leur éventuelle graine privée est indépendante de la
préparation et de la machine.

Dans le contrat C3, $m,T\ge2$ et $0<r<m$ restent fixés,
$n=mq+r$, et $q\to\infty$ sur une classe de congruence précisée.
Les limites en $m$, en $T$ et en $q$ ne sont pas interverties.

\begin{remarque}[Trois contrats, trois valeurs]\label{rem:trois-valeurs}
Pour $n=2,m=1,T=2$, l'erreur C1 pour le bit uniforme est
$\sqrt2-1$; l'erreur robuste C2 est $3/4$. Si une graine persistante
commune à l'encodeur et au transducteur est offerte hors budget,
une autre classe de ressources donne $1/2$. Cette dernière valeur
n'appartient pas à \eqref{eq:contract-c2}.
\end{remarque}

\subsection{Niveaux de validation}\label{sec:niveaux}
La marque \niv{A} désigne une preuve analytique rédigée;
\niv{X}, un contrôle exact fini; \niv{L}, un énoncé dont la portée
mathématique correspond à une formalisation Lean compilée;
\niv{Lp}, une formalisation seulement partielle. Une vérification
d'instances ne prouve pas des quantificateurs universels. Les
jalons de validation du laboratoire ne sont pas un nombre
d'affirmations formalisées. Le supplément PDF contient notamment
les preuves de l'instance de degré six et le catalogue des énoncés
historiques. Les autres preuves analytiques locales, en particulier
celles de C1, sont jointes dans l'archive de notes techniques.
Nous appelons leur ensemble le dossier technique.
"""
TOOLS = r"""
\section{Outils causaux généraux}\label{sec:outils}
\begin{proposition}[Contraction et stabilité]\label{prop:composition}
\niv{A, L} Soient deux machines sur les mêmes alphabets finis
$\Lab,\Act,\Obs$ et le même ensemble aligné d'états $\Sta$.
Si toutes les lignes d'encodeur sont à TV au plus
$\alpha$ et les lignes
\emph{jointes} observation--état suivant à TV au plus $\beta$,
alors pour toute préparation et politique comportementale communes,
\begin{equation}\label{eq:stability}
\TV(P_{\rho,\pi}^{E,Q},P_{\rho,\pi}^{\widetilde E,\widetilde Q})
\le\alpha+T\beta.
\end{equation}
La borne analytique plus fine
$1-(1-\eta)\prod_t(1-\epsilon_t)$ s'obtient
avec des erreurs locales $\eta,\epsilon_t$;
aucune portée Lean générale n'est annoncée
pour cette variante multiplicative.
\end{proposition}
\begin{proof}[Argument]
Couplons les états initiaux sous un même label, puis, tant que
les deux histoires coïncident, appliquons le même choix d'action
et couplons les paires $(o_t,s_t)$. La probabilité d'un premier
désaccord est bornée par la somme indiquée, ou par le produit
si l'on garde les probabilités de survie. La marginalisation
des états contracte la TV. Le supplément détaille le traitement
des histoires de poids nul et la portée Lean.
\end{proof}

Une politique à graine privée initiale est représentée par une
variable $U$ indépendante de la préparation et de la machine,
et une table contingente mesurable $(U,h_{t-1})\mapsto a_t$.
La \emph{même} graine est utilisée pour comparer la source et la
machine. Les bornes conditionnelles, intégrées sur $U$, valent pour
les lois marginales de transcript. Elles n'affirment pas une
construction de la mesure complète sur graine et trajectoires,
ni une représentation générale d'une mémoire privée mise à jour.
C'est la portée de la formalisation disponible.

\begin{proposition}[Conditionnement]\label{prop:cond}
\niv{A} Si $\TV(P,Q)\le\delta$ et $P(F),Q(F)>0$, alors
$\TV(P(\cdot\mid F),Q(\cdot\mid F))
\le\delta/\max\{P(F),Q(F)\}$.
\end{proposition}
\begin{proof}[Argument]
Supposons $b=Q(F)\ge a=P(F)$. Le recouvrement de $P$ et $Q$
sur $F$ est au moins $b-\delta$, car celui sur $F^c$ est
au plus $1-b$. De plus,
$\min\{P(x)/a,Q(x)/b\}\ge\min\{P(x),Q(x)\}/b$
pour $x\in F$. Ainsi le recouvrement conditionnel est
au moins $1-\delta/b$. Le cas $a\ge b$ est symétrique.
\end{proof}
"""
C1 = r"""
\section{Contrat C1 : préparation fixée}\label{sec:C1}
La cible est la loi diagonale $\Delta_p^{(T)}$ et le simulateur
est une chaîne cachée à $m$ états: sa loi initiale
$\mu_0$ est libre, puis les noyaux joints
$K_t(o,s'\mid s)$ peuvent dépendre du temps.
La mémoire latente fixe est une sous-classe distincte,
de lois $\sum_{j=1}^{m}\omega_j\prod_{t=1}^{T}p_{j,t}(o_t)$,
où l'état $j$ est tiré une fois et n'évolue plus.
La loi émise par l'une ou l'autre classe est notée
$\mu$, choisie pour le $p$ fixé. L'identité de
recouvrement
\begin{equation}\label{eq:c1-overlap}
\TV(\mu,\Delta_p^{(T)})
=1-\sum_i\min\{\mu(i,\ldots,i),p_i\}
\end{equation}
suit immédiatement de
$\TV(P,Q)=1-\sum_x\min\{P(x),Q(x)\}$.
L'optimisation sur les HMM admissibles intervient après cette
identité; elle ne donne pas accès, à l'émission, au label caché.

\begin{proposition}[Bit uniforme]\label{prop:bit}
\niv{A} Pour le bit uniforme et une machine sans mémoire
($m=1$), $T\ge2$, l'erreur minimale réelle est
$\frac12-(1-2^{-1/T})^T$; elle vaut $\sqrt2-1$ à $T=2$.
L'infimum rationnel égale l'infimum réel, mais n'est pas atteint
lorsque les probabilités optimales sont irrationnelles.
\end{proposition}
\begin{proof}[Argument]
Le recouvrement \eqref{eq:c1-overlap} dépend des deux masses
diagonales. L'égalisation des probabilités de sortie par tour
réduit l'optimum à une variable. Le plafond de masse diagonale
$1/2$ est saturé à $2(1-t)^T=1$; sa substitution donne la formule.
Le dossier technique traite les bords et l'atteinte.
\end{proof}

\begin{theoreme}[Un label de plus que d'états]\label{thm:mplus1}
\niv{A} Supposons $n=m+1$, cible uniforme, $T\ge2$ et noyaux
joints dépendant du temps. Écrivons $N=T-1=mk+s$ avec
$0\le s<m$, et posons $r_j=k+1$ pour $s$ indices,
$r_j=k$ pour les autres, $\ell=\min(m,N)$.
Il existe un unique $\lambda\in(0,1)$ et des
$t_j\in(0,1)$ pour $r_j>0$ tels que
\begin{align}
\lambda t_j^{r_j+1}+t_j&=1,&
\lambda+\sum_{j:r_j>0}t_j^{-r_j}&=1+\ell .
\label{eq:oms}
\end{align}
L'erreur optimale est
\begin{equation}\label{eq:oms-value}
\mathcal E=
\frac1{m+1}
-\frac{\lambda}{m+1}\prod_{j:r_j>0}(1-t_j)^{r_j}.
\end{equation}
Lorsque $T=mk+1$, cette formule se ramène à une équation
scalaire. La mémoire mise à jour bat strictement la mémoire
latente fixe dans cette famille exactement si $m\ge2$ et
$T\ge3$.
\end{theoreme}
\begin{proof}[Argument]
La réduction à des nombres de transitions par état et un
échange discret équilibrent les $N$ transitions en comptes
$r_j$. Les conditions stationnaires intérieures donnent
\eqref{eq:oms}; leur monotonie garantit l'unicité.
La substitution dans l'objectif donne
\eqref{eq:oms-value}. L'analyse des bords et la comparaison
avec l'état fixe figurent dans le dossier technique.
\end{proof}

Plusieurs résultats complètent cette famille. Pour $n=3$, $T=3$,
une chaîne cachée à deux états a une erreur optimale
$(13\sqrt{13}-41)/18$; la preuve analytique identifie aussi
la non-atteinte par une machine entièrement rationnelle. Cette
valeur concerne C1 et ne calcule pas l'erreur robuste sur la
même taille. À partitions fixées, le coût diagonal possède
un programme convexe avec un dual exact de type entropique;
l'optimisation uniforme se ramène ensuite à une minimisation
finie sur des histogrammes de partitions. Ces deux étapes
sont requises: le seul dual local ne choisit pas globalement
la meilleure partition.

Pour une préparation non uniforme $p$ triée, il existe un
optimum qui remplit un préfixe des plafonds les plus grands,
puis au plus un plafond partiel. Si $p$ majorise $p'$,
l'erreur optimale vérifie
$\mathcal E(p)\le\mathcal E(p')$.
Il s'agit d'une existence de forme optimale, sans
unicité générale. Pour le problème de capacité, fixons
$K,m,N\ge1$, avec $K=mq_c+r_c$ labels utiles,
$0\le r_c<m$, $m$ états et $N$ coupures.
Le coût $C_{\rm dyn}$ est la masse initiale totale
minimale, non normalisée, d'un transducteur à $m$
états et noyaux normalisés dépendant du temps, qui
donne une masse au moins $1$ à chacun des $K$ mots
constants de $N+1$ tours. Le coût $C_{\rm stat}$
pose le même problème avec un état latent fixe,
soit un mélange d'au plus $m$ lois produits; il vaut
\[
C_{\rm stat}=(m-r_c)q_c^{N+1}
+r_c(q_c+1)^{N+1}.
\]
Avec la convention $0\log0=0$, posons
\[
S_c=(m-r_c)q_c\log q_c+r_c(q_c+1)\log(q_c+1),
\qquad A=K\exp(NS_c/K).
\]
La capacité dynamique satisfait
$A\le C_{\rm dyn}\le 2A/(e\log2)$ et, à $K,m$ fixés,
$C_{\rm dyn}/A=1+O(1/N)$. Lorsque $K>m$ et $m\nmid K$,
le rapport $C_{\rm stat}/C_{\rm dyn}$ croît
exponentiellement avec l'horizon de capacité.
Ici $C_{\rm dyn}$, $C_{\rm stat}$ et $A$ sont des coûts
de masse initiale non normalisée, pas des probabilités
physiques. Un tel écart de coût ne signifie pas une séparation
uniforme en TV. Ces résultats sont analytiques;
leurs modèles de capacité et de préparation sont
précisés dans le dossier technique.
"""
C2 = r"""
\section{Contrat C2 : identité robuste exacte}\label{sec:C2}
Un calendrier assigne à chaque label un mot
$c=(c_1,\ldots,c_T)\in[m]^T$; ses multiplicités forment un
tenseur entier $A\in\N^{[m]^T}$ de masse $n$. Pour
$x_t\in\R_{\ge0}^m$ et $\sum_jx_t(j)^T=1$, posons
\begin{equation}\label{eq:norm}
\nT{A}=\max_{x_1,\ldots,x_T}
\sum_{c\in[m]^T}A_c\prod_{t=1}^T x_t(c_t),\qquad
M(n,m,T)=\min_{\substack{A\in\N^{[m]^T}\\\sum_cA_c=n}}\nT{A}.
\end{equation}
Le minimum existe puisque l'ensemble des calendriers entiers de
masse $n$ est fini. Dans le cas divisible $n=mq$, tester les vecteurs
constants $x_t(j)=m^{-1/T}$ dans \eqref{eq:norm} donne
$\nT{A}\ge n/m=q$ pour chaque calendrier. Le calendrier diagonal
qui porte $q$ unités sur chaque cellule $(j,\ldots,j)$ a norme $q$
par l'inégalité de Hölder; ainsi $M(n,m,T)=q$.

\begin{theoreme}[Identité robuste]\label{thm:identite}
\niv{A, L} Pour $n,m\ge1$, $T\ge2$ et une action neutre
qui relit le label, la valeur de \eqref{eq:contract-c2} est
\begin{equation}\label{eq:identity}
\varepsilon^\star(n,m,T)=1-M(n,m,T)^{-T}.
\end{equation}
L'infimum est atteint dans le modèle réel par une machine
commune à toutes préparations et politiques. La formule ne
requiert pas $0<r<m$.
\end{theoreme}
\begin{proof}[Argument]
La minoration de l'erreur prend l'action neutre et une
préparation ponctuelle, puis optimise la probabilité de
maintenir le label correct à chaque tour. Cette probabilité
fait apparaître la norme \eqref{eq:norm}. Pour l'autre sens,
un calendrier minimisant sert à construire un encodeur et
des noyaux de proposition de labels, le nouvel état portant
la coordonnée de calendrier du tour suivant. On obtient,
pour chaque label, la masse de succès nécessaire à la
borne de TV. Cette réduction domine les \emph{masses
diagonales de succès}; elle ne prétend pas identifier
toutes les lois de transcript de la machine et du
calendrier. La convexité pour les préparations mélangées
et l'induction sur les histoires adaptatives concluent.
La preuve formelle et le raccord aux vrais extrema TV
figurent au supplément.
\end{proof}

\begin{proposition}[Budget, graine et approximation]
\label{prop:robustesse}
\niv{A, L} Autoriser tous les budgets $k\le m$ donne la
même valeur qu'autoriser exactement $m$ états, par
remplissage d'états inaccessibles. L'égalité
\eqref{eq:identity} reste valable pour les lois
\emph{intégrées} sous toute table contingente mesurable
pilotée par une graine privée initiale indépendante.
Enfin, les machines rationnelles à lignes exactement
normalisées et zéros préservés approchent l'infimum réel;
cela n'affirme pas l'atteinte rationnelle en général.
\end{proposition}
\begin{proof}[Argument]
Le remplissage ne modifie aucune histoire atteignable.
Conditionnellement à la graine indépendante, les bornes
du théorème valent pour une table déterministe; leur
intégration puis la contraction de TV donnent la même
borne marginale. Pour l'approximation, les simplexes
finis admettent des points rationnels denses en
respectant un support fixé; l'inégalité
\eqref{eq:stability} rend l'approximation uniforme en
$\rho,\pi$. Le supplément précise les conditions de
mesurabilité et la convention de graine commune au
couplage.
\end{proof}

\begin{proposition}[Mémoire statique et petit déficit]
\label{prop:static}
\niv{A} Si l'état n'est jamais modifié après l'encodage,
le succès robuste optimal vaut $\ceil{n/m}^{-T}$.
Pour la machine dynamique, si $n>m$ et
$D=T(n-m)<n$, une formule analytique donne
\begin{equation}\label{eq:path}
\sigma^\star=1-\varepsilon^\star
=\sigma_L=\frac1{4\cos^2(\pi/(L+2))},
\qquad L=\ceil{\frac{n}{n-D}}.
\end{equation}
Pour une tolérance $0\le\epsilon<3/4$, en posant
$K=\max\{a\ge1:\sigma_a\ge1-\epsilon\}$, la mémoire
minimale est
\begin{equation}\label{eq:min-memory}
m_{\min}=
\ceil{\frac{(T-1)n+\ceil{n/K}}{T}}.
\end{equation}
Ces formules analytiques ne sont pas annoncées ici comme
un théorème Lean complet.
\end{proposition}
\begin{proof}[Argument]
Un état statique porte un bloc de labels de taille au
moins $\ceil{n/m}$; une partition équilibrée atteint la
borne. Dans le régime $D<n$, le calendrier dynamique
optimal se décompose en chemins dont les tailles sont
équilibrées. La valeur spectrale du chemin donne
\eqref{eq:path}; inverser son seuil en $L$ donne
\eqref{eq:min-memory}. Le supplément fournit la preuve
de l'optimalité parmi tous les calendriers admissibles
et la réalisation des chemins.
\end{proof}
"""
RELAX = r"""
\section{Relaxation à marges entières}\label{sec:relaxation}
Supposons $n=mq+r$, $m,T\ge2$, $q\ge1$ et $0<r<m$.
La relaxation permet des cellules réelles non négatives
mais conserve des marges \emph{entières} en chaque mode.
Les marges minimisantes ont $r$ indices hauts
de marge $q+1$ et $m-r$ indices bas de marge $q$.
Pour une cellule $c$, sa couche est le nombre de
coordonnées hautes. Définissons
\begin{equation}\label{eq:gh-data}
k=\floor{\frac{Tr(q+1)}{n}},\qquad
b=Tr(q+1)-nk,\qquad a=n-b,
\qquad \ell=m-r.
\end{equation}
Les entiers vérifient $0\le k<T$ et $0\le b<n$.

\begin{theoreme}[Valeur et tous les minimiseurs]
\label{thm:relaxation}
\niv{A, L} Le minimum relaxé est
\begin{equation}\label{eq:lambda}
\lambda_q=
\max_{z>0}\frac{az^k+bz^{k+1}}{\ell+rz^T}.
\end{equation}
Tous les minimiseurs ont des marges $q$ ou $q+1$,
un support dans les seules couches $k$ et $k+1$,
et des masses totales $a$ et $b$ sur ces couches.
Les quatre degrés constants par indice et par couche
sont précisément
\[
\begin{array}{c|cc}
 &\text{couche }k&\text{couche }k+1\\
\text{indice bas}&
\dfrac{(T-k)a}{T\ell}&
\dfrac{(T-k-1)b}{T\ell}\\[1ex]
\text{indice haut}&
\dfrac{ka}{Tr}&
\dfrac{(k+1)b}{Tr}
\end{array}
\]
après le choix des ensembles d'indices hauts dans chaque mode.
Réciproquement, un tenseur non négatif satisfaisant
ces conditions est minimisant, avec les conventions
de bord détaillées au supplément. Aucune symétrie
ou connexité n'est supposée chez les concurrents.
\end{theoreme}
\begin{proof}[Argument]
Une comparaison des marges entières équilibre
celles-ci à $q,q+1$. L'inégalité spectrale
à marges prescrites se réduit au rapport des poids
hauts et bas, $z$, et donne \eqref{eq:lambda}.
L'égalité impose que seules les deux couches autour
de la moyenne $Tr(q+1)/n$ portent de la masse;
un déplacement entre couches plus éloignées
améliorerait strictement l'objectif. Les équations
de marge et les égalités spectrales déterminent les degrés de chaque couche.
Le supplément détaille les égalités, y compris $b=0$.
\end{proof}

\begin{theoreme}[Atteinte entière exacte]
\label{thm:atteinte}
\niv{A, L} Sur tout le domaine $m,T\ge2$, $q\ge1$,
$0<r<m$, on a
\begin{equation}\label{eq:integer-iff}
M(n,m,T)=\lambda_q
\quad\Longleftrightarrow\quad
Tr\mid ka\quad\text{et}\quad
T(m-r)\mid(T-k)a.
\end{equation}
Si l'une des divisibilités échoue, $M>\lambda_q$.
Le critère et la réalisation entière couvrent
\emph{tous} les tenseurs entiers, sans condition de
marges équilibrées ou de support déjà imposée.
\end{theoreme}
\begin{proof}[Argument]
Toute égalité oblige le tenseur entier à appartenir
à la face du théorème~\ref{thm:relaxation}. En comptant
les degrés entiers des deux couches sur les indices
hauts et bas, on obtient les divisibilités.
Réciproquement, elles permettent de réaliser
les degrés prescrits par un tenseur entier de
support admissible; celui-ci appartient à la face.
La caractérisation et la réalisation sont
compilées en Lean. Une ancienne construction
cyclique fournit des témoins historiques, mais
n'est pas identifiée à la construction de
cette formalisation.
\end{proof}

Le cas matriciel $T=2$ possède aussi une description
spectrale et des critères de blocs équitables. Il est
relié aux méthodes de marges et de transport
\cite{gale,courtois}; les paramètres et l'antécédent
couvrant de cette sous-famille sont donnés au
supplément. À deux états, les valeurs robustes
sont déterminées analytiquement pour tous les
$n$ à trois et quatre tours. Pour $n=2q$,
elles valent $q^{-3}$ et $q^{-4}$,
respectivement. À trois tours et $n=2q+1$,
un calendrier optimal a les coins nuls et
des cellules de couches intermédiaires
équilibrées, avec racine positive admissible
unique. À quatre tours et $n=2q+1$, les
calendriers optimaux sont classés à
symétries près; au point $n=3$,
le succès vaut $(9-\sqrt{17})/32$.
Cette classification des calendriers
n'est pas une classification de tous
les noyaux réalisateurs. Les formules
de racines et les cas de bord figurent
au supplément; aucune formalisation
complète de la famille à quatre tours
n'est revendiquée ici.

La formule \eqref{eq:lambda} concerne la norme
multilinéaire $\ell_T$, pas un rayon spectral
de tenseur symétrisé. Lorsque \eqref{eq:integer-iff}
échoue, elle ne donne pas à elle seule la taille
de l'écart $M-\lambda_q$. Les recherches exactes
sur des grilles finies ne changent pas cette
distinction.
"""
C3 = r"""
\section{Contrat C3 : correction asymptotique par classes}
\label{sec:C3}
Fixons $m,T\ge2$ et $0<r<m$, puis faisons tendre
$q\to\infty$ dans $n=mq+r$. Posons
\[
\begin{aligned}
p&=\frac rm,& k&=\floor{Tp},&
\beta&=Tp-k,\\
g&=Tp(1-p),&
V&=T^2p(1-p)-\beta(1-\beta)>0,&
c&=\frac gV.
\end{aligned}
\]
Le $k$ de cette section coïncide avec celui de
\eqref{eq:gh-data} pour $q$ assez grand.
Nous appelons IG le problème de l'écart d'intégralité
entre le minimum entier $M_q$ et la relaxation
$\lambda_q$. Les critères CP de faisabilité centrale
exacte et de période des degrés caractérisent les
profils réalisables dans une classe. Une classe CP
admissible contient une graine $q_0\ge2mT$ et un tenseur
central entier; la persistance exige des pentes de
degrés intégrales dans cette classe.

\begin{theoreme}[Structure éventuelle et développement]
\label{thm:structure}
\niv{A, L} Il existe un seuil $Q_0$ dépendant de
$(m,T,r)$ tel que, pour $q\ge Q_0$, tous les
tenseurs entiers minimisants ont des marges $q$ ou
$q+1$ et leur support est dans les couches $k,k+1$.
On a $0\le M_q-\lambda_q=O(q^{-3})$ et
\[
M_q=q+\frac rm+\frac{g^2}{2Vq}+O(q^{-2}),
\qquad q(z_q-1)\longrightarrow c,
\]
où $z_q$ maximise \eqref{eq:lambda}. Aucun seuil
minimal ou uniforme en $T$ n'est affirmé.
\end{theoreme}
\begin{proof}[Argument]
La relaxation donne une borne inférieure et un
témoin entier approchant la face donne une borne
supérieure. Les coûts stricts des marges ou couches
éloignées finissent par dépasser l'écart d'ordre
$q^{-3}$, ce qui force la structure. Une dérivation
de la fonction en \eqref{eq:lambda} au voisinage de
$z=1$ fournit l'expansion affichée. Les estimations
uniformes et les seuils construits sont consignés
au supplément.
\end{proof}

\subsection{Fibre et problème de profil}
Pour définir l'énergie limite, une fibre $B$ est un
tenseur non négatif de masse $m$, de marge $1$ à
chaque indice de chaque mode, et supporté sur les
couches $k,k+1$ avec les masses dictées par $p$ et
$\beta$. Plus précisément, pour chaque mode et chaque
indice bas ou haut, les degrés de couche de $B$
sont les limites des quatre degrés du
théorème~\ref{thm:relaxation} après division par $q$:
\[
\begin{array}{c|cc}
 &\text{couche }k&\text{couche }k+1\\
\text{indice bas}&
\dfrac{m(T-k)(1-\beta)}{T(m-r)}&
\dfrac{m(T-k-1)\beta}{T(m-r)}\\[1ex]
\text{indice haut}&
\dfrac{mk(1-\beta)}{Tr}&
\dfrac{m(k+1)\beta}{Tr}.
\end{array}
\]
Dans l'espace
\[
U=\left\{x=(x_{t,j}):
\sum_{j=1}^{m}x_{t,j}=0\ \text{pour tout }t\right\},
\]
posons la forme positive
\begin{equation}\label{eq:graph}
\operatorname{Graph}_B(x)
=\sum_{e\in[m]^T}B_e
\sum_{1\le u<v\le T}
(x_{u,e_u}-x_{v,e_v})^2
=x^\top L_Bx.
\end{equation}
Un profil de charges $\delta$ a des sommes par mode
nulles. Sur une graine de classe, ses coordonnées
sont les degrés entiers observés dans la couche $k$
moins les degrés GH de cette couche au même $q_0$.
Les profils utilisés ici proviennent ainsi de
\emph{vraies pentes entières} de calendriers dans
une classe, puis d'un centrage; des offsets formels
ayant la même norme ne suffisent pas.

\begin{proposition}[Énergie du laplacien]
\label{prop:energie}
\niv{A, L} Pour $B,\delta$ admissibles, la fonction
\begin{equation}\label{eq:phi}
\Phi(B,\delta)=\sup_{x\in U}
\left[-\frac cT\delta\cdot x
-\frac{m}{2T^2}x^\top L_Bx\right]
\end{equation}
est finie si et seulement si
$\delta\perp\ker(L_B|_U)$. Dans ce cas,
\begin{equation}\label{eq:pinv}
\Phi(B,\delta)=
\frac{c^2}{2m}
\delta^\top(L_B|_U)^\dagger\delta;
\end{equation}
sinon elle vaut $+\infty$.
\end{proposition}
\begin{proof}[Argument]
Une composante linéaire non nulle sur le noyau
rend le supremum infini. Sur l'orthogonal du
noyau, compléter le carré de la forme positive
donne la pseudoinverse et le coefficient
$c^2/(2m)$. Cette dérivation inclut les
supports déconnectés.
\end{proof}

Pour une classe contenant une graine $q_0$, soient
\[
f_L=\left\{\frac{(T-k)a(q_0)}{T(m-r)}\right\},
\qquad
f_H=\left\{\frac{k\,a(q_0)}{Tr}\right\},
\]
les parties fractionnaires des degrés GH de la
couche $k$ à $q_0$. Les profils canoniques ont des
coordonnées dans $\{-f_L,1-f_L\}$ sur les indices
bas et $\{-f_H,1-f_H\}$ sur les indices hauts,
des charges centrées et la norme prescrite
\[
N_0=T\bigl[(m-r)f_L(1-f_L)+r f_H(1-f_H)\bigr].
\]
Les fractions $f_L,f_H$ dépendent de la classe et
les contraintes de réalisabilité conjointe avec
$B$ ne se réduisent pas à cette seule norme.
Une comparaison globale du problème de profil
ramène, dans la classe CP effectivement faisable,
les concurrents aux profils canoniques de même
classe et aux couplages réalisables. L'optimalité
ne découle pas de $N_0$ seule: la famille entière
de profils, les charges, les supports et les
conditions de selle participent au minimum.
Le supplément donne les définitions et la preuve
de cette comparaison.

\begin{theoreme}[Existence globale par classes]
\label{thm:global-classes}
\niv{A, L} Il existe une période suffisante $P>0$,
des données entières et une famille finie de profils
choisies avant la classe, telles que pour chaque
$s<P$ la limite
\[
C_s=\lim_{\substack{q\to\infty\\q\equiv s\pmod P}}
q^3(M_q-\lambda_q)
\]
existe et est finie. La période n'est pas déclarée
minimale et aucune limite sans restriction de
classe n'est déduite.
\end{theoreme}
\begin{proof}[Argument]
La structure éventuelle borne les profils
entiers possibles. Une stabilisation de leurs
congruences sur une période suffisante, suivie
du développement uniforme de la norme, donne
une limite par profil puis le minimum d'une
famille finie. Le supplément expose la
construction de la période et les cas de bord.
\end{proof}

\begin{theoreme}[Limite sur une classe réalisable]
\label{thm:classe}
\niv{A, L dans la portée indiquée} Soit $P>0$
une période \emph{suffisante} et $s<P$ une classe
pour laquelle il existe une vraie graine de
calendrier à $q_0\ge2mT$ avec
$q_0\equiv s\pmod P$ et des pentes intégrales
qui réalisent les profils canoniques admissibles.
Soit $\Delta_s$ la famille finie des charges
centrées obtenues à partir des vrais offsets
de graines admissibles de cette classe, et
$\mathcal K_s(\delta)$ la fibre des $B$ aux
quatre degrés prescrits ci-dessus pour laquelle
une suite entière de récupération est disponible.
Alors
\[
q^3(M_q-\lambda_q)\longrightarrow
C_s=
\min_{\delta\in\Delta_s}
\min_{B\in\mathcal K_s(\delta)}\Phi(B,\delta)
\quad (q\to\infty,\ q\equiv s\pmod P).
\]
Le minimum est atteint. Ces ensembles incluent
les contraintes de support, de charges et de
récupération de la classe; ils ne désignent pas
tous les offsets centrés abstraits. La limite
n'est pas identifiée par cette formule sans
la graine et ses pentes entières.
\end{theoreme}
\begin{proof}[Argument]
On développe la norme sur la face relaxée autour
de $z=1$ et des marges équilibrées. La courbure
sur le bord de la face contrôle les écarts des
degrés entiers aux degrés GH; les termes d'ordre
inférieur s'annulent aux équations de stationnarité
et le premier défaut est quadratique d'ordre
$q^{-3}$. Une sous-suite de minimiseurs entiers
a un profil dans la famille finie $\Delta_s$ et
un couplage limite dans $\mathcal K_s(\delta)$:
la semi-continuité de l'énergie donne la borne
inférieure. Inversement, la graine de classe et
ses pentes \emph{entières} donnent, pour chaque
paire réalisable, une suite de calendriers qui
récupère la valeur de \eqref{eq:phi}. En prenant
le minimum fini, on obtient la borne supérieure
et la limite. Le noyau singulier de $L_B$ est
traité par \eqref{eq:pinv}, et non écarté.
\end{proof}

La correction du succès robuste découle de
\eqref{eq:identity}: dans la même classe,
avec $\sigma_q=M_q^{-T}$,
\[
q^4(1-\sigma_q\lambda_q^T)\to TC_s,
\qquad
q^{T+4}(\lambda_q^{-T}-\sigma_q)\to TC_s.
\]
Ces formules ne changent ni le budget mémoire
ni l'ordre des quantificateurs du jeu.
"""
FRONTIER = r"""
\section{Frontières algébriques et arithmétiques}
\label{sec:frontieres}
\begin{theoreme}[Classe de référence de degré six]
\label{thm:instance}
\niv{A, L} Pour $(m,T,r)=(16,3,10)$, soit
$s$ une classe de la période suffisante $P$
qui contient une vraie graine $q_0$ avec
$q_0\equiv s\pmod P$ et
$q_0\equiv7\pmod{45}$. La constante de la
section~\ref{sec:C3} vaut
\[
C_s=\frac{2025}{524288}E^\ast,\qquad
3<E^\ast<4,\qquad
[\mathbb Q(E^\ast):\mathbb Q]=6.
\]
Le polynôme isolant, le témoin primal et le
certificat dual exacts figurent au supplément.
Il n'est affirmé ni que $45$ est une période
suffisante ou minimale, ni que les classes
incompatibles ont cette même constante.
\end{theoreme}
\begin{proof}[Argument]
La symétrie de la classe réduit le problème
de profil à une branche algébrique explicite.
Un intervalle rationnel isole la racine
physique; l'élimination donne un polynôme
irréductible de degré six. Un couplage primal admissible et la borne
duale certifiée coïncident; une récupération
entière asymptotique dans la classe compatible
transfère cette valeur à $C_s$. Le supplément
présente les certificats et les hypothèses
arithmétiques utilisées.
\end{proof}

\begin{theoreme}[Borne de degré dans les classes IG/CP]
\label{thm:32}
\niv{A} Pour les classes du problème
entier--continu et de profil canonique
qui satisfont les hypothèses de graine et
de pentes de la section~\ref{sec:C3},
la constante optimale et un témoin joint
peuvent être choisis dans une même extension
réelle de degré au plus $32$ sur $\mathbb Q$.
Cette borne concerne ce régime IG/CP fixé,
pas toutes les classes abstraites de minimax
quadratique.
\end{theoreme}
\begin{proof}[Argument]
Les profils admissibles sont finis à
$(m,T,r)$ fixé. La réduction des faces
et des symétries ramène chaque strate
réalisable à un système stationnaire de
rang borné, puis l'élimination et l'analyse
des bords donnent la borne de degré.
Le supplément précise la réduction et
le choix d'une racine admissible commune
à la valeur et au témoin.
\end{proof}

\begin{theoreme}[Trois tours, tous paramètres admissibles]
\label{thm:t3-degree}
\niv{A} Pour tout $m\ge2$, $0<r<m$, à $T=3$
fixé et $q\to\infty$ dans une classe CP à profil
canonique admissible au sens de la
section~\ref{sec:C3},
la valeur optimale et au moins un
témoin joint optimal appartiennent
à un même corps de nombres réel
de degré au plus six.
\end{theoreme}
\begin{proof}[Argument]
La preuve analytique traite quatre
branches, avec $h=3r-m$: $k=0$ ou $2$;
$k=1,h=0$;
$k=1,h>0$ avec $rf_H$ entier;
$k=1,h>0$ avec $rf_H$ non entier.
La réduction des supports et les
équations stationnaires donnent
dans chaque branche une racine de
degré au plus six et un témoin
rationnel dans cette racine.
Les conditions de bord sont
vérifiées dans le supplément.
\end{proof}

Une borne de degré six à \emph{tous
les horizons} reste ouverte. Le catalogue local d'exclusions de supports stricts
demeure partiellement ouvert; ses obligations de
fermeture ne remettent pas en cause la borne
d'existence algébrique à trois tours. Les décomptes
et les strates déclarées restent au supplément. De même, l'échec
d'un critère de divisibilité plus faible
ne réfute pas le critère complet
\eqref{eq:integer-iff}. Des supports
singuliers montrent que la finitude
de l'énergie ne découle pas des
seules marges ou d'une variance
minimale.
"""
APPLICATIONS = r"""
\section{Quatre applications exactes}\label{sec:exemples}
Ces exemples sont des conséquences mathématiques des contrats et
théorèmes précédents. Les calculs finis qui les accompagnent
utilisent des fractions ou des entiers exacts; les quantificateurs
universels proviennent des théorèmes, et non de l'énumération
des instances.

\subsection{Trois labels sous deux états}
Prenons $T=3$, $m=2$, $\Lab=\{0,1,2\}$, les actions
$a\in\{0,1,2\}$ et la réponse idéale
$R(i,a)=i+a\pmod3$. Associons aux labels $0,1,2$
les mots $110,101,011$. Si $f_t(i)$ est la
$t$-ième coordonnée, posons
$B_{t,s}=\{j:f_t(j)=s\}$. L'encodeur est
$E(s\mid i)=\mathbf1_{\{s=f_1(i)\}}$.
Au tour $t$, dans l'état $s$, tirons $j$
uniformément dans $B_{t,s}$, émettons
$j+a\pmod3$ et stockons $f_{t+1}(j)$,
ou $0$ au dernier tour. Avec
$g_t(j)=f_{t+1}(j)$ pour $t<3$,
$g_3(j)=0$, cela donne
\begin{equation}\label{eq:app-machine}
Q_t(y,s'\mid s,a)=
\sum_{j\in B_{t,s}}
\frac{\mathbf1_{\{y=j+a\ (\mathrm{mod}\,3)\}}
\mathbf1_{\{s'=g_t(j)\}}}{|B_{t,s}|}.
\end{equation}
Chaque bloc est non vide, de taille un ou
deux, et les lignes jointes sont
rationnelles et exactement normalisées.
Pour chaque label, la probabilité que
les trois propositions successives
soient correctes est
$\prod_t|B_{t,f_t(i)}|^{-1}=1/4$.
Ce calcul suit les transitions de la
machine même si l'action dépend des
observations déjà émises.

Le tenseur du calendrier a une unité
sur chacune des cellules $110,101,011$.
Dans \eqref{eq:gh-data}, $q=r=1$,
$k=2$, $a=3$, $b=0$; les divisibilités
de \eqref{eq:integer-iff} sont vérifiées.
La formule relaxée donne
\[
M=\lambda=\max_{z>0}
\frac{3z^2}{1+z^3}
=\sqrt[3]{4},\qquad z^3=2.
\]
Le théorème~\ref{thm:identite} donne
un succès robuste de $1/4$ et
l'erreur $3/4$. La machine ci-dessus
atteint cette valeur contre toutes
les préparations et politiques.
Pour une préparation ponctuelle
\emph{et une politique déterministe},
la loi idéale du transcript est une
masse de Dirac, et la TV vaut
exactement $3/4$. Les préparations
mélangées suivent du pont causal.

\subsection{Deux tailles voisines, deux verdicts d'intégralité}
Gardons $m=2$, $T=3$, $r=1$ et écrivons
$n=2q+1$. À $q=4$,
$(n,k,a,b)=(9,1,3,6)$, et
$3\mid3$, $3\mid6$. Un tenseur témoin
a une unité dans chacune des cellules
$100,010,001$, deux unités dans
$110,101,011$, zéro ailleurs:
sa masse est $9$ et les marges sont
$(4,5)$ dans chaque mode. Donc
\[
M(9,2,3)=\lambda_4=
\max_{z>0}\frac{3z+6z^2}{1+z^3}.
\]
À $q=5$,
$(n,k,a,b)=(11,1,4,7)$;
$3\nmid4$ et $3\nmid8$. Le critère
entier, valable pour tous les tenseurs
de masse $11$, donne
$M(11,2,3)>\lambda_5$. Les succès
robustes correspondants sont
$\lambda_4^{-3}$ et
$M(11,2,3)^{-3}<\lambda_5^{-3}$.
Ni la valeur de $M(11,2,3)$ ni la
taille précise de l'écart ne sont
déduites de ce verdict.

\subsection{Dimensionner douze labels à une tolérance de moitié}
Prenons $n=12$, $T=3$ et une erreur
robuste maximale de $1/2$, donc
un succès au moins $1/2$.
À $m=10$, $D=6<n$ et
$L=\ceil{12/(12-6)}=2$;
\eqref{eq:path} donne
$\sigma_2=1/[4\cos^2(\pi/4)]=1/2$.
À $m=9$, $D=9<n$ et $L=4$;
$\sigma_4=1/[4\cos^2(\pi/6)]=1/3$.
Comme $\sigma_3<1/2$, le seuil
de \eqref{eq:min-memory} est $K=2$:
\[
m_{\min}=
\ceil{\frac{2\cdot12+\ceil{12/2}}3}
=10.
\]
Au même budget $m=10$, une mémoire
statique n'obtient que
$\ceil{12/10}^{-3}=1/8$.
Les fractions et plafonds sont
vérifiables exactement. La minimalité
de dix états repose sur la preuve
\emph{analytique} de
\eqref{eq:path}--\eqref{eq:min-memory},
et n'est pas présentée comme une
nouvelle spécialisation Lean.

\subsection{Perturber les noyaux joints en conservant leurs zéros}
Prenons trois labels, deux états,
trois actions et $T=3$. Pour tout
label, l'encodeur de base a la ligne
$(1/2,1/2)$, l'autre la ligne
$(501/1000,499/1000)$:
$\alpha=1/1000$. Les noyaux
n'utilisent que les deux couples
$d_0=(y=0,s'=0)$ et
$d_1=(y=1,s'=1)$. Dans l'état
$s=0$, les probabilités de base
de $d_0$ sont $1/2,1/4,3/4$
selon l'action; dans la machine
perturbée, elles augmentent de
$1/5000$ et celles de $d_1$
diminuent d'autant. La première
ligne $(1/2,1/2)$ devient donc
$(2501/5000,2499/5000)$.
Dans l'état $s=1$, les valeurs
de base de $d_0$ sont
$1/3,2/3,1/2$ et restent inchangées.
Les mêmes tables servent à tous
les tours.

Les lignes sont non négatives et
normalisées sur l'espace des couples
observation--état; les quatre autres
couples restent nuls dans les deux
machines. La plus grande TV de
ligne jointe vaut $\beta=1/5000$.
Par \eqref{eq:stability}, pour toute
préparation et toute politique
adaptative communes,
\begin{equation}\label{eq:app-stability}
\TV(P_{\rho,\pi}^{E,Q},
P_{\rho,\pi}^{\widetilde E,\widetilde Q})
\le\frac1{1000}+3\frac1{5000}
=\frac1{625}.
\end{equation}
Cette borne vaut également après
intégration d'une graine privée
initiale indépendante dans la
portée précisée plus haut.
Ces machines illustrent la
stabilité; elles ne sont pas
supposées minimax.
"""
ENDING = r"""
\section{Méthodes, portée et antériorité}\label{sec:methodes}
Les résultats analytiques établissent les
réductions causales, les égalités spectrales,
les seuils et les limites de classe. Les
contrôles rationnels exacts vérifient les
témoins finis, les normalisations et les
exemples; ils ne remplacent pas une preuve
pour toutes les politiques. Les modules
Lean compilés couvrent les énoncés
signalés \niv{L} dans leur portée exacte.
La compilation d'un pont causal ne
formalise pas automatiquement toute
application analytique qui l'utilise.
Le supplément préserve les énoncés
historiques, les contre-exemples, les
certificats et les obligations ouvertes.

La recherche d'antériorité est ciblée.
Les théorèmes de flux et d'ordre convexe
\cite{gale,courtois} donnent des comparaisons
pour les marges et la majorisation.
Les travaux spectraux
\cite{lu,bsh,cao,zhang} portent sur
des graphes ou hypergraphes et sur
leurs conventions de tenseurs, sans
identifier automatiquement notre
norme multilinéaire. La littérature
des plans \cite{sagnol,gpw,zheng,
rounding,harman} fournit des méthodes
de symétrisation, de $c$-optimalité
pour un profil fixé et d'arrondi;
elle ne démontre pas le minimum
global de profils de la section
\ref{sec:C3}. Les dénombrements
algébriques \cite{nrs,nr,ed,oss}
concernent notamment des systèmes
génériques et des hypothèses
de dimension zéro; le raccord aux
strates dégénérées de notre problème
est une preuve analytique séparée.

Pour C1, \cite{aaronson} couvre
l'antécédent de la valeur du bit
uniforme, tandis que \cite{kubjas}
traite une diagonale à un composant
dans un modèle voisin. \cite{glasser}
éclaire les conventions d'états des
HMM, sans égaler nos budgets.
Les arguments de composition et
d'indiscernabilité sont rapprochés
de \cite{maurer,vaudenay};
la semilinéarité est rapprochée de
\cite{ginsburg}. Ces références
situent des ingrédients précis,
sans prouver le contrat causal
complet. Les sources inaccessibles
restent non vérifiées; nous ne
déduisons aucune priorité du seul
silence des textes consultés.

\section{Discussion et limites}\label{sec:discussion}
Les trois contrats séparent les
ressources et les quantificateurs.
La machine robuste doit conserver
la même mémoire et les mêmes noyaux
lorsque la préparation ou la
politique changent; c'est pourquoi
son coût entier diffère de la
préparation fixée. La réduction
calendaire sert à calculer la valeur,
mais seule l'analyse causale justifie
la performance pour les vrais
transcripts adaptatifs.

L'intégralité des marges est
déterminante. Le critère
\eqref{eq:integer-iff} décide
l'atteinte de la relaxation
pour tout tenseur entier, sans
calcul flottant. Lorsqu'il échoue,
l'énergie laplacienne décrit la
correction seulement sur les
classes ayant une graine et des
pentes entières admissibles.
Elle ne transforme pas
automatiquement un profil centré
en calendrier.

Restent notamment ouverts une
borne de degré six à tous les
horizons, l'identification explicite
des constantes et périodes des
classes globalement existantes avec
les familles historiques de graines
et profils CP, les valeurs entières
de nombreux cas avec écart positif,
et les extensions à d'autres
interfaces ou mémoires. Le résultat de degré
six à $T=3$ couvre déjà tous les
paramètres IG admissibles; le
présenter comme une question
ouverte à cet horizon serait
incorrect. Une recherche bornée
sans borne trouvée ne démontre
aucune impossibilité générale.

\section{Conclusion}
La valeur robuste de la simulation
causale par une machine finie est
une norme multilinéaire de
tenseurs entiers. Sa relaxation
a un critère arithmétique exact
d'atteinte, et son défaut possède
une limite quadratique sur les
classes réalisées par de vrais
calendriers. Les quatre
applications montrent ce que
ces résultats permettent de
calculer sans changer de contrat.
Les conditions de preuve et les
frontières actuelles figurent
dans le supplément technique.
"""
article = "\n".join(
    (PREAMBLE, INTRO, CONTRACTS, TOOLS, C1, C2, RELAX,
     C3, FRONTIER, APPLICATIONS, ENDING)
)
figure_source = FIGURES.read_text(encoding="utf-8")
figures = re.findall(r"\\begin\{figure\}.*?\\end\{figure\}", figure_source, re.S)
assert len(figures) == 4
figure_captions = [
    r"\caption{Interface causale du contrat robuste. La préparation choisit le label caché; l'encodeur le lit une fois. Le testeur choisit l'action à partir du passé et de sa graine privée avant l'application du noyau joint. Seule l'observation $Y_t$ revient au testeur; $S_t$ reste privé et initialise le tour suivant. L'horloge externe et la mémoire du testeur sont distinctes des états facturés au simulateur.}",
    r"\caption{Cas divisible $n=mq$: succès robuste exact $q^{-T}$ pour les deux tailles indiquées et $T=2,\ldots,8$. L'identité $M=q$ vient du test des vecteurs constants et du calendrier diagonal par Hölder. L'ordonnée $-\log_2 s$ sert à lire les fractions exactes; les points sont des conséquences de la formule générale.}",
    r"\caption{Calendrier de trois labels et deux états. Les mots des labels $0,1,2$ sont $110,101,011$: seules ces trois cellules portent une unité et chaque marge vaut $(1,2)$. Les propositions uniformes dans les blocs donnent le succès conditionnel $1/4$; l'optimalité globale découle du critère entier (théorème~\ref{thm:atteinte}) et du pont causal (théorème~\ref{thm:identite}).}",
    r"\caption{Dimensionnement pour $n=12$, $T=3$: succès dynamique $1/3$ à $m=9$ et $1/2$ à $m=10$, contre $1/8$ pour la mémoire statique à $m=10$. Les valeurs proviennent de la formule analytique de petit déficit et de la formule statique; les fractions sont contrôlées exactement.}",
]
clean_figures = []
for figure, caption in zip(figures, figure_captions):
    lines = figure.splitlines()
    hits = [j for j, line in enumerate(lines) if line.startswith(r"\caption{")]
    assert len(hits) == 1
    lines[hits[0]] = caption
    clean_figures.append("\n".join(lines))
figures = clean_figures

# XeTeX's offline cache lacks the legacy LaTeX picture line/circle fonts.
# Replace only their vector strokes by rules and ordinary math arrowheads.
def convert_primitive(match: re.Match[str]) -> str:
    kind, dx, dy, length = match.groups()
    mm = length + "mm"
    if dx == "1":
        stroke = r"\rule{" + mm + r"}{0.35pt}"
        return stroke + (r"\makebox(0,0){$\rightarrow$}" if kind == "vector" else "")
    if dx == "-1":
        stroke = r"\hspace*{-" + mm + r"}\rule{" + mm + r"}{0.35pt}"
        return (r"\hspace*{-" + mm + r"}\makebox(0,0){$\leftarrow$}\rule{" + mm + r"}{0.35pt}"
                if kind == "vector" else stroke)
    if dy == "1":
        stroke = r"\rule{0.35pt}{" + mm + "}"
        return (r"\raisebox{" + mm + r"}{\makebox(0,0){$\uparrow$}}" + stroke
                if kind == "vector" else stroke)
    if dy == "-1":
        stroke = r"\rule[-" + mm + r"]{0.35pt}{" + mm + "}"
        return (r"\raisebox{-" + mm + r"}{\makebox(0,0){$\downarrow$}}" + stroke
                if kind == "vector" else stroke)
    raise ValueError((kind, dx, dy, length))

figures = [
    re.sub(r"\\(vector|line)\((-?[01]),(-?[01])\)\{([0-9.]+)\}",
           convert_primitive, figure).replace(r"\circle*{1.8}",
           r"\rule{1.8mm}{1.8mm}")
    for figure in figures
]
figure_labels = [
    "fig:labreview-causal", "fig:labreview-divisible",
    "fig:labreview-three-label", "fig:labreview-sizing",
]
for figure, label in zip(figures, figure_labels):
    assert "\\label{" + label + "}" in figure
figure_positions = [
    r"\subsection{Préparation fixée, robustesse, limite de classe}",
    r"\section{Relaxation à marges entières}",
    r"Le tenseur du calendrier a une unité",
    r"\subsection{Perturber les noyaux joints en conservant leurs zéros}",
]
for figure, position in zip(figures, figure_positions):
    assert article.count(position) == 1, position
    article = article.replace(position, figure + "\n\n" + position, 1)
# The source introduction cites the labels used by the reviewed replacement
# sections. Its editorial comments and historical count statements are removed.
article = "\n".join(
    line for line in article.splitlines()
    if not line.lstrip().startswith("%")
)
for forbidden in (
    "\\aligner", "à aligner", "FCL-", "G041", "G032",
    "3144", "489", "262", "46 jalons",
    "response.md", "applications.tex", "certificate.json",
):
    if forbidden in article:
        raise SystemExit(f"Unreviewed internal token in article: {forbidden}")
references = REFERENCES.read_text(encoding="utf-8").strip()
output = article.strip() + "\n\n" + references + "\n\\end{document}\n"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(output, encoding="utf-8")
print(OUT)
print(hashlib.sha256(OUT.read_bytes()).hexdigest())
