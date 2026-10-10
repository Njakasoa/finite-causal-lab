# Échecs et limites conservés

La sélection initiale indices2,6,8 ne comparait les bornes qu'aux certificats
des archives de fermetures. Ces archives omettaient les profils de statut
`scalar_attainment`, déjà traités directement dans les archives sources.
La conclusion «aucun profil n'est exclu par les concurrents fermés présents»
était exacte mais insuffisante. Les concurrents sources sont reconstruits
et vérifiés dans `certificates.json` : quinze exclusions strictes.

`closures.json` conserve tous les essais exacts de sous-faces : indice6,
121échecs ; indice8,379échecs. On ne supprimait qu'au plus deux orbites et
on utilisait un potentiel archivé approximatif pour choisir les branches.
Cela n'était pas une impossibilité de fermeture. L'indice6 possède un
optimum sur une face obtenue en supprimant TROIS orbites de l'ancienne
face de variance ; l'indice8 n'a pas reçu de nouveau calcul après son
exclusion globale scalaire.

Le premier passage du nouveau constructeur a été arrêté par
`assert len(kernel)<=1` : cette restriction valait pour les deux minima
nouveaux, mais pas pour l'indice2 auxiliaire, dont le noyau joint a dimension2.
Elle a été retirée ; la dimension du noyau joint n'est pas automatiquement
annoncée comme dimension de la famille faisable.

Le deuxième passage supposait une clé `eigen_dual` pour chaque exclusion.
L'indice7 utilise une face arithmétique vide et un certificat de variance
strictement supérieure. Le constructeur et le checker distinguent désormais
ces deux mécanismes. La trace du deuxième arrêt reste dans
`build_certificates.stderr`, même après le passage final réussi.

Aucun refus automatique d'approbation n'est survenu pendant ce lot25.
Aucun ancien fichier, aucun commit et aucun dépôt distant n'ont été modifiés
par ce lot. La découverte flottante et les suppressions bornées ne sont
pas régénérées pour prétendre une preuve ; leurs fichiers sont conservés
par empreinte, tandis que tous les certificats finaux sont régénérés et
vérifiés exactement.
