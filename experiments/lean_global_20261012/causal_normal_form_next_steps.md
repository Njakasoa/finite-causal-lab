# Suite après la forme normale causale aux actions nulles

Objectif intégral toujours actif. Ce jalon clôt la domination simultanée aux actions constantes et la réalisation dans les deux sens des tenseurs naturels D6 par calendriers. Il ne clôt pas la formule spectrale ni le minimax contrôlé.

Le détail des hypothèses, lemmes existants et étapes non compilées de la prochaine preuve est dans [causal_spectral_requirements_20261013.md](causal_spectral_requirements_20261013.md).

1. Prouver la borne spectrale nécessaire pour tout calendrier supporté : les produits d’incidence minorés par s donnent s·ν(A)³≤1. Préserver les arêtes parallèles, les blocs vides et le cas s=0 ; ne pas inverser une quantité avant d’avoir prouvé sa positivité.
2. Construire des poids atteignant ν(A)⁻³ pour tout calendrier. La piste détaillée dans `causal_normal_form_design_20261013.md` régularise A en A+ε·1, prouve positivité et stationnarité des vrais maximiseurs, remplit les masses restantes dans chaque bloc, puis passe à une limite compacte. Ces obligations ne sont pas encore compilées. Une preuve alternative par composantes doit également couvrir tous les zéros et multiplicités.
3. Transporter les sorties par addition de l’action modulo16q+10 en conservant les états et une seule machine commune. Prouver la garantie pour toutes les tables déterministes puis tous les testeurs indépendants grâce au jalon019 ; traiter les préparations mélangées par convexité.
4. Déduire ε_q=1−M_q⁻³ depuis l’infimum/supremum originaux et la réalisation exacte `d6_tensor_iff_calendar`. Appliquer seulement ensuite les limites inverses cubiques au succès opérationnel.
5. Achever les dérivées/hessienne explicites et autres conséquences arithmétiques/de rigidité. Continuer le rattrapage de toutes les262affirmations historiques, y compris formats IG généraux et contre-exemples des conjectures réfutées. Les inventaires de références ne sont pas des preuves de cette couverture.

Compiler et auditer les nouveaux résultats avant tout commit de recherche ; conserver toutes les obligations non compilées comme ouvertes. Aucun commit, publication ou nouveau résultat de priorité dans ce jalon.
