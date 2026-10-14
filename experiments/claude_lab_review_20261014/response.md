# Avis éditorial et bloc LaTeX pour un article de synthèse sur le laboratoire entier

**Préalable.** Je n'ai lu aucune source primaire et aucun fichier local. Je n'ai rien compilé. Je suis moi-même un assistant fondé sur un modèle de langage : cet avis ne vaut ni validation ni lecture externe. Les seules vérifications ci-dessous sont des calculs à la main faits à partir du résumé fourni. Elles sont signalées comme telles en §3 et doivent être refaites en arithmétique exacte.

---

## 1. Avis d'éditeur

### 1.1 Verdict

Le corpus peut donner un article publiable, à trois conditions :

1. **Changer de centre de gravité.** L'objet central doit être l'identité robuste exacte du contrat C2 (erreur = 1 − M^(−T)), appuyée sur sa relaxation explicite et son asymptotique par classes. L'instance de référence (16,3,10) devient un théorème-illustration de cette asymptotique. Elle ne doit plus être le sujet de l'article.
2. **Séparer les contrats physiquement.** Une section par contrat. Un tableau comparatif sur la plus petite instance (n = 2, m = 1, T = 2) montre que les valeurs diffèrent : √2 − 1 en C1 ; 3/4 en C2 ; 1/2 avec une graine partagée, hors contrat. C'est la meilleure protection contre le transfert par analogie.
3. **Utiliser une grammaire de statuts unique.** Chaque énoncé du corps porte un niveau : preuve analytique, vérification exacte, formalisation compilée ou partielle, résultat connu, contre-exemple. Une phrase en méthodes précise que les contre-lectures assistées par des outils ne sont pas des expertises indépendantes.

### 1.2 Structure proposée

**Article principal (≈ 35–45 pages)**

1. Introduction : question, trois contrats, contributions candidates avec leurs statuts, non-revendication de priorité.
2. Cadre causal commun et définitions de C1, C2, C3 ; ordre des quantificateurs ; niveaux de validation.
3. Outils causaux généraux : max-TV par récurrence, composition, conditionnement, mémoire du distingueur.
4. C1 : bit uniforme (connu), n = m + 1, mémoire mise à jour contre mémoire latente, programme convexe, majorisation.
5. C2 : identité robuste exacte, robustesse (padding, randomisation mesurable, approximation rationnelle), réduction aux calendriers, mémoire statique, petit déficit (D < n), familles m = 2.
6. Relaxation à marges entières : valeur, tous les minimiseurs, critère d'atteinte entière.
7. C3 : structure éventuelle, développement, limite par classe, énergie de type laplacien, instance (16,3,10).
8. Frontières algébriques et arithmétiques : bornes de degré, obstructions dans la classe de référence, strates, contre-exemples.
9. Exemples d'application vérifiables (quatre).
10. Méthodes, provenance, niveaux de validation.
11. Discussion, limites, problèmes ouverts. 12. Conclusion.

**Supplément séparé**

- S1 définitions formelles complètes et équivalence des conventions de TV ;
- S2–S6 preuves détaillées par section ;
- S7 certificats de l'instance de référence (polynôme, intervalle isolant, 2880 triples, marges et stationnarités) ;
- S8 contre-exemples avec certificats rationnels ;
- S9 cartographie des 262 lignes du registre vers les énoncés de l'article (statut, preuve, identifiants formels, axiomes) ;
- S10 audit d'antériorité (15 textes lus par passages, 8 partiels ou inaccessibles) ;
- S11 provenance des outils.

Les 219 identifiants Lean de l'ancien manuscrit et la chronologie partent en S9 et S11.

### 1.3 Connu, candidat, ouvert

| Catégorie | Contenu | Remarque |
|---|---|---|
| **Résultats de base / connus** | Bit uniforme à un état (√2 − 1 à T = 2) ; max-TV atteint par une politique déterministe et calculé par récurrence ; borne de composition ; borne de conditionnement ; relaxation spectrale à T = 2 (antécédent couvrant identifié) ; formule σ_L (application d'un théorème connu) ; équivalence politiques mixtes/comportementales (de type Kuhn, attribution à vérifier) ; pseudo-inverse de Moore–Penrose | Présenter comme lemmes, attribués ou « attribution en cours d'audit ». Ne rien revendiquer. |
| **Contributions candidates (priorité non établie)** | Identité robuste 1 − M^(−T) et sa robustesse (formalisée) ; valeur et caractérisation de tous les minimiseurs de la relaxation (formalisée) ; critère d'atteinte entière (analytique, formalisation partielle) ; structure éventuelle, développement et limite par classe avec énergie (formalisés dans la portée déclarée) ; degré exactement 6 dans l'instance de référence (analytique + formalisé dans sa portée) ; borne de degré 32 (analytique seulement) ; résultats C1 (n = m + 1, programme convexe, majorisation) ; familles m = 2, T = 3 et T = 4 ; strates (analytique + vérifications exactes) | Formulation : « nous établissons », jamais « nous sommes les premiers ». |
| **Ouvert** | Degré ≤ 6 universel et corps minimal universel ; signatures entières de hauteur/Presburger et NP53.2–6 en Lean ; 136 supports et 450 obligations ; représentation formelle générale des mémoires privées mises à jour ; mesure complète sur Ω × trajectoires ; période minimale ; constantes des classes incompatibles ; exigences pondérées ; variantes mémoire/interface/horizon ; identification de D/P aux témoins historiques | Section « Problèmes ouverts » explicite. |

### 1.4 Risques scientifiques concrets

1. **Confusion de contrats** : risque principal. Exemple type : citer √2 − 1 comme valeur robuste. Autre exemple : intervertir q → ∞ et T.
2. **Sur-revendication**. La relaxation à T = 2 a un antécédent couvrant. σ_L est une application d'un théorème connu. La borne de degré « max_a 2^a C(k,a) » est très proche, par sa forme, de bornes de degré algébrique d'optimisation polynomiale (Nie–Ranestad–Sturmfels). Elle ne doit pas être présentée comme neuve avant audit.
3. **Écart de spécification Lean.** Une formalisation compilée garantit l'énoncé formel, pas son adéquation à l'énoncé informel. Il faut un tableau énoncé informel ↔ énoncé formel, la liste des axiomes et la version de l'outil. Deux points précis :
   - l'assemblage de composants compilés n'est pas un théorème compilé (cf. exemple A) ;
   - l'univers fixé des espaces de graines est une limitation à mentionner.
4. **Statuts hétérogènes ou périmés dans le registre.**
   - FCL-062 indique « succès robuste général encore ouvert » en Lean, alors que l'identité robuste a été compilée depuis.
   - FCL-073 et FCL-075 contiennent un bloc de statuts dupliqué.
   - Plusieurs statuts nomment des modèles ou agents ; ces noms doivent disparaître du corps.
5. **Dépendance aux certificats calculatoires** dans l'instance de référence et les strates. Il faut des scripts reproductibles en arithmétique exacte dans le supplément, et un résumé des certificats dans le corps.
6. **Sigles internes non définis** (GH, IG, CP, PB, SC51, hard1000, A2/S1, NP53, …). Dans le corps, il faut des noms descriptifs. Je n'ai pas inventé leurs développements.
7. **Pseudo-applications.** Les quatre exemples sont des conséquences mathématiques des formules établies, sans donnée empirique. À écrire tel quel.

### 1.5 Ce qu'il faut condenser sans perdre de preuve

- 262 lignes → environ 25 énoncés numérotés dans le corps. Le reste est cité groupé (« résultats de strate », « contre-exemples ») avec renvoi au supplément.
- Les preuves longues (strates, certificat de degré 6, récupération entière, robustesse mesurable) passent en supplément. Le corps garde une esquisse d'une demi-page par théorème central.
- Chronologie, numéros de session, identifiants de fichiers, noms d'outils : en S9 et S11 seulement.
- Il ne faut **rien rétracter**. Il faut distinguer les niveaux. Les contre-exemples restent dans le corps : ils délimitent les critères plus faibles.

### 1.6 Titre, résumé, mots-clés

**Titre (FR)** : *Mémoire finie et simulation robuste d'une source à labels : valeurs exactes, asymptotique par classes et frontières algébriques*

**Title (EN)** : *Finite memory and robust simulation of a label source: exact values, class-wise asymptotics and algebraic boundaries*

**Résumé** et **Abstract** : voir le bloc LaTeX ci-dessous.

**Mots-clés** : mémoire finie ; variation totale ; simulation robuste ; politiques adaptatives ; norme multilinéaire de tenseurs ; hypergraphes ; asymptotique arithmétique ; degré algébrique ; laplacien pondéré ; formalisation en Lean.

**Keywords** : finite memory; total variation; robust simulation; adaptive policies; multilinear tensor norm; hypergraphs; arithmetic asymptotics; algebraic degree; weighted Laplacian; Lean formalisation.

---

## 2. Bloc LaTeX (français, à adapter)

```latex
%======================================================================
% BLOC À ADAPTER — VERSION ANONYMISÉE POUR RELECTURE
% Les commentaires « % reg: » servent uniquement à l'alignement interne
% avec le registre ; LES SUPPRIMER avant toute transmission des sources.
% Paquets supposés : amsmath, amssymb, amsthm, mathtools, booktabs,
% babel (french), encodage UTF-8.
%======================================================================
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
\newcommand{\Q}{\mathbb{Q}}
\newcommand{\ceil}[1]{\left\lceil #1\right\rceil}
\newcommand{\floor}[1]{\left\lfloor #1\right\rfloor}
\newcommand{\nT}[1]{\lVert #1\rVert_{T}}
\newcommand{\Ima}{\operatorname{Im}}
\newcommand{\aligner}[1]{\textup{\textsf{[à aligner : #1]}}}
\newcommand{\niv}[1]{\textup{\textsf{[#1]}}}
\newcommand{\Iref}{\mathfrak{I}}

\title{Mémoire finie et simulation robuste d'une source à labels :\\
valeurs exactes, asymptotique par classes et frontières algébriques}
\author{Version anonymisée pour relecture}
\date{}

\begin{abstract}
Nous étudions la simulation, par une machine à mémoire finie, d'une source
idéale qui détient un label parmi $n$ et le restitue à la demande pendant
$T$ tours face à un interlocuteur adaptatif. Trois contrats sont distingués
et ne sont jamais confondus : (i) l'approximation en variation totale d'une
loi diagonale sous préparation fixée ; (ii) un contrat robuste où une même
machine à $m$ états, lisant le label une seule fois, doit servir toutes les
préparations et toutes les politiques adaptatives ; (iii) le régime
asymptotique où $m$, $T$ et le reste $r$ de $n$ modulo $m$ sont fixés et le
quotient $q$ tend vers l'infini. Dans le contrat (ii), l'erreur minimax vaut
exactement $1-M^{-T}$, où $M$ est la plus petite norme multilinéaire
$\ell_T$ d'un tenseur entier de masse $n$ ; cette identité est stable par
randomisation mesurable de l'interlocuteur et par approximation rationnelle
des noyaux. La relaxation à marges entières admet une valeur explicite, une
description de tous ses minimiseurs et un critère d'atteinte entière. Dans
le régime (iii), l'écart normalisé $q^3(M-\lambda)$ converge, sur chaque
classe de congruence d'une période suffisante, vers une constante définie
par un problème variationnel quadratique de type laplacien ; pour une
instance de référence, cette constante est algébrique de degré exactement
$6$. Une borne analytique uniforme $32$ sur ce degré est démontrée, et des
contre-exemples délimitent les critères plus faibles. Chaque énoncé porte
son niveau de validation (preuve analytique, vérification exacte,
formalisation compilée en Lean) ; l'antériorité n'a fait l'objet que d'un
audit ciblé et aucune priorité n'est revendiquée.
\end{abstract}

% Abstract (EN) — à placer selon les consignes de la revue
% We study the simulation, by a finite-memory machine, of an ideal source
% that holds one of $n$ labels and reveals it on demand during $T$ rounds
% to an adaptive interlocutor. Three contracts are kept strictly apart:
% (i) total-variation approximation of a diagonal law under a fixed
% preparation; (ii) a robust contract in which a single $m$-state machine,
% reading the label once, must serve every preparation and every adaptive
% policy; (iii) the asymptotic regime where $m$, $T$ and the remainder $r$
% of $n$ modulo $m$ are fixed and the quotient $q$ tends to infinity. In
% contract (ii) the minimax error equals $1-M^{-T}$, where $M$ is the least
% multilinear $\ell_T$ norm of an integer tensor of mass $n$; the identity
% is stable under measurable randomisation of the interlocutor and under
% rational approximation of the kernels. The relaxation with integer
% margins has an explicit value, a description of all minimisers and an
% integer attainability criterion. In regime (iii), $q^3(M-\lambda)$
% converges on each residue class of a sufficient period to a constant
% given by a Laplacian-type quadratic variational problem; for a reference
% instance this constant is algebraic of degree exactly $6$. A uniform
% analytic degree bound $32$ is proved, and counterexamples delimit weaker
% criteria. Each statement carries its validation level (analytic proof,
% exact verification, compiled Lean formalisation); prior art was audited
% in a targeted, non-exhaustive way and no priority is claimed.

%======================================================================
\section{Introduction}
%======================================================================

Une source idéale détient un label $i$ parmi un ensemble fini $\Lab$ de
cardinal $n$ et, à chaque tour, répond à une action par une observation
déterminée par $i$ ; l'action neutre fait simplement relire $i$. On cherche
à imiter cette source par une machine qui ne lit $i$ qu'une fois, puis ne
dispose que d'une mémoire privée de $m$ états, d'une horloge externe et de
tirages aléatoires frais. Combien de mémoire faut-il pour que, face à
\emph{tout} interlocuteur adaptatif, la loi des transcripts produits reste
proche de celle de la source idéale ?

La réponse dépend de manière décisive du contrat retenu : la préparation du
label est-elle fixée ou choisie par l'adversaire, la machine est-elle choisie
avant ou après la politique, une graine aléatoire persistante est-elle
offerte hors budget ? Un objectif de cet article est de rendre ces
distinctions explicites. Nous séparons trois contrats
(section~\ref{sec:contrats}) et montrons sur la plus petite instance que leurs
valeurs diffèrent (remarque~\ref{rem:trois-valeurs}).

\paragraph{Résultats rassemblés.}
\begin{itemize}
\item Dans le contrat robuste, l'erreur minimax est exactement $1-M^{-T}$,
  où $M=M(n,m,T)$ est un minimum de norme multilinéaire sur des tenseurs
  entiers (théorème~\ref{thm:identite}). L'identité est stable par
  padding d'états, par randomisation mesurable de l'interlocuteur et par
  approximation rationnelle (proposition~\ref{prop:robustesse}).
\item La relaxation à cellules réelles et marges entières a une valeur
  explicite $\lambda$, une description de \emph{tous} ses minimiseurs
  (théorème~\ref{thm:relaxation}) et un critère arithmétique d'atteinte
  entière (théorème~\ref{thm:atteinte}).
\item À $(m,T,r)$ fixés, $q^3(M-\lambda)$ converge sur chaque classe d'une
  période suffisante vers une constante $C_s$, minimum d'une énergie
  quadratique de type laplacien (théorème~\ref{thm:classe}) ; pour une
  instance de référence, cette constante est algébrique de degré exactement
  $6$ (théorème~\ref{thm:instance}).
\item Des bornes de degré algébrique, des obstructions arithmétiques
  et des contre-exemples délimitent ce qui est connu
  (section~\ref{sec:frontieres}).
\end{itemize}
Nous rassemblons aussi des résultats sur le contrat à préparation fixée
(section~\ref{sec:C1}) et des outils causaux généraux
(section~\ref{sec:outils}). Plusieurs de ces derniers sont classiques ou
attendus comme tels et sont présentés sans revendication.

\paragraph{Statuts et antériorité.}
Les énoncés sont accompagnés d'un niveau de validation
(section~\ref{sec:niveaux}). La recherche d'antériorité a été ciblée et non
exhaustive (section~\ref{sec:methodes}) : aucune priorité n'est affirmée.
Les preuves détaillées, les certificats et la correspondance complète avec
les énoncés formalisés figurent dans le supplément.

%======================================================================
\section{Cadre causal et trois contrats}\label{sec:contrats}
%======================================================================

\subsection{Interfaces, politiques et transcripts}

Soient $\Act$ et $\Obs$ des ensembles finis d'actions et d'observations et
$T\ge 1$ un horizon. Une histoire de longueur $t$ est
$h_t=(a_1,o_1,\dots,a_t,o_t)$. Une \emph{politique comportementale}
$\pi=(\pi_t)_{t\le T}$ choisit $a_t$ selon $\pi_t(\cdot\mid h_{t-1})$ ;
elle a un rappel parfait. À chaque tour, l'action précède l'observation.
L'horloge est externe : les noyaux peuvent dépendre de $t$ sans que ce
compteur soit compté dans la mémoire.

\begin{definition}[Machine à $m$ états]\label{def:machine}
Une machine $\mathfrak M=(\Sta,E,Q_1,\dots,Q_T)$ comprend un ensemble
d'états $\Sta$ avec $|\Sta|\le m$, un encodeur $E(s\mid i)$ et des noyaux
\emph{joints} $Q_t(o,s'\mid s,a)$ qui tirent conjointement l'observation et
l'état suivant. L'état contient toute la mémoire persistante : aucune copie
du label ou de l'historique, aucune graine persistante n'est disponible hors
de $\Sta$.
\end{definition}

Pour une préparation $\rho$ sur $\Lab$, la loi réelle du transcript est
\[
P_{\mathfrak M,\rho,\pi}(i,h_T)=\rho(i)\sum_{s_0,\dots,s_T}E(s_0\mid i)
\prod_{t=1}^{T}\pi_t(a_t\mid h_{t-1})\,Q_t(o_t,s_t\mid s_{t-1},a_t).
\]
\aligner{convention source : loi jointe du label et du transcript, ou loi
du seul transcript ; les deux suprema sur $\rho$ coïncident, voir
remarque~\ref{rem:conventions}}.

\subsection{Contrat C1 : préparation fixée et loi diagonale}

Une loi $p$ sur $\Lab$ est fixée (ou moyennée). La cible est la loi
diagonale $\Delta_p^{(T)}$ de $(X,\dots,X)$, $X\sim p$. Une machine sans
lecture adaptative émet $o_1,\dots,o_T$ :
\begin{itemize}
\item soit avec une \emph{mémoire mise à jour} (chaîne de Markov cachée à
  $m$ états, noyaux joints dépendant du temps) ;
\item soit avec une \emph{mémoire latente fixe} (l'état, tiré une fois,
  n'est jamais modifié).
\end{itemize}
L'erreur est l'infimum de la distance en variation totale entre la loi
émise et $\Delta_p^{(T)}$ \aligner{définition précise des deux classes et
des actions éventuelles dans le cas du bit uniforme}.

\subsection{Contrat C2 : robustesse}\label{sec:C2def}

On prend $\Obs=\Lab$, une source idéale $R:\Lab\times\Act\to\Obs$ et une
action neutre $a_0\in\Act$ avec $R(i,a_0)=i$. La loi idéale est
\[
P^{\star}_{\rho,\pi}(i,h_T)=\rho(i)\prod_{t=1}^{T}\pi_t(a_t\mid h_{t-1})\,
\mathbf 1\{o_t=R(i,a_t)\}.
\]
L'ordre des quantificateurs est le suivant :
\begin{enumerate}
\item la machine est choisie d'abord ;
\item puis la préparation $\rho$ et la politique adaptative $\pi$, arbitraires.
\end{enumerate}
La valeur est
\[
\varepsilon^{\star}(n,m,T)=\inf_{\mathfrak M:\ |\Sta|\le m}\ \sup_{\rho,\pi}\
\TV\bigl(P_{\mathfrak M,\rho,\pi},P^{\star}_{\rho,\pi}\bigr),\qquad
\sigma^{\star}=1-\varepsilon^{\star}.
\]
Nous appelons $\sigma^{\star}$ le \emph{succès robuste}.

\begin{definition}[Norme multilinéaire]\label{def:norme}
Pour $A\in\R_{\ge0}^{[m]^T}$,
\[
\nT{A}=\max\Bigl\{\sum_{c\in[m]^T}A_c\prod_{j=1}^T x_j(c_j)\ :\
x_j\in\R_{\ge0}^m,\ \textstyle\sum_s x_j(s)^T=1\Bigr\}.
\]
On pose
$M(n,m,T)=\min\{\nT{A}:A\in\N^{[m]^T},\ \sum_cA_c=n\}$.
\end{definition}

\subsection{Contrat C3 : régime asymptotique par classes}

On fixe d'abord $m\ge2$, $T\ge2$ et $0<r<m$. On écrit $n=mq+r$ et l'on fait
tendre $q\to\infty$, éventuellement le long d'une classe de congruence. Les
limites en $m$, en $T$ et en $q$ ne sont jamais interverties. Aucun énoncé du
régime C3 ne porte sur un horizon qui varie avec $q$.

\begin{remarque}[Trois valeurs différentes]\label{rem:trois-valeurs}
Prenons $n=2$, $m=1$, $T=2$.
\begin{itemize}
\item Dans le contrat C1 avec $p$ uniforme, l'erreur minimale à un état est
  $\sqrt2-1$ (résultat connu ; cas $T=2$ de la proposition~\ref{prop:bit}).
\item Dans le contrat C2, $M(2,1,2)=2$ (tenseur $1\times1$ d'entrée $2$),
  donc $\varepsilon^{\star}=1-2^{-2}=3/4$. Directement : l'unique état ne
  porte aucune information, et le succès $\min_i p_1(i)p_2(i)$ est au plus
  $1/4$.
\item Avec une graine commune persistante offerte hors budget (hors
  contrat, proposition~\ref{prop:graine}), le succès devient
  $\min(1,m/n)=1/2$, donc l'erreur $1/2$.
\end{itemize}
Aucune de ces valeurs ne se transfère d'un contrat à l'autre.
\end{remarque}

\begin{remarque}[Conventions]\label{rem:conventions}
Si la TV porte sur la loi jointe du label et du transcript, elle vaut
$\sum_i\rho(i)\,\TV_i$. Si elle porte sur le seul transcript, elle est
majorée par cette somme, par convexité. Dans les deux cas, le supremum sur
$\rho$ est atteint sur les préparations ponctuelles, et la valeur
$\varepsilon^{\star}$ ne dépend pas de la convention. Lorsque la politique
est randomisée par une graine privée, l'erreur est la TV des lois
\emph{intégrées}, et non l'espérance des TV conditionnelles.
\end{remarque}

\subsection{Niveaux de validation}\label{sec:niveaux}
Chaque énoncé porte l'une des marques suivantes :
\begin{itemize}
\item \niv{C} : résultat connu ou application d'un résultat connu ;
\item \niv{A} : preuve analytique rédigée et relue en interne ;
\item \niv{A+X} : en outre, vérifications exactes par programme
  (instances, témoins ou certificats) ;
\item \niv{L} : énoncé formalisé et compilé en Lean dans la portée indiquée ;
\item \niv{Lp} : formalisation partielle, avec portée précisée ;
\item \niv{CE} : contre-exemple certifié.
\end{itemize}
Une vérification exacte sur instances n'est jamais une preuve générale. Une
relecture interne, y compris assistée par des outils, n'est pas une
expertise indépendante.

%======================================================================
\section{Outils causaux généraux}\label{sec:outils}
%======================================================================

Ces énoncés portent sur la distinction de deux systèmes causaux par une
politique ; ils sont indépendants des contrats C1--C3.

\begin{proposition}[Récurrence max-action]\label{prop:maxTV}
\niv{A+X ; résultat de base, attribution en cours d'audit}
% reg: FCL-001
À interface et horizon finis, si l'aléa de la politique est indépendant des
systèmes et si le transcript est complet, le maximum de la TV entre les lois
de transcripts est atteint par une politique déterministe. Il se calcule par
$V_T(h)=\tfrac12|\mu(h)-\nu(h)|$ et
$V_{t}(h)=\max_a\sum_oV_{t+1}(h\,a\,o)$, où $\mu,\nu$ sont les masses
sous-normalisées des observations le long de $h$ \aligner{normalisation
exacte}.
\end{proposition}

\begin{proposition}[Composition]\label{prop:composition}
\niv{A}
% reg: FCL-009
Soit un quotient d'erreurs locales $\epsilon_t\in[0,1]$ et d'erreur
initiale $\eta\in[0,1]$, uniformes en état et action, avec couplage des
observations et des blocs suivants. L'erreur adaptative est alors au plus
$1-(1-\eta)\prod_t(1-\epsilon_t)$.
\end{proposition}

\begin{proposition}[Conditionnement]\label{prop:cond}
\niv{A+X}
% reg: FCL-010
Si $\TV(P,Q)\le\delta$ et $P(E),Q(E)>0$, alors
$\TV(P(\cdot\mid E),Q(\cdot\mid E))\le\delta/\max(P(E),Q(E))$. Une petite
TV non conditionnée n'entraîne donc pas une petite TV après un événement
rare.
\end{proposition}

\begin{proposition}[Mémoire du distingueur]\label{prop:memdist}
\niv{A+X}
% reg: FCL-006
Supposons qu'aucun signal ne précède la première action, que l'horloge soit
publique et que l'enregistreur final soit complet. Pour un contrôleur à $m$
états, actions dans $U$ et observations dans $Y$,
\[
\Delta_m\le\min\bigl(1,\min(m,|U|,|Y|)^{T-1}\Delta_{\mathrm{ol}}\bigr),
\]
où $\Delta_{\mathrm{ol}}$ est l'avantage en boucle ouverte. Le facteur est
atteint dès que $|Y|\ge2$ ; la mémoire ne limite que la sélection des
actions.
\end{proposition}

%======================================================================
\section{Contrat C1 : préparation fixée}\label{sec:C1}
%======================================================================

\begin{proposition}[Bit uniforme]\label{prop:bit}
\niv{C pour la valeur ; A+X pour les compléments}
% reg: FCL-004
Pour le bit uniforme lu pendant $T\ge2$ tours avec un seul état, l'erreur
minimale réelle vaut $\tfrac12-(1-2^{-1/T})^T$, soit $\sqrt2-1$ pour $T=2$.
L'infimum rationnel est le même mais n'est pas atteint. Deux états sont
nécessaires et suffisants pour une erreur nulle.
\end{proposition}

\begin{theoreme}[Famille $n=m+1$]\label{thm:mplus1}
\niv{A}
% reg: FCL-016, FCL-017
Prenons $n=m+1$, $m\ge1$, $T\ge2$, une cible uniforme diagonale et des
noyaux joints dépendant du temps. Le minimum de TV parmi les chaînes cachées
à $m$ états est donné par des comptes équilibrés et une unique équation
scalaire \aligner{équations de la source}. Si $T=mk+1$,
\[
\mathcal E=\frac1{m+1}-\frac{(1-\tau)^T}{1+(m-1)\tau},\qquad
(m+1)\tau^{k+1}-(m-1)\tau-1=0.
\]
La mémoire mise à jour bat strictement toute mémoire latente fixe si et
seulement si $m\ge2$ et $T\ge3$.
\end{theoreme}

\begin{remarque}
Pour $m=1$, on a $T=k+1$ et $2\tau^{T}=1$, d'où
$\mathcal E=\tfrac12-(1-2^{-1/T})^T$. C'est la
proposition~\ref{prop:bit} : les deux énoncés sont cohérents.
\end{remarque}

\begin{proposition}[Autres résultats C1]
\leavevmode
\begin{itemize}
\item \niv{A+X} Pour $n=3$, $T=3$, le minimum parmi les chaînes cachées à
  deux états vaut $(13\sqrt{13}-41)/18$. Il est strictement inférieur à
  l'optimum de la classe de comparaison \aligner{définition}, et l'infimum
  rationnel n'est pas atteint. % reg: FCL-014
\item \niv{A} À partitions fixées, le coût diagonal est un programme
  convexe à dual exact de forme entropique \aligner{formule duale}. Une
  minimisation finie sur histogrammes caractérise l'optimum uniforme pour
  tous $n,m,T$. % reg: FCL-019
\item \niv{A} Pour toute préparation triée $p$, un optimum remplit un
  préfixe des plus gros plafonds puis au plus un plafond partiel. Si $p$
  majorise $p'$, alors $\mathcal E(p)\le\mathcal E(p')$. Il s'agit d'une
  existence, sans unicité. % reg: FCL-026
\item \niv{A} Encadrement des capacités dynamique et statique
  \aligner{définitions de $A$, $C_{\mathrm{dyn}}$, $C_{\mathrm{stat}}$} :
  $A\le C_{\mathrm{dyn}}\le 2A/(e\ln2)$, avec
  $2/(e\ln 2)\approx1{,}0614757$. Croissance exponentielle de
  $C_{\mathrm{stat}}/C_{\mathrm{dyn}}$ si $K>m$ et $m\nmid K$. Un écart de
  coût ne signifie pas un écart de TV constant. % reg: FCL-024
\item \niv{A+X} Pour la source qui révèle $X$ puis émet $X+u\bmod n$, le
  minimax adaptatif égale l'optimum diagonal sans actions, au même budget.
  % reg: FCL-015
\end{itemize}
\end{proposition}

%======================================================================
\section{Contrat C2 : identité robuste exacte}\label{sec:C2}
%======================================================================

\begin{theoreme}[Identité robuste]\label{thm:identite}
\niv{L}
% reg: FCL-073 (statuts G041)
Soient $m\ge1$, $T\ge2$ et $\Lab$ non vide, avec une action neutre. Alors
$\varepsilon^{\star}(n,m,T)=1-M(n,m,T)^{-T}$, et l'infimum est atteint par
une machine commune à toutes les préparations et politiques. Aucune
hypothèse $0<r<m$ n'est requise.
\end{theoreme}

\begin{proposition}[Stabilité de l'identité]\label{prop:robustesse}
\leavevmode
% reg: G042, G043
\begin{enumerate}
\item \niv{L} \emph{Padding.} La valeur sur l'union des budgets $k\le m$
  égale la valeur au budget exact $m$. Le budget $0$ est impossible dès que
  $\Lab\neq\emptyset$.
\item \niv{L} \emph{Stabilité.} Si chaque ligne de l'encodeur est à TV au
  plus $\alpha$ et chaque ligne \emph{jointe} des noyaux à TV au plus
  $\beta$, alors les lois de transcripts sont à TV au plus $\alpha+T\beta$,
  uniformément en $\rho$ et $\pi$.
\item \niv{L} \emph{Approximation rationnelle.} Il existe des approximants
  rationnels exactement normalisés, à zéros préservés, communs à toutes les
  préparations et politiques. L'infimum rationnel de l'erreur et le
  supremum rationnel du succès égalent les valeurs réelles. L'atteinte
  rationnelle n'est pas affirmée en général.
\item \niv{L} \emph{Politiques.} Les politiques comportementales
  correspondent exactement aux mélanges de tables contingentes, dans les
  deux sens, histoires de poids nul comprises (résultat de type Kuhn,
  \aligner{référence}). Toute graine privée sur un espace probabilisé
  quelconque, avec décisions mesurables, se ramène à un mélange fini de
  tables. Les suprema sur tous les espaces de graines d'un univers fixé
  coïncident avec les objectifs comportementaux.
\item \niv{A, non formalisé} Restent hors de la formalisation : une mesure
  complète sur l'espace produit graine $\times$ trajectoires, et la
  représentation générale des mémoires privées mises à jour.
\end{enumerate}
\end{proposition}

\begin{proposition}[Réduction aux calendriers]\label{prop:calendrier}
\niv{A}
% reg: FCL-031, FCL-037
Un encodeur et des noyaux communs se réduisent exactement à $T$ partitions
de $\Lab$ en au plus $m$ blocs. Le succès conditionnel d'un label est un
produit de $T$ probabilités de bloc. Le calendrier est un multihypergraphe
$T$-parti, $T$-uniforme. À exigences positives $d_e$, la valeur optimale
s'exprime par $\Lambda(H,d)^{-T}$ avec
$\Lambda=\max T\sum_ed_e^{1/T}\prod_{v\in e}x_v$ sous
$\sum_vx_v^T=1$.
\end{proposition}

\begin{proposition}[Mémoire statique]\label{prop:statique}
\niv{A}
% reg: FCL-033
Si l'état n'est jamais modifié après l'encodage, le succès robuste optimal
vaut $\ceil{n/m}^{-T}$. La mémoire dynamique le bat strictement si et
seulement si $T\ge2$, $n>m$ et $m\nmid n$. En particulier
$M(n,m,T)=n/m$ si $m\mid n$, et $M=1$ si $n\le m$.
\end{proposition}

\begin{proposition}[Graine commune, hors contrat]\label{prop:graine}
\niv{A}
% reg: FCL-036
Avec une graine persistante extérieure, indépendante de la préparation,
accessible à l'encodeur et aux noyaux et non comptée dans $m$, le succès
robuste optimal vaut $\min(1,m/n)$ pour tout $T$. Si la préparation est
choisie après la révélation de la graine, on retrouve le succès privé. Ce
cadre est une autre classe de ressources.
\end{proposition}

\begin{theoreme}[Petit déficit]\label{thm:petitdeficit}
\niv{C : application d'un théorème connu ; témoins rationnels vérifiés}
% reg: FCL-053, FCL-054
Soient $T\ge2$, $n>m$ et $D=T(n-m)$.
\begin{enumerate}
\item Si $D<n$, alors $\sigma^{\star}=\sigma_L:=\bigl(4\cos^2\tfrac{\pi}{L+2}\bigr)^{-1}$
  avec $L=\ceil{n/(n-D)}$. Un calendrier de chemins de tailles équilibrées,
  colorié en $T$ tours, l'atteint avec exactement $m$ blocs par tour.
  \aligner{théorème connu invoqué}
\item \niv{A} Le succès $\sigma^{\star}$ est $>$, $=$ ou $<1/4$ selon que
  $D<n$, $D=n$ ou $D>n$.
\item \niv{A} Pour une tolérance $\epsilon<3/4$, posons
  $K=\max\{a\ge1:\sigma_a\ge1-\epsilon\}$. La mémoire minimale vaut
  $\ceil{((T-1)n+\ceil{n/K})/T}$. Pour $\epsilon=3/4$, elle vaut
  $\ceil{(T-1)n/T}$.
\end{enumerate}
\end{theoreme}

On a $\sigma_2=\tfrac12$, $\sigma_3=\tfrac{3-\sqrt5}2$, $\sigma_4=\tfrac13$,
et $\sigma_L\downarrow\tfrac14$.

\begin{theoreme}[Deux états]\label{thm:m2}
% reg: FCL-059, FCL-068
\leavevmode
\begin{enumerate}
\item \niv{A+X} Pour $m=2$, $T=3$, le succès robuste est déterminé pour tout
  $n$. Si $n=2q$, il vaut $q^{-3}$. Si $n=2q+1\ge3$, il est donné par une
  racine admissible unique \aligner{équations de la source}, et le
  calendrier optimal est unique à symétries près.
\item \niv{A} Pour $m=2$, $T=4$ et $n=2q+1$ avec $q\ge2$, posons
  $h=q-1$ et $N(y)=h+2y-hy^4$. Soit $y$ l'unique racine admissible de
  $N(y)^4(h+y)=y^8(h+2y+y^5)$, et $x=N(y)/y^4$. Alors
  \[
  \sigma^{\star}=\frac1{(x+h)(h+y)(h+2y)(x+h+y)}.
  \]
  Pour $n=3$ on a $\sigma^{\star}=(9-\sqrt{17})/32$, et pour $n=2q$,
  $\sigma^{\star}=q^{-4}$. Les calendriers optimaux sont classés, mais pas
  tous les noyaux réalisateurs.
\end{enumerate}
\end{theoreme}

\begin{remarque}
Avec $h=0$, l'équation devient $y^8+2y^4-16=0$, soit $y^4=\sqrt{17}-1$, et
la formule donne $y^4/(4(2+y^4))=(9-\sqrt{17})/32$. La valeur isolée pour
$n=3$ est donc cohérente avec la formule générale.
\end{remarque}

%======================================================================
\section{Relaxation à marges entières}\label{sec:relaxation}
%======================================================================

Soient $n=mq+r$, $q\ge1$, $0<r<m$ et $\ell=m-r$. Dans chaque mode, les
\emph{états hauts} ont marge $q+1$ et les autres marge $q$. La
\emph{couche} d'une cellule $c\in[m]^T$ est le nombre de modes $j$ où
$c_j$ est un état haut.

\begin{theoreme}[Relaxation : cas matriciel]\label{thm:T2}
\niv{C : antécédent couvrant identifié, \aligner{référence}}
% reg: FCL-043
Pour $T=2$, la relaxation spectrale à marges entières donne $M\ge\lambda$,
où $\lambda$ est la racine positive de $z^2-(F-t)z-Dt$ \aligner{paramètres
$g,\ell,D,F,t$}. Il y a égalité entière si et seulement si $\ell\mid gD$.
\end{theoreme}

\begin{theoreme}[Relaxation : valeur et minimiseurs]\label{thm:relaxation}
\niv{L dans la portée $m,T\ge2$, $q\ge1$, $0<r<m$}
% reg: FCL-061
Posons $k=\floor{Tr(q+1)/n}$, $b=Tr(q+1)-nk$ et $a=n-b$. Le minimum de
$\nT{\cdot}$ sur les tenseurs réels non négatifs de masse $n$ à marges
entières vaut
\[
\lambda=\max_{z>0}\frac{a z^k+b z^{k+1}}{\ell+r z^T}.
\]
Le maximiseur est unique et vérifie $z>1$. Tous les minimiseurs ont des
marges $q$ ou $q+1$, un support dans les couches $k$ et $k+1$, de masses
respectives $a$ et $b$, et des degrés constants par couche
\aligner{formule des degrés}. Aucune symétrie, aucun équilibre ni aucune
connexité n'est supposé chez les concurrents. Il s'agit de la norme
$\ell_T$, et non d'un rayon spectral de type $Z$.
\end{theoreme}

L'identité $ka+(k+1)b=Tr(q+1)$ exprime que la masse totale portée par les
états hauts est $T\cdot r(q+1)$.

\begin{theoreme}[Atteinte entière]\label{thm:atteinte}
\niv{A ; Lp : critère et réalisation compilés}
% reg: FCL-062
On a $M=\lambda$ si et seulement si $Tr\mid ka$ et $T\ell\mid(T-k)a$. Une
construction cyclique réalise tous ces cas et donne
$\sigma^{\star}=\lambda^{-T}$. Hors de ces cas, $M>\lambda$, sans formule
générale. Pour $m=2$, le critère équivaut à $T\mid nk(k+1)$.
\end{theoreme}

\begin{exemple}[Contrôle croisé]
Prenons $m=T=2$ et $n=3$, donc $q=r=\ell=1$. On trouve $k=1$, $b=1$,
$a=2$, et $\lambda=\max_z(2z+z^2)/(1+z^2)$. La stationnarité donne
$z^2-z-1=0$, donc $z=\varphi$ et $\lambda=\varphi$. Le critère est
satisfait, donc $M=\varphi$ (norme d'opérateur de
$\bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$) et
$\sigma^{\star}=\varphi^{-2}=\tfrac{3-\sqrt5}2$.

Le théorème~\ref{thm:petitdeficit} donne la même valeur : $D=2<3$, $L=3$,
$\sigma_3=\tfrac{3-\sqrt5}2$. Le théorème~\ref{thm:T2} aussi :
$\lambda=\tfrac{1+\sqrt5}2$.
\end{exemple}

%======================================================================
\section{Contrat C3 : asymptotique par classes}\label{sec:C3}
%======================================================================

Dans toute cette section, $m,T\ge2$ et $0<r<m$ sont fixés avant
$q\to\infty$. On note $p=r/m$, $\beta=Tp-\floor{Tp}$, $g=Tp(1-p)$ et
$V=T^2p(1-p)-\beta(1-\beta)$.

\begin{theoreme}[Structure éventuelle]\label{thm:structure}
\niv{L}
% reg: FCL-072
Il existe $Q_0$ tel que, pour tout $q\ge Q_0$, tous les minimiseurs
entiers de masse $n=mq+r$ :
\begin{itemize}
\item ont leurs marges égales à $q$ ou $q+1$ ;
\item ont leur support dans les couches $k$ et $k+1$, avec
  $k=\floor{Tr/m}$, qui coïncide avec le $k$ du
  théorème~\ref{thm:relaxation} pour $q$ grand ;
\item vérifient $0\le M_q-\lambda_q\le C/q^3$.
\end{itemize}
Aucun seuil minimal ni uniforme en $T$ n'est annoncé.
\end{theoreme}

\begin{theoreme}[Développement]\label{thm:dev}
\niv{A ; L pour les bornes et le développement à seuil construit}
% reg: FCL-073
On a $V>0$ et
\[
M_q=q+\frac rm+\frac{g^2}{2Vq}+O(q^{-2}),\qquad q(z_q-1)\to c:=g/V.
\]
Pour $\sigma_q=M_q^{-T}$, on a $0\le\lambda_q^{-T}-\sigma_q=O(q^{-(T+4)})$ et
$0\le1-\sigma_q\lambda_q^{T}=O(q^{-4})$. Les profils centrés des
minimiseurs appartiennent à un ensemble fini indépendant de $q$.
\end{theoreme}

\begin{theoreme}[Limite par classe]\label{thm:classe}
\niv{L pour l'énoncé terminal ; A pour les bornes explicites}
% reg: FCL-075, FCL-049
Il existe des données $D$, une famille finie de profils et une période
$P>0$, choisies avant toute classe, telles que pour chaque $s<P$ il existe
$C_s\in[0,\infty)$ ayant la propriété suivante. Pour toute suite
$q_n\to\infty$ finalement congrue à $s$ modulo $P$,
\[
q_n^3\bigl(M_{q_n}-\lambda_{q_n}\bigr)\to C_s,\qquad
q_n^4\bigl[1-\sigma_{q_n}\lambda_{q_n}^{T}\bigr]\to TC_s,\qquad
q_n^{T+4}\bigl[\lambda_{q_n}^{-T}-\sigma_{q_n}\bigr]\to TC_s .
\]
De plus :
\begin{itemize}
\item $C_s=\min_{\delta}\min_B\Phi(B,\delta)$ est atteint par une vraie
  graine, un profil et un couplage limite ;
\item $C_s=0$ si et seulement si $M_q=\lambda_q$ pour tout $q$ assez grand
  de la classe, si et seulement si les deux divisibilités du
  théorème~\ref{thm:atteinte} valent pour une taille $q\ge2mT$ de la
  classe ;
\item sinon $C_s>0$.
\end{itemize}
La période $P$ est suffisante, mais n'est pas affirmée minimale. Aucune
limite sans restriction de classe n'est affirmée. Pour $T=2$, une formule
close de $C_\eta$ est disponible \aligner{énoncé matriciel}.
\end{theoreme}

\begin{proposition}[Énergie de type laplacien]\label{prop:energie}
\niv{L}
% reg: FCL-075 (statuts G036--G040)
Pour un couplage limite $B$ de laplacien pondéré $L_B$ et un profil centré
$\delta$ \aligner{définitions de $B$, $\delta$, $U$},
\[
\Phi(B,\delta)=\sup_{x\in U}\Bigl\{-\tfrac cT\,\delta\cdot x-\tfrac{m}{2T^2}
x^{\!\top}L_Bx\Bigr\}
=\begin{cases}\dfrac{c^2}{2m}\,\delta^{\top}(L_B|_U)^{\dagger}\delta
&\text{si }\delta\in\Ima(L_B|_U),\\[1ex]+\infty&\text{sinon.}\end{cases}
\]
Le pseudo-inverse de Moore--Penrose est construit sur l'espace centré. La
finitude équivaut à l'annulation du profil sur tout le noyau, supports
singuliers et déconnectés compris. L'énergie est nulle si et seulement si
le profil est nul.
\end{proposition}

\begin{remarque}[Deux contre-exemples structurants]
\leavevmode
\begin{itemize}
\item \niv{L} Pour $m=4$, $T=2$, $r=2$, une graine entière de $q=16$
  réalise un profil orthogonal à la direction grossière du noyau
  canonique. Un couplage faisable plus déconnecté a pourtant une énergie
  $+\infty$. On ne peut donc pas présumer la finitude sur toute la fibre ;
  la graine n'est pas affirmée minimisante.
\item \niv{CE ; noyau compilé} Pour $T=5$, un échange de quatre paires
  de poids $1/30$ conserve les degrés de couche, la loi du compte marqué
  (variance $4/25$) et le quotient de Rayleigh $67/15$. Il détruit en
  revanche l'équation propre. L'énergie inverse passe de $25/4288$ à
  $3844575/658224704$, strictement plus grande. Marges et variance minimale
  ne suffisent donc pas à l'optimalité quadratique. % reg: FCL-083
\end{itemize}
\end{remarque}

\begin{theoreme}[Instance de référence]\label{thm:instance}
\niv{L}
% reg: FCL-218 ; G044
Soit $\Iref=(m,T,r)=(16,3,10)$. Il existe une racine physique $\theta$,
isolée dans un intervalle ouvert et annulant un polynôme exact
\aligner{polynôme et intervalle, supplément}, et une constante $E^{\ast}$
algébrique de degré $6$. Posons
\[
C=\Gamma E^{\ast},\qquad \Gamma=\frac{2025}{524288}.
\]
Alors $C$ est aussi de degré $6$. Pour toute classe $s<P$ contenant un
entier $q_0\equiv s\pmod P$ avec $q_0\equiv7\pmod{45}$, on a $C_s=C$. Pour
toute suite $q_n\to\infty$ finalement dans cette classe,
\[
q_n^3(M-\lambda)\to C,\qquad q_n^4\bigl[1-\sigma\lambda^{3}\bigr]\to3C,\qquad
q_n^7\bigl[\lambda^{-3}-\sigma\bigr]\to3C.
\]
Rien n'est affirmé pour les classes incompatibles. Les données $D$ et $P$
ne sont pas identifiées à des témoins particuliers antérieurs.
\end{theoreme}

%======================================================================
\section{Frontières algébriques et arithmétiques}\label{sec:frontieres}
%======================================================================

\begin{theoreme}[Degré d'un minimax quadratique]\label{thm:degre}
\niv{A ; audit d'antériorité requis, cf.~\cite{NieRanestadSturmfels}}
% reg: FCL-222, FCL-224
Soit un maximum coercif d'une famille finie de polynômes rationnels de
degré au plus $2$ sur $\R^k$, sans convexité individuelle requise. Son
minimum est algébrique de degré au plus $\max_a2^a\binom ka$, dégénérescences
comprises. Il existe un minimiseur dont le corps joint a ce degré au plus,
et qui contient la valeur.
\end{theoreme}

\begin{theoreme}[Borne uniforme]\label{thm:32}
\niv{A, non formalisé}
% reg: FCL-223, FCL-225
Toute constante asymptotique de classe (théorème~\ref{thm:classe}) est
algébrique de degré au plus $32$, uniformément en $m,T,r$. On a
$\max_a2^a\binom4a=32$, atteint en $a=3$ \aligner{dimension de réduction}.
À profil canonique fixé, potentiel et couplage optimaux vivent dans un même
corps de degré au plus $32$, le couplage portant sur au plus $16$ orbites.
\end{theoreme}

Ainsi le degré de l'instance de référence est exactement $6$. Le degré
maximal sur toutes les classes est compris entre $6$ et $32$. Ni une borne
universelle $6$, ni un corps minimal universel de degré $6$ ne sont
établis.

\begin{theoreme}[Obstructions dans la classe de référence]
% reg: FCL-220, FCL-221, FCL-259
\leavevmode
\begin{enumerate}
\item \niv{A ; Lp pour la première partie} Aucun incrément entier fixe
  n'atteint le coefficient optimal. La séparation est quantitative, d'ordre
  $N^{-270}$ à dénominateur fixé. La rigidité affine et une séparation en
  $\mathrm{den}^{-6}$ sont compilées.
\item \niv{A} Aucune partie infinie du graphe des calendriers exactement
  optimaux n'est semilinéaire, ni donc définissable en arithmétique de
  Presburger (cf.~\cite{GinsburgSpanier}).
\item \niv{A+X} Aucune selle optimale de la classe n'a tous ses potentiels,
  ni toutes ses masses, dans un même corps réel de degré au plus $2$.
\end{enumerate}
La périodicité invoquée porte sur la construction en $q$, et non sur le
temps.
\end{theoreme}

\begin{proposition}[Résultats de strate]
\niv{A+X, non formalisés}
% reg: FCL-254, 257, 260, 261, 262
Dans la branche à $T=3$, première couche, avec une paire dure stricte et
des populations strictement positives \aligner{définition de la strate} :
\begin{itemize}
\item tout transport invariant admissible a un graphe agrégé connexe et une
  matrice énergétique projetée définie positive ; il en va de même sur la
  frontière à catégories absentes ;
\item $158$ supports doux se répartissent en $55+103$ ; quatre
  incompatibilités en laissent $154$ ; $18$ sont exclus uniformément, d'où
  $136$ restent ouverts ;
\item pour quatre supports déclarés, toute selle complète vit dans un corps
  de degré au plus $6$.
\end{itemize}
Ces énoncés valent dans la strate et n'étendent pas la borne universelle.
\end{proposition}

\begin{remarque}[Contre-exemples conservés]
\niv{CE}
% reg: FCL-135, 140, 247, 255
\begin{itemize}
\item Un profil équilibré de norme $N_0+2$ peut avoir une enveloppe de
  permutations sans profil minimal ($m=11$, $T=3$, $r=4$). Cela réfute une
  méthode de réduction, non la suffisance de $N_0$.
\item Trois contre-exemples rationnels réfutent des transpositions
  affaiblies de lemmes publics \aligner{énoncés et références} ; les lemmes
  correctement énoncés ne sont pas réfutés.
\item Deux SDP élémentaires montrent que Slater et l'unicité des
  optimiseurs ne forcent ni la rationalité, ni la complémentarité stricte,
  ni une variété KKT de dimension zéro.
\end{itemize}
\end{remarque}

%======================================================================
\section{Exemples d'application}\label{sec:exemples}
%======================================================================

Les exemples suivants sont des conséquences mathématiques des énoncés
précédents. Ils ne reposent sur aucune donnée empirique et n'affirment
aucune application industrielle.

\subsection{Exemple A : dimensionner la mémoire}

Prenons $n=12$, $T=3$, et une erreur robuste cible $1/2$, soit
$\sigma^{\star}\ge1/2$.

\paragraph{Par le théorème~\ref{thm:petitdeficit}.}
On a $\sigma_2=1/2\ge1/2>\sigma_3$, donc $K=2$, et
\[
m_{\min}=\ceil{\frac{2\cdot12+\ceil{12/2}}3}=\ceil{\frac{30}3}=10 .
\]
Vérification des hypothèses :
\begin{itemize}
\item pour $m=10$ : $n>m$ et $D=3\cdot2=6<12$, donc $L=\ceil{12/6}=2$ et
  $\sigma^{\star}=1/2$ ;
\item pour $m=9$ : $D=9<12$, donc $L=\ceil{12/3}=4$ et
  $\sigma^{\star}=1/3$.
\end{itemize}

\paragraph{Par les composants formalisés.}
\begin{itemize}
\item Pour $m=10$ : $q=1$, $r=2$, $\ell=8$, $k=1$, $b=0$, $a=12$, et
  $\lambda=\max_z\,6z/(4+z^3)$. Le maximum est atteint en $z^3=2$, d'où
  $\lambda=2^{1/3}$. Le critère du théorème~\ref{thm:atteinte} est
  satisfait ($6\mid12$, $24\mid24$), donc $M=2^{1/3}$ et
  $\sigma^{\star}=1/2$.
\item Pour $m=9$ : $k=1$, $a=b=6$, et $\lambda\ge$ valeur en $z=1$, soit
  $12/9=4/3$. Donc $\sigma^{\star}\le(3/4)^3=27/64<1/2$.
\item Par padding, l'erreur ne diminue pas quand $m$ décroît. Donc
  $m_{\min}=10$.
\end{itemize}
Cet assemblage de composants compilés n'est pas lui-même un théorème
compilé.

\begin{center}
\begin{tabular}{@{}cccc@{}}
\toprule
$m$ & statique (prop.~\ref{prop:statique}) & dynamique
& graine commune (hors contrat)\\
\midrule
12 & $1$   & $1$   & $1$\\
11 & $1/8$ & $1/2$ & $11/12$\\
10 & $1/8$ & $1/2$ & $5/6$\\
9  & $1/8$ & $1/3$ & $3/4$\\
8  & $1/8$ & $1/4$ & $2/3$\\
\bottomrule
\end{tabular}
\end{center}

Sources des valeurs de la colonne dynamique :
\begin{itemize}
\item $m=11$ : théorème~\ref{thm:petitdeficit} ($D=3$, $L=2$) ;
\item $m=8$ : cas d'égalité $D=n$, où $\lambda=2^{2/3}$ est atteint
  ($12\mid24$, $12\mid12$).
\end{itemize}
La mémoire statique exige $m=12$ pour $\sigma\ge1/2$. La mémoire dynamique
économise donc deux états. La colonne « graine commune » relève d'une autre
classe de ressources et ne doit pas être comparée à budget égal.

\subsection{Exemple B : implantation rationnelle certifiée}

Posons $T=3$, $\alpha=1/1000$ et $\beta=1/5000$. Par la
proposition~\ref{prop:robustesse}, la TV entre transcripts est au plus
\[
\alpha+T\beta=\frac{5+3}{5000}=\frac1{625},
\]
uniformément en $\rho$ et $\pi$.

\paragraph{Ligne illustrative.}
La ligne réelle $(\theta/2,\theta/2,1-\theta,0)$ avec $\theta=1/\sqrt2$ est
choisie pour l'illustration ; ce n'est pas un noyau optimal établi. On
l'arrondit en
\[
\Bigl(\tfrac{707}{2000},\tfrac{707}{2000},\tfrac{293}{1000},0\Bigr).
\]
Cette ligne rationnelle est exactement normalisée et conserve le zéro. Sa
TV avec la ligne réelle vaut $|\theta-707/1000|$. Or
$3534^2=12489156<12500000<12503296=3536^2$, donc
$|\theta-707/1000|\le1/5000=\beta$.

\paragraph{Conséquence.}
Appliqué aux noyaux optimaux de l'exemple A ($m=10$), l'arrondi donne une
machine rationnelle d'erreur au plus $1/2+1/625=627/1250$. C'est une borne
certifiée, et non une estimation de l'erreur effective.

\subsection{Exemple C : optimum limite irrationnel et approximants}

Pour l'instance $\Iref$, on a $p=5/8$, $\beta=7/8$, $g=45/64$ et $V=2$, donc
$c=g/V=45/128$ et
\[
\lambda_q=q+\tfrac58+\tfrac{2025}{16384\,q}+O(q^{-2}).
\]
On a aussi $c^2/(2m)=2025/524288=\Gamma$, ce qui est cohérent avec la
proposition~\ref{prop:energie} \aligner{définition de $E^{\ast}$}.

\paragraph{Critère d'atteinte.}
Pour $q\ge6$, on a $k=1$, $a=2q-10$ et $b=14q+20$. Les divisibilités
$30\mid2q-10$ et $18\mid4q-20$ équivalent à $q\equiv5\pmod{45}$. La classe
$q\equiv7\pmod{45}$ est donc obstructive, ce qui est cohérent avec $C>0$.

\paragraph{Lecture.}
À profil donné, minimiser $\delta^{\top}(L_B|_U)^{\dagger}\delta$ sur les
couplages admissibles a la forme d'un critère de $c$-optimalité, avec une
condition d'estimabilité $\delta\in\Ima$ (cf.~\cite{Sagnol},
\aligner{Th.~4.3}). Le contre-exemple singulier montre que cette condition
peut échouer sur une partie de la fibre.

L'irrationalité porte sur la constante limite. À chaque $q$ fini, des
machines rationnelles $\epsilon$-optimales existent. L'obstruction concerne
les incréments entiers fixes, et non l'arrondi des probabilités. Aucune
application statistique n'est affirmée.

\subsection{Exemple D : gain adaptatif et composition}

\paragraph{Saturation de la proposition~\ref{prop:memdist}.}
Construction illustrative proposée en relecture, \aligner{14 cas exacts de
la source}. Pour $b\in\{0,1\}$, le système $\mathcal S_b$ émet
$y_1,\dots,y_{T-1}$ uniformes. Au dernier tour, il émet $y_T=b$ si
$u_t=y_{t-1}$ pour tout $2\le t\le T$, et un bit uniforme sinon.
\begin{itemize}
\item Un contrôleur à deux états qui recopie la dernière observation
  obtient $\Delta_2=1$.
\item En boucle ouverte, l'avantage est la probabilité de correspondance,
  soit $\Delta_{\mathrm{ol}}=2^{1-T}$.
\end{itemize}
Le facteur $2^{T-1}$ est donc atteint.

\paragraph{Composition.}
Avec $\eta=0$ et $\epsilon_t=1/100$ pour $T=3$, la
proposition~\ref{prop:composition} donne
$1-(99/100)^3=29701/10^6\le3/100$.

\paragraph{Conditionnement.}
Prenons $P=(\delta,0,1-\delta)$ et $Q=(0,\delta,1-\delta)$ sur
$\{e_1,e_2,f\}$, et $E=\{e_1,e_2\}$. On a $\TV(P,Q)=\delta$, mais la TV
conditionnelle à $E$ vaut $1=\delta/\delta$ : la borne de la
proposition~\ref{prop:cond} est atteinte.

Les expériences bornées sur $32$ et $256$ paires ne constituent pas une
classification générale.

%======================================================================
\section{Méthodes, provenance et niveaux de validation}\label{sec:methodes}
%======================================================================

Le corpus comprend $262$ affirmations enregistrées, dont $46$ disposent
d'une validation formelle. Le compagnon en Lean compte $489$ modules et
$3144$ déclarations auditées \aligner{versions, bibliothèque, axiomes}.

Des assistants fondés sur des modèles de langage ont servi à proposer des
preuves, des contre-exemples et des contre-lectures. Ces contributions ont
été traitées comme des propositions à vérifier et ne comptent pas comme
validation indépendante. Les vérifications exactes ont été faites en
arithmétique rationnelle exacte \aligner{scripts, supplément}.

La recherche d'antériorité a porté sur $15$ textes primaires, lus par
passages ciblés ; $8$ dossiers sont restés partiels ou inaccessibles. Les
outils classiques mobilisés sont : hypergraphes~\cite{LuMan},
degrés algébriques~\cite{NieRanestadSturmfels},
$c$-optimalité~\cite{Sagnol}, symétrisation~\cite{GPW},
plans irrationnels~\cite{Zheng}, semilinéarité~\cite{GinsburgSpanier},
ordre convexe~\cite{CourtoisDenuit} et marges entières~\cite{Gale}.
L'énoncé précis utilisé est à aligner dans chaque cas. Un audit
complémentaire sur les protocoles adaptatifs et l'approximation diagonale
est en cours ; aucune attribution précise n'en est tirée ici.

%======================================================================
\section{Discussion et limites}\label{sec:discussion}
%======================================================================

Restent ouverts :
\begin{itemize}
\item un degré universel au plus $6$ et un corps minimal universel ;
\item les signatures entières de hauteur et de Presburger en Lean ;
\item les obstructions de la classe de référence au-delà de la première
  partie, en Lean ;
\item $136$ supports et $450$ obligations ;
\item la représentation formelle générale des mémoires privées mises à
  jour, et une mesure complète sur graine $\times$ trajectoires ;
\item la période minimale et les constantes des classes incompatibles ;
\item les exigences pondérées et les variantes de mémoire, d'interface et
  d'horizon.
\end{itemize}
L'audit est ciblé et non exhaustif ; aucune priorité n'est revendiquée.

%======================================================================
\section{Conclusion}
%======================================================================

Dans le contrat robuste, la mémoire minimale nécessaire pour imiter une
source à labels est gouvernée exactement par une norme multilinéaire de
tenseurs entiers. Sa relaxation est explicite et son écart asymptotique,
par classes, relève d'une énergie quadratique de type laplacien.
L'instance de référence montre que la constante limite peut être
irrationnelle de degré $6$, alors que le degré reste borné par $32$. Les
trois contrats donnent des valeurs différentes et ne doivent pas être
confondus.
```

---

## 3. Contrôles indispensables avant revue

| # | Objet | Contrôle requis | Constat dans cet avis (calcul à la main) | Action |
|---|---|---|---|---|
| 1 | Exemple A | Hypothèses n > m et T(n − m) < n ; valeurs σ_L ; m_min | σ₂ = 1/2, σ₃ = (3 − √5)/2, σ₄ = 1/3 ; K = 2 ; m_min = 10. Relaxation : λ(12,10,3) = 2^(1/3), atteinte (6∣12, 24∣24). λ(12,9,3) ≥ 4/3, donc succès ≤ 27/64. λ(12,8,3) = 2^(2/3), atteinte, cohérente avec le cas D = n | Refaire en arithmétique exacte ; confirmer FCL-054 en source ; signaler que l'assemblage n'est pas compilé |
| 2 | Exemple B | Arithmétique de la borne et de l'arrondi | 1/1000 + 3/5000 = 1/625 ; 3534² = 12489156, 3536² = 12503296 ; 1/2 + 1/625 = 627/1250 | Préciser que la ligne est illustrative, pas un noyau optimal |
| 3 | Exemple C | Paramètres et critère d'atteinte | g = 45/64, V = 2, c = 45/128, c²/(2m) = 2025/524288 = Γ ; atteinte ⟺ q ≡ 5 (45) pour q ≥ 6 | Vérifier la définition de E\* ; vérifier que la période P construite ne mélange pas q ≡ 7 et q ≡ 5 (45) dans une même classe (par ex. 45 ∣ P) |
| 4 | Exemple D | Construction de saturation | Δ₂ = 1, Δ_ol = 2^(1−T) ; 29701/10⁶ | Confronter au témoin de saturation de la source ; les « 14 cas » ne m'ont pas été fournis |
| 5 | Cohérence C1 | FCL-016 à m = 1 | Redonne FCL-004 ; √2 − 1 à T = 2 | Mentionner dans le texte |
| 6 | Cohérence C2 (m = T = 2, n = 3) | Trois formules indépendantes | φ^(−2) par FCL-043, FCL-053 et FCL-061 | Garder comme exemple de contrôle |
| 7 | Cohérence m = 2, T = 3, n = 3 | Valeur au cas d'égalité | λ = 2^(2/3) atteinte, succès 1/4 | Contrôle croisé avec FCL-054 |
| 8 | Cohérence m = 2, T = 4, n = 3 | Formule générale et borne de relaxation | La formule générale à h = 0 redonne (9 − √17)/32. Relaxation ≈ 0,155 > 0,152 (valeurs numériques indicatives), critère non satisfait (4 ∤ 18) | Refaire exactement |
| 9 | Constantes FCL-024 | Valeur numérique | 2/(e ln 2) ≈ 1,0614757 ; « log2 » = ln 2 | Corriger la notation |
| 10 | Borne de degré 32 | Dimension de réduction | max_a 2^a C(4,a) = 32 en a = 3 | Vérifier que la réduction aboutit bien à k = 4 |
| 11 | Contre-exemple FCL-083 | Inégalité stricte | 3844575 × 4288 = 16 485 537 600 > 25 × 658 224 704 = 16 455 617 600 | Aucune |
| 12 | Décomptes des strates | Arithmétique | 55 + 103 = 158 ; 158 − 4 = 154 ; 154 − 18 = 136 ; 11 + 7 = 18 ; 26 + 25 = 51 ; 664 − 214 = 450 | Aucune |
| 13 | Paramètre k | FCL-061 et FCL-072 | Les deux définitions coïncident pour q grand | Le dire explicitement dans le texte |
| 14 | Développement asymptotique | Cas m = T = 2, r = 1 | λ = (1 + √(1 + 4q²))/2 = q + 1/2 + 1/(8q) + …, conforme au développement | Aucune |
| 15 | Lean | Adéquation des énoncés formels | Non vérifié | Tableau énoncé informel ↔ formel ; `#print axioms` ; absence de `sorry` ; versions ; univers fixé des graines ; assemblages non compilés |
| 16 | Registre | Statuts | FCL-062 périmé ; blocs dupliqués dans FCL-073 et FCL-075 | Mettre à jour ou expliquer |
| 17 | Bibliographie | Références | Aucune entrée vérifiée par moi | Compléter depuis les sources primaires. Antécédent de FCL-043, théorème invoqué par FCL-053, Kuhn, Moore–Penrose. Audit Maurer, Vaudenay, Kubjas–Rosen, Aaronson : aucune attribution précise |
| 18 | Notations | Collisions | Collisions relevées sur s, L, D, P, E, K, k, t, Q, M, U, δ, C, λ, et « D6 » (groupe diédral) ; « latente » (C1) contre « statique » (C2) | Adopter un glossaire unique |
| 19 | Sigles | Définitions | GH, IG, CP, PB, SC51, hard1000, A2/S1, NP53, … non définis | Noms descriptifs dans le corps ; définitions dans le supplément |
| 20 | Anonymisation | Fuites | Commentaires `% reg:` dans le source ; noms de modèles dans les statuts ; date du registre ; métadonnées PDF ; dépôt Lean | Supprimer les commentaires ; anonymiser le dépôt ; nettoyer les métadonnées |
| 21 | Convention de TV | Loi jointe ou transcript seul | La valeur est la même dans les deux conventions (remarque de convexité) | Fixer la convention de la source |
| 22 | Formulation des relectures | Indépendance | Les relectures assistées ne sont pas indépendantes | Corriger toute mention « indépendante » qui recouvre une relecture assistée |
| 23 | Certificats de l'instance de référence | Reproductibilité | Non vérifié | Publier les scripts en arithmétique exacte dans le supplément |
| 24 | Budget de pages | Volume du bloc LaTeX | ≈ 14–16 pages | Ajuster au gabarit de la revue |

**Rappel** : aucune lecture de source, aucune compilation et aucune validation externe n'ont été faites. Tous les constats ci-dessus sont à refaire par le rédacteur avant revue.
