# Audit de Claude51

Appel unique Opus5.5High autorisé explicitement, terminé normalement en
788,466620458s sans timeout. Aucun appel supplémentaire. Réponse brute
conservée intégralement ; aucune exclusion universelle ni contre-exemple annoncé.

L'assertion §1 selon laquelle la seconde paire tendue àw=x est nécessairement
inutilisable est fausse sous notre contrat : SP51 donne une variation exacte
qui la rend utilisable, en gardant positives les deux masses de la première
paire et une masse de l'autre ligne. Cette assertion n'est pas importée.

L'audit vérifie28identités polynomiales universelles : pour chacun des quatre
couples(εh,Lh), v'Dv=2Φ et les quatre projections sansθ ; les huit coûts
réduits du cube dur. Le dernier vecteur de projection est multiplié parx
pour éviter une division ; son produit vautxΦ, donc s'annule sur la face.

Les six entrées du bloc fixe(y,u,w) sont cohérentes avec les marges.
Avant les deux corrections de jauge, elles valent :

    M_yy=6r−2t1−6t2 ; M_uu=2(a−s) ; M_ww=2(b+s),
    M_yu=−2(a−s)(l+r)/(3l),
    M_yw=−2(b+s)(2r−l)/(3r), M_uw=0.

Cela vient directement des nombres de Ahauts (1 dans le cube,2 dans les
lignes douces) et des marges singleton ; aucun moment mixte libre ne subsiste.
Soustraire2UU'/(l+r) et2(l+r)VV'/(9l²r²) donne les formules de Claude.
Dix-huit entrées sont en outre contrôlées sur trois profils : ce comptage
est une régression exacte finie, séparée des28identités universelles.

La rigidité du carré doux et l'unicité de fibre quand une liaison existe
recoupent les preuves indépendantesSC51/SP51. Le catalogue universel n'est
pas remplacé par le seul comptage d'inconnues. Le texte dit improprement que
« seule la couche1 possède une face libre » : seule la projectionJK douce
est rigide ; ses répartitionsI ou les lignes peuvent garder des libertés,
comme les supports à7/8colonnes le montrent.

Le théorème d'enveloppe convexe §6 est cohérent sous ses hypothèses, mais
la phrase « une obstruction énergétique ne peut rien apporter au-delà de
la PSD » est trop générale : les certificats du laboratoire combinent PSD,
stationnarité et contraintes de support/marges. Aucune nouvelle obstruction
n'en est déduite. Le bloc fixe n'est pas inversé sans justification ; les
suggestions restantes sont conservées comme pistes non certifiées.

Aucune nouveauté historique ni formalisation compilée. La question générale
à une paire dure demeure ouverte.
