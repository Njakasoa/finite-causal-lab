# Relecture locale — stabilité, courbure et limite, version 0.2

12 octobre 2026. Demande: rendre ces preuves autonomes dans le premier manuscrit et conserver tout en local. Base: `0214b188dd7c0f6cdb244789600405df61f2b6a1`. Cette relecture est effectuée par le rédacteur de la révision, sans sous-agent ni nouvelle revue indépendante. Elle expose des preuves existantes dans l’instance16/3/10; aucune nouvelle affirmation mathématique ni priorité historique n’est ajoutée.

## Chaîne analytique intégrée

| Obligation | Argument dans main.tex | Condition et limite |
|---|---|---|
| Paramètre scalaire | `lem:scalar`: S_q(t)/t³ strictement décroissant; S_q(1)=180, S′_q(1)=−512q+40; encadrement t_q∈(1,1+1/q] puis développement polynomial | q≥6; unicité prouvée, aucune racine numérique choisie |
| Dérivées et concavité | `eq:monomial_derivatives`: dérivées de la moyenne géométrique et énergie de différences; dérivées deux/trois O(q) sur compact intérieur | Borne uniforme pour tout tenseur de masse16q+10, sans hypothèse de support |
| Courbure globale | `lem:curvature`: variance des racines carrées par AM–GM, rapports dans[0,32], monôme au moins1/32, graphe connecté, chemin min–max puis moyenne pondérée nulle | A_e≥κq sur toutes les cellules des deux couches; conclusion sur tous les simplexes, bord inclus. Ne suppose pas la connexion d’un concurrent arbitraire |
| Majorant entier préalable | `prop:upper`: planchers uniformes et résidus; compteur continu modulo3 entre les deux couches; répartition cyclique parmi les états; gradient O(q⁻¹), courbure d’ordre q | q≥7200. C₀ explicite et très grossier; aucun degré de couche relaxé supposé entier. Aucune circularité avec la stabilité |
| Offsets de marges bornés | `lem:near`, étape1: dualité ℓ3/ℓ3/2 et convexité quantitative de x^(3/2) sur[0,n] | Tous les tenseurs entiers avec ν−λ≤K₀q⁻³; blocs initialement vides inclus |
| Sommes des groupes | `lem:near`, étape2: lissages de paramètre1/D en nombre borné; ensemble fini de matrices; Jensen strict si une colonne mélange les deux niveaux | La conclusion préserve les sommes bas/hauts; elle ne dit ni P=I, ni que les marges individuelles sont déjà équilibrées |
| Support central | `lem:near`, étape3: défauts exacts D₀=(t−1)², D₃=t(t−1)² et intégralité des cellules | Les seules sommes de groupes suffisent, avant l’équilibre individuel; une unité extérieure coûte Ω(q⁻²) |
| Marges individuelles | `lem:near`, étape4: dérivée dans e_v−p*_t minorée en valeur absolue si la marge est incorrecte; Hessienne O(q), gain Ω(q⁻¹) | Point de référence uniformément intérieur; les sommes des groupes forcent ensuite toutes les égalités |
| Profils bornés | `lem:near`, étape5: gradient exact et moyenne pondérée nulle; d’abord δ=O(q), puis perturbation g_v/(Hq), gain g_v²/(2Hq) et δ=O(1) | Aucune connexion du support; constantes dépendant de K₀, seuil structural non calculé |
| Borne inférieure variationnelle | `prop:IG`: Hessienne/q→−16L_B/9, troisième ordre O(q), tests fixes x/q², puis supremum; Γ=c²/32 | Valable sur les faces singulières et pour F=+∞. Aucune égalité automatique sur une limite déconnectée |
| Égalité avec limite positive | `eq:positive_limit`: min B_e>0 donne courbure globale; chaque maximiseur est à O(q⁻²), développement uniforme | Utilise la positivité sur toutes les cellules permises; ne l’étend pas arbitrairement aux faces |
| Récupération sur toute la classe | `prop:IG`: CP fournit la graine; B rationnel positif, DB entier, A_q=A₀+tH₀+jDB avec reste borné et H₀ cellules5/21 | Toutes les marges de chaque couche restent exactes. Couvre tous les q suffisamment grands de la classe modulo2700 |
| Faces et rationalisation | `prop:IG`: B_η=(1−η)B+ηB₀, F(B_η,δ)≤F(B,δ)/(1−η), semi-continuité inférieure, puis approximation rationnelle à η fixé | Ne suppose pas la continuité du pseudoinverse aux singularités; ordre des limites explicite |
| Optima globaux et liste finie | `eq:finite_profiles`: stabilité, compacité, extraction, F≥‖δ‖²/3; borne quantitative96(C₀+1)/c²; CP caractérise les profils | Liste définie finiment, sans prétendre l’énumérer efficacement. Les profils hors liste ne donnent pas un meilleur optimum |
| Raccord à toute la classe7mod45 | PB puis CP établissent le profil canonique; les60classes modulo2700 ont la même limite, donc leur union aussi | La graine97 et l’incrément45 restent des vérifications complémentaires, sans preuve analytique laissée dans un fichier externe |

## Contrôles exacts complémentaires

Le script `experiments/manuscript_stability_20261012/check_stability.py` utilise seulement des entiers et Fraction. Il vérifie les normalisations scalaires et hessiennes, Γ, la constante de courbure et C₀. Il reconstruit le graphe de B₀, ses96marges et un arbre couvrant de47arêtes; il teste que le Laplacien préserve45directions d’une base de U.

Il réalise ensuite le résidu de la construction pour q=7200,…,9899, couvrant2700résidus distincts, et relit les cellules produites pour vérifier support, masses et marges. Les planchers augmentent exactement de5 et21 lorsque q augmente de2700, tandis que les résidus et déficits ne changent pas. L’identité de translation se vérifie par arithmétique entière; elle explique le choix d’une période complète. La trace des paramètres et l’empreinte de chaque tenseur résiduel sont dans `construction_period.json`.

Ces contrôles finis ne démontrent pas Jensen, AM–GM, la compacité, les bornes asymptotiques ou la stabilité universelle. Leurs démonstrations se trouvent dans main.tex. Les sept contrôles D6/NP53 sont rejoués hors ligne, avec sorties dans le nouveau dossier; ils contrôlent le certificat de degré six et ses conséquences.

## Conservation et statut

Les preuves historiques EC/ES/IG et leurs contre-revues restent intactes. L’échec du candidat par parité et le contre-exemple à l’égalité sur une limite déconnectée sont conservés. Le contrôle de transcription compare les4415fichiers du jalon0.1, avec six fichiers de rédaction ou d’état explicitement autorisés à changer. Les262affirmations scientifiques, les huit audits historiques et l’entrée éditoriale0.1 restent identiques.

L’audit primaire reste celui de quinze textes ciblés et huit dossiers partiels ou non vérifiés; cette révision n’ajoute aucune source. Les méthodes de convexité, AM–GM, graphes et perturbation sont démontrées ici, sans revendication de nouveauté propre. La priorité historique reste non établie.

Le compilateur intégré est indisponible, pour configuration Windows requise. Les vérifications de syntaxe et de références ne sont pas une compilation TeX, et aucune compilation TeX ne serait une formalisation logique. Une relecture indépendante du manuscrit complet et l’approfondissement bibliographique restent à effectuer avant une soumission. Tout reste local.
