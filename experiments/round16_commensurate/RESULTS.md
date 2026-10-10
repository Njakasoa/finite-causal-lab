# Certificats combinatoires commensurables — boucle seize

10 octobre 2026. Bibliothèque standard Python, fractions exactes ; aucune
dépendance au checker ou à src. Cette archive vérifie les objets finis
de la preuve CG ; elle ne compile pas cette preuve et ne revendique
aucune priorité.

## Commande et résultat

```text
python3 experiments/round16_commensurate/build.py --output-dir NEW_DIRECTORY
```

Le répertoire doit être nouveau ; le constructeur refuse un chemin
existant avant toute écriture. Le script lance un seul processus, avec
alarme de 590 secondes. Aucun autre calcul n'a été lancé simultanément
par cet agent.

La génération conservée dans `archive/` a terminé en **0,01043 seconde** :

- 20 cas demandés et construits, aucun échec ;
- 103 cellules dominantes, 56 cellules inférieures et 114 supérieures ;
- 170 labels dans les graines, 556 sommets ;
- 3 cas exacts f=0, 8 cas M impair, 3 cas M pair et t0 pair,
  6 cas M pair et t0 impair.

Les paramètres sont conservés dans le manifeste, dans cet ordre :

```text
(m,T,r):
(2,4,1), (2,6,1), (2,8,1), (2,10,1),
(3,3,1), (3,3,2), (3,9,1), (4,4,1),
(4,4,2), (4,8,1), (5,5,1), (5,5,2),
(5,10,1), (6,6,1), (6,3,2), (8,4,2),
(8,4,4), (9,3,3), (10,5,4), (12,8,3).
```

Le fichier `failures.json` est la liste vide. Les exceptions éventuelles
par cas seraient conservées, avec paramètres et message ; un timeout
interrompt la boucle de calcul. Les fractions utilisent exclusivement
la représentation canonique `str(Fraction)`. Seuls les timings sont
flottants. Les certificats sont déterministes ; le manifeste varie
uniquement dans son champ timings pour un code inchangé.

SHA256 de `archive/certificate.json`, 137 983 octets :

```text
30ce063239e46a9b7b071499f9ccb48c588e821304da0ae9f8ba31080c545d10
```

Le manifeste conserve aussi les empreintes du constructeur et de
`failures.json`. Le contrôle indépendant et la reproduction de ces
octets relèvent des outils séparés du parent ; ils n'ont pas été
remplacés ici par une deuxième implémentation du même constructeur.

## Objets certifiés

Le modèle stocke les paramètres m,T,r puis g,M,R,d de la réduction
arithmétique, k, rho, D, f, t,t0,j et la graine compacte q0=D+1.
Les états hauts sont explicitement indiqués : sous l'index c*M+a,
ils satisfont a<R. Ils ne sont pas supposés être les derniers indices
du bloc d'états. Les ensembles négatifs sont donnés séparément pour
chaque mode.

Le tenseur dominant B est comprimé par cellules et multiplicités.
Ses marges valent1. Chaque cellule positive possède exactement k états
hauts et j états négatifs. La correction de parité se lit dans les
décalages de chaque bloc et dans les tailles d'intersection hauts/négatifs.

Les graines des couches k et k+1 sont elles aussi comprimées. Leurs
degrés à chaque sommet et leurs nombres d'incidences hautes par mode
sont conservés. La construction découpe des fenêtres CONTINUES par
colonnes modulo le nombre de lignes ; elle attribue ensuite les états
selon les degrés prescrits.

Le profil delta=f-indicatrice(négatif), son carré de norme, le vecteur
L_B delta et la constante quadratique sont calculés exactement.
Le certificat stocke le produit laplacien sans développer sa matrice.
L'égalité L_B delta=T delta fournit

```text
Phi(B,delta)=f(1-f)/(2T²).
```

Quelques constantes du tableau :

| Paramètres (m,T,r) | f | Constante |
|---|---:|---:|
| (2,4,1) | 1/2 | 1/128 |
| (2,8,1) | 1/2 | 1/512 |
| (2,10,1) | 0 | 0 |
| (3,3,1) | 1/3 | 1/81 |
| (5,5,2) | 4/5 | 2/625 |
| (6,6,1) | 2/3 | 1/324 |
| (12,8,3) | 1/4 | 3/2048 |

## Dépendance analytique et limite de ces témoins

Le théorème `proofs/commensurate_integer_gap.md` prouve la limite
q³(M_q-lambda_q)=f(1-f)/(2T²) pour tous q tendant vers l'infini avec
m,T,r fixés et m divisant Tr. Il repose sur la minoration variationnelle,
la structure éventuelle ES et une régularisation connexe à epsilon
rationnel FIXÉ avant la limite en q.

Les graines et B certifiés ici sont les objets combinatoires nécessaires
à cette preuve. On ne prétend PAS que la suite sans régularisation
A0+(q-q0)B atteigne automatiquement cette constante : la limite B peut
être réductible et IV contient un contre-exemple à cette inférence.
Les certificats ne contiennent pas de probabilités, de noyaux optimisés
ou de matrices laplaciennes complètes. Ils ne remplacent pas les
arguments universels de GH, ES, IV et CG.

