# Contrelecture79 — réponse terminale au prompt privé74

Statut : contrelecture analytique terminée. Réponse lue seulement après le
signal TERMINAL de la racine. Aucun calcul scientifique nouveau, aucun
appel externe et aucune écriture dans les feuilles gelées≤78. La note
`pb_history.md` conserve son statut chronologique AVANT cette lecture ;
le présent fichier porte le verdict après lecture.

## Verdict et provenance

Avis favorable sur les dérivations de jauge, le portage des prix, les
facteurs du numérateur PB et les factorisations explicites de P. Ces
éléments étaient déjà établis au tour75. Avis défavorable sur le §7,
qui nie une implication déjà prouvée, et sur la réserve de saturation
du §4. Aucune nouvelle exclusion, borne globale, priorité historique
ou formalisation compilée ne résulte de cette réponse.

La consultation séparée79 emploie exactement le prompt préparé74, sans
les preuves75–78. Les empreintes contrôlées par lecture locale sont :

- prompt `experiments/round74_claude/prompt_prepared.md` :
  `31b1c1676e33cb13e0f6b5141ab3cf8edcfb45baaf1d6db6cb2bff82d034dbab` ;
- réponse `experiments/round79_claude_private74/result.json` :
  `f24cdebc821cfe3b1521ac9b87a62c7d68abbbde53328bb057f41cf3254daee0`.

La racine annonce retour0, sans timeout, en502,310s. Le JSON terminal
porte `success`, `is_error=false`, `terminal_reason=completed`, un tour,
aucun appel web et aucun sous-agent. Le succès d'exécution ne certifie
pas les conclusions mathématiques. Aucune sortie partielle n'a été utilisée.

Le contrat reste IG/CP/PB : encodeur et transducteur communs aux préparations
et politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge extérieure, aucune graine persistante gratuite.
m,T,r et la classe CP sont fixés avant la limite. Ici T3,k1,A2/S1,huit
populations positives,c,h>0,hard1000strict,une paire dure,sept colonnes
douces tendues pour le même dual. Les masses nulles restent admissibles ;
aucune inversion d'une matrice énergétique n'est supposée. Les conclusions
portent sur les transports limites, pas sur une optimalité à quotient fini.

## Résultats corrects, déjà acquis

Le centrage par les populations puis la projection pondérée sur
ξ=(−r,−r,l,l) donnent bien les potentiels physiques du prompt. Avec
W=diag(2nA,nS), la norme carrée de ξ vaut3lr(l+r). Le coefficient τ annoncé
est exactement celui de cette projection. Il ne s'agit pas d'une jauge
plate universelle du primal énergétique.

Pour un décalage de somme γ_j dans la couche j, l'identité
(raw+γ_j)²=raw²+2γ_j raw+γ_j² justifie le transport du dual. Les formes
linéaires des six prix sont

    ℓ1=(η,0,1,a,t,b), ℓ2=(η,2η,1,t,b,a).

Ainsi λ_phys=λ_raw+2γ_jℓ_j+γ_j²(1,1,0,0,0,0) préserve tous les coûts
réduits de la couche, même hors support. L'ambiguïté de libellé du prompt
est correctement levée : l'ordre des catégories AL/AH/SL/SH n'est pas
l'ordre des indices2..5 du dual. PB75 donnait déjà le représentant complet
en huit prix catégoriels et les bases qui reproduisent chaque col·λ.

La partie linéaire

    P=(1−fL)(1−b)−η+(1−fH)(t−a)

est invariante. La partie quadratique reçoit exactement

    Rphys−Rraw=2(dA−dS)(1−a−2t+2b)
      +(4τ(l+r)²/3)[−(1−b)/l+(t−a)/r].

Le développement utilise 2ch−18lr=−4(l+r)². Les signes sont corrects.
PB75, eq.(9), vérifiait déjà cette identité universelle par reconstruction
indépendante, puis polynomialement sur47contextes signés.

À stationnarité complète, X=3S0B/A avec B>0 puis A>0. Par conséquent

    s(D_S−D_A)≥0 ⇔ s[2pqPA+S0B·Rnum]≥0,
    Rnum=3pqRphys.

Le numérateur débarrassé des dénominateurs de jauge employé75 possède un
facteur positif supplémentaire L0² ; les deux conventions sont compatibles.
Il ne faut pas confondre leurs coefficients littéraux.

Les substitutions de η,t du tableau et les six signes explicites de P
sont confirmés par substitution algébrique : P>0 sur48/49 et P<0
sur161/162/216/217, pour0<a,b<1 et huit populations positives. Les
conséquences Rphys≤−4P ou Rphys≥4|P| sont des conditions nécessaires
CONDITIONNELLES à PB et X≤1/2 ; elles ne ferment aucune famille seules.
Le calcul traite une relaxation réelle et n'utilise pas les congruences CP.

La bascule de deux colonnes du §5 est une réécriture algébrique valide :

    λκ=cost(e')−cost(e)−rc(e')+rc(e).

Lorsque les deux colonnes sont tendues, elle donne le prix par différence
de carrés. Les corrections signées Ω n'ont pas de signe global démontré.
Cette présentation ne remplace pas l'identité coercive75.

Pour contrôler analytiquement les deux exemples explicites sans relancer
les47contextes, on reconstruit, à t=ab, les prix suivants dans l'ordre0..5 :

    113 dure : (−2t,−2t,1+2t,a²+2t,t²+2t,b²+2t)
    113 douce : (0,0,1,t²,b²,a²)
    216 dure : (1−2t,−2−4t,3+2t,2a+a²+2t,t²+4t,2b+b²+2t)
    216 douce : (1−2a,4,3+2a,t²+2(1+a)t,b²+4b,a²+4a).

Leurs sommes sur les sept colonnes déclarées restituent les carrés.
La ligne singleton dure216 est20, conformément à other=2eh lorsque
eh=lh=1. La substitution dans Rraw redonne les deux expressions de Claude,
dont Rraw113=−2(1−a²)(1−b²). Ce contrôle d'égalités n'affirme ni validité
de tous les coûts réduits, ni existence d'une selle pour216, déjà exclue75.

## Correction matérielle1 : l'implication PB est déjà prouvée

Au §7, Claude affirme que stationnarité, signes des masses et inégalités
duales complètes n'entraînent pas PB sans concavité supplémentaire. Cette
conclusion est fausse sous le contrat physique du laboratoire.

Les marges totalisées donnent, pour tout tenseur admissible β,

    Qβ(v)=3Σ n_t,c v_t,c²−Σ_e β_e(Σ_t v_t,e_t)²
         =Σ_e β_e Σ_(t<t')(v_t,e_t−v_t',e_t')²≥0.

La concavité en potentiel de Ψ=2Σnδh−Qβ(h) est donc déjà disponible,
même si la matrice est singulière. Une matrice reconstruite sur des masses
négatives d'une relaxation peut être indéfinie ; elle ne fournit pas un
contre-exemple à cette identité pour un transport admissible.

Plus directement, PB75eq.(5) donne une identité hors stationnarité. Si π
échange A1 avec S, d_c=hS,c−hA,c, r_e est le coût réduit du carré physique
et R le résidu de stationnarité complète, alors

    s(D_S−D_A)=Q_(πβ)(πh−h)+Σ_e(πβ)_e r_e(h,μ)
                +2Σ_c(RS,c−RA,c)d_c.

Les charges δ restent fixes lors de l'échange. À R=0, masses admissibles
et tous les coûts réduits≥0, les deux premiers termes sont≥0. Aucun
changement de support ou inverse énergétique n'invalide cette conclusion.
La stationnarité angulaire isolée sans transport admissible ne suffit pas ;
PB75eq.(13) vérifie précisément le raccord des huit résidus pour sa
reconstruction complète.

PB75eq.(6)–(8) donne même

    s(D_S−D_A)≥Σ_c(nA,c+nS,c)d_c²
      ≥[(2l−2a0+s)(2a0−s)/(2l)]X²(1−b)²>0.

Les masses nulles sont incluses grâce aux marges positives. Le §8 de Claude
définit un ensemble de violations de PB avec ces mêmes conditions complètes :
cet ensemble est donc déjà vide pour toutes les cartes. L'ensemble où PB
est satisfaite peut rester non vide ; son exclusion exige les autres
arguments de chaque branche. PB n'est pas une condition indépendante
supplémentaire à un point-selle complet et n'apporte ici aucune fermeture.

## Correction matérielle2 : saturation des bornes de contraste

La réserve2 du §4 prétend que X=3S0B/A cesse d'être valable si un contraste
atteint1/2, car un multiplicateur KKT apparaît. Le contrat du prompt pose
la stationnarité complète XMV=3S0C ; les bornes de contraste sont des
conséquences de CO31, pas des contraintes artificielles du problème en h.

CO.1 donne (T−1)g=1+Σ_j u_j(R1,j−R0,j), et l'optimalité du transport
donne R1,j≤R0,j. D'où0≤g≤1/(T−1). La saturation impose une condition
sur les sommes des compagnons ; elle ne remplace pas L_Bh=δ par un
autre système. Le produit scalaire avec V continue à donner XA=3S0B
au bord saturé, si les équations complètes et les hypothèses de branche
sont conservées. Un problème différent où l'on imposerait ces bornes
avant maximisation aurait un autre contrat ; ce n'est pas celui du prompt.

## État des cartes et limites

La réponse traite correctement164/165 comme seulement compatibles avec
H1 sur a+b=1 : y=w=1−ab donne y−x+z+u−w=a+b−1 dans la normalisationx=1.
Le circuit impose y=w ; il ne force pas a+b=1 ni H1. H0 est impossible
pour0<a,b<1. Ce constat algébrique ne décide pas leur stationnarité.

La liste30 du prompt n'est plus une liste30ouverte. Au tour78,26étiquettes
étaient exclues74–77 ;113+ est le témoin D6 déjà établi52, raccordé78.
Restent113/161/164/165 non exclues comme étiquettes, avec sept obligations
signées, dont113+ réalisée et six autres sans ce raccord. Le complément
D6 a soft161 mais hard1110 ; aucun transfert vers161/hard1000 n'est permis.
Claude n'avait pas reçu ces développements ultérieurs : son absence de
nouvelle exclusion est correctement déclarée, son état « restant30 » est
historique et ne doit pas être repris dans le suivi actuel.

Les propositions de résultants ou de combinaisons positives restent des
pistes non exécutées. Les lacunes sur F,M,Ga,Gb sont explicitement admises
par la réponse ; aucune vérification de selle complète n'y est annoncée.
Les autres frontières, diagonales et colonnes supplémentaires demandent
leurs raccords existants. Le présent audit n'annonce aucune fermeture
nouvelle ni contrôle exhaustif des30duals. La borne universelle32 et le
degré exact maximal certifié6 restent inchangés. Aucun texte primaire
externe n'a été lu pour79 ; aucune nouveauté ou priorité n'est établie.

## Mentions d'appels dans les rapports75–78

Lecture bornée aux rapports de ces quatre jalons ; l'inventaire complet
des appels et les décisions de reprise appartiennent à la racine.

| Rapport | Appels publics terminés | Mention du privé74 |
|---|---|---|
|75|1,482,392s|Bloqué avant lancement ; accord spécifique encore absent.|
|76|1,389,519s|Aucun contenu interne74 transmis.|
|77|2,287,789s et249,896s|Payload74 en attente, ni lu ni transmis.|
|78|2,346,318s et261,864s|En attente pendant les appels publics ; autorisation humaine distincte ensuite pour79.|

Il s'agit de six consultations publiques terminées, et d'un même prompt
privé74 différé, pas de quatre lancements privés manqués distincts. Les
rapports distinguent les erreurs corrigées, les références non vérifiées
et les conclusions retenues. La présente réponse79 clôt ce seul différé
74 ; elle ne clôt pas à elle seule l'inventaire des autres appels du labo.

## Sources effectivement contre-lues

- `experiments/round74_claude/prompt_prepared.md` et réponse terminale79.
- `experiments/round75_pb/pb_swap_decomposition.md`, eq.(1),(5)–(13).
  SHA256 : `ba3498592cf501ac90f1feefeaa35b3c870ee8310617f8b580b791f33fba2e5d`.
- `proofs/population_balancing_global.md`, preuve PB28.
  SHA256 : `33057b5796015258636d1882e8167366912bdb8a43571cc7c5f9d04cb284437a`.
- `proofs/global_contrast_order.md`, CO.1–2 et saturation.
- `experiments/round74/pb_gauge_notes.md`, sessionPB75, rapports75–78.
- AGENTS/README/STATE/RESEARCH_QUESTION courants, lus pour le contrat et
  l'état documentaire ; aucune empreinte scientifique n'en est figée ici.

Les contrôles exacts75 demeurent leurs archives historiques ; ils ne sont
pas présentés comme de nouvelles exécutions79. La racine conserve
l'intégration, le registre d'affirmations et les décisions d'appels.
