# Round63 — marges et stationnarité des cartes pure cube

Base : f69554e. Travail indépendant Sol6.1Max, fichiers propres de ce dossier
seulement. Les fichiers gelés≤62 n'ont pas été modifiés.

Résultat : exclusion uniforme de218 et219, pour les deux signes, sous les
hypothèses strictes de potentiel et de point-selle définies dans
[uniform_obstruction.md](uniform_obstruction.md). Les masses nulles et les
Laplaciens singuliers sont admis. La réalisation CP n'est pas nécessaire à ces
deux exclusions.

L'ingrédient est [ST63](singleton_bound.md), la borne u/X≥(p+q)/(3q) issue
de l'étendue exacte X des compagnons A du singleton bas. Le certificat exact
couvre les quatre domaines continus : 83simplexes, 664664coefficients de
Bernstein non négatifs, 2573faces et quatre mutations rejetées. Il passe en
28,461s sur cette machine. La conversion inverse et la couverture géométrique
sont contrôlées indépendamment dans ce dossier ; la substitution affine et la
substitution ST ont aussi été reconstruites séparément par root.

[integer78_notes.md](integer78_notes.md) établit en outre que78,s=−1 impose
r≥4 pour tout profil CP : r=3 force un unique profil à huit populations
positives, impossible par la congruence6Q≡10(mod9). Ce lemme fournit la
coupure q≤1/4 de la preuve78 root ; il ne rejette pas les profils abstraits
non CP. [coverage.py](coverage.py) contrôle aussi la géométrie de78± et cette
coupure explicite.

Le contrôleur est `check.py --output PATH`, utilisable directement ou par
`python3 -B -m experiments.round63_margins.check`. La sortie gelable est
`verification.json`. Les fichiers `probe_closed.py`, `audit_strict.py` et leurs
sorties restent des diagnostics de découverte ; leur statut initial est
conservé. [errors.md](errors.md) garde les échecs et corrections.

Preuve analytique, vérification exacte et découverte sont distinguées ; aucune
formalisation compilée ou nouveauté historique n'est revendiquée. Ce dossier
ne démontre pas la couverture H0∪H1 ni une borne universelle de degré12.
La borne générale établie demeure32.
