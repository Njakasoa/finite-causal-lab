# Session60 — exploration en cours

Base8632264f4bc904452130c991c653fa878add620e. Lecture de README.md,
STATE.md et RESEARCH_QUESTION.md. Objectif majeur toujours actif.

La couverture des potentiels optimaux par les deux hyperplans y=0 ou
Y=y−x+u+z−w=0 reste conjecturale. La borne générale prouvée reste32,
et le plus grand degré exact certifié reste6. Aucun nouvel énoncé
universel n'est ajouté au registre à ce stade exploratoire.

Deux candidats non convergés du scan59 sont raffinés avec optimize de
experiments.round58_search.precise_optimize : iteration_limit=16000,
time_limit=240, signal.alarm(540), Python standard, option -B.
Premier appel : l=6,r=26,q=9283,T=7 ; second : l=17,r=8,q=7641,T=4.
Les fichiers JSON conservent potentiels, poids, historique et paramètres.

m32T7 : 509itérations,22,052s, gap9,887e−14, résidu scalaire4,188e−12,
y≈−1,270e−13,Y≈6,470e−13.
m25T4 : 1310itérations,9,966s, gap9,821e−14, résidu scalaire2,266e−12,
y≈−7,888e−14,Y≈9,132e−13.
Les violations apparentes disparaissent numériquement. Ces calculs ne
constituent ni certificats exacts ni preuve de couverture universelle.

Sol6.1Max poursuit une note conditionnelle : les rectangles factorisés
peuvent imposer un alignement si leur circuit est utilisable dans la face
optimale et si le contraste pertinent est strictement positif. La présence
de ces circuits n'est pas démontrée en général. Une réduction éventuelle
à12 demeure conditionnelle à une véritable preuve de couverture.

Claude56 : même session79442, processus246334/246336 encore vivants au
contrôle après environ80minutes. Aucun plafond de durée, aucune relance,
aucun nouveau contenu envoyé. Aucun résultat importé.

Bilan communiqué : résultats internes substantiels, nouveauté historique
et portée majeure non établies. Aucun pourcentage de percée n'est calculable
avec les éléments disponibles. Les preuves analytiques, vérifications exactes,
observations numériques et formalisation compilée restent distinctes.

## Jalon intégré

Deux vérificateurs exacts ont été ajoutés : quinze occurrences de rectangles
serrés sur trois témoins, puis redimensionnement CT29 et exclusion de toute
complétion optimale à ce potentiel. Défaut AL au moins151/640. Les notes
conditionnelles Sol expliquent le raccord degré12 ; l'hypothèse de couverture
reste ouverte. FCL-233 conserve ces limites, borne32 inchangée.

Audit public ciblé : textes primaires Koike–Lin–Wang et Wang–Wang accessibles,
passages pertinents consultés et comparés dans literature_scope.md. Aucun
contenu interne transmis par cette recherche bibliographique générique.
