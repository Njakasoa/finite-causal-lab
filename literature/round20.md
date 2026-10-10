# Audit primaire ciblé — boucle 20

10 octobre 2026. La formule FX concerne l'optimisation entière d'une norme
multilinéaire sous le contrat opérationnel d'IG. Le certificat algébrique
prouve son énoncé dans ce modèle ; il ne prouve pas une priorité historique.

## Arrondi et constantes périodiques déjà connus

Friedrich Pukelsheim et Sabine Rieder, *Efficient Rounding of Approximate
Designs*, Biometrika79(4),763–770,1992. [Texte primaire complet hébergé par
l'auteur](https://www.math.uni-augsburg.de/htdocs/emeriti/pukelsheim/1992c.pdf).
Passages lus : introduction, §§2–3 pp764–765, puis bornes et discussion.
L'article traite l'arrondi de plans approchés et les pertes d'efficacité.
Il explique l'ordre général O(n^-1), amélioré à O(n^-2) sous différentiabilité.
Le §3 écrit explicitement n=mk+r, emploie des fréquences m/m+1 et calcule
une constante asymptotique dépendant du reste pour la D-optimalité.
Ainsi ni les classes de restes, ni l'annulation du premier ordre, ni le
calcul d'une constante d'arrondi ne sont des nouveautés en soi.

Comparaison propre au labo : IG fait varier avec q une relaxation tensorielle
sous degrés couplés ; FX calcule son énergie inverse et construit des graines
entières. Le q^-3 absolu et le q^-4 relatif sont liés à cette normalisation.
Cette différence d'énoncé ne suffit pas à établir une nouveauté.

## Dépendances déjà auditées et limites

L'audit `round19.md` a identifié la c-optimalité sous contraintes chez
Sagnol, arXiv0912.5467v3, §4.2/théorème4.3, y compris la condition d'image
pour les matrices singulières. Le dual linéaire d'un test inverse de FX est
un usage de ce type d'outil connu. Les références de couplage et de variance
scalaire de ce même audit restent pertinentes.

La réponse Claude emploie les noms Gauss–Radau et Hoffman sans texte primaire
consulté. Ces attributions précises ne sont pas adoptées : QC donne des
preuves élémentaires autonomes. Le cas d'égalité discuté dans la réponse
brute a été corrigé dans QC.5 et dans la revue de session.

Aucun texte identifié dans cet audit borné n'a été vérifié comme couvrant
exactement la famille et la formule FX. Ce constat n'établit ni nouveauté,
ni impossibilité de couverture, ni importance majeure. Les sources dont
seul un résumé était accessible ne sont pas comptées comme textes audités.
