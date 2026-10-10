# Boucle 21 — profils centraux et recherche de fuite

Le résultat général de ce lot est CP dans
[proofs/variance_escape.md](../../proofs/variance_escape.md). La faisabilité
entière d'un profil central est exactement décrite par des congruences,
des bornes individuelles et les sommes centrées par mode et sur les sommets
hauts. Le constructeur glouton réalise les deux couches séparément.
L'outil binaire est attribué à Gale1957, §3, pp1079–1082 ; aucune nouveauté
de ce critère ou de son glouton n'est revendiquée.

CP remplace le quantificateur d'existence d'une graine dans IG par une liste
explicite de conditions et donne la période suffisante
P_deg=lcm(den(uL),den(uH)). Exemples hors du régime h=0 :
m4,T3,r1 passe de P0=27 à P_deg=3 ; m5,T3,r2 de108 à9 ;
m6,T5,r3 de810 à5. Il ne s'agit pas de périodes minimales certifiées.

Le certificat profile_feasibility.json contient **85 profils**, **170
réalisations**, **56 couches génériques**, **7 rejets** et **7 exemples de
période**, dont6réductions strictes. Le vérificateur indépendant recompte
**8369 cellules**, jusqu'à q=904 et une masse de4522labels. Construction
0,371s, vérification0,092s. Les cas frontières comprennent couche inférieure
de masse nulle, k=0, k=T−1, h=0 avec masse supérieure constante, un profil
non minimal VP et un décalage fixé de taille100. Les rejets distinguent les
contraintes de centrage, d'intégralité et les degrés complémentaires négatifs
qui ne se réparent jamais quand h=0.

Un audit distinct rejette8altérations, dont un échange de cellules qui
préserve toutes les marges et le support central tout en changeant le profil.
Deux contrôles positifs passent. Le parent a en outre vérifié exhaustivement
les fibres finies sur13cas et59911multisets, dans son propre lot round21 ;
cette vérification n'est pas attribuée au constructeur du présent lot.

## Reproduction des objets exacts

Les archives restent conservées ; produire les nouveaux fichiers ailleurs :

```bash
python3 -B experiments/round21_escape/build_profiles.py /tmp/fresh-profile-feasibility.json
python3 -B experiments/round21_escape/verify_profiles.py /tmp/fresh-profile-feasibility.json
python3 -B experiments/round21_escape/build_bounds.py /tmp/fresh-exact-bounds.json experiments/round21_escape/ternary_new.jsonl --exact-only --limit 20
python3 -B experiments/round21_escape/verify_bounds.py /tmp/fresh-exact-bounds.json
python3 -B experiments/round21_escape/audit_checks.py
```

Le certificat CP a l'empreinte SHA256
fff088f5150828152ff47e80f9f75d2621f342f5ea0f41dfc8fc49fa5f7050f2.
Les deux constructeurs produisent des octets déterministes, sans durée ni
chemin de sortie dans le certificat. Leurs vérificateurs n'importent aucun
constructeur, optimiseur ou ancien solveur.

## Recherche bornée : résultat négatif conservé

Aucun contre-exemple de fuite au PROFIL MINIMAL n'a été certifié.

- T=3,m=7..12,r<=m/2 :585profils,263atteintes scalaires,190faces AC vides
  et132obstructions propres ;132optimisations,219,695s. Les190faces AC vides
  de ce lot n'ont PAS été traitées sur leur vraie face minimale.
- T=4..5,m=6..8,r<=m/2 :532profils,425atteintes scalaires,52obstructions
  propres et55faces AC vides ;107optimisations,118,104s. Les55faces vides
  ont été remplacées par la vraie face argmin_P V, obtenue par LP exact.
- Les12types à face AC vide de round19 avec r<=m/2 ont aussi été traités sur
  leur vraie face minimale ;12optimisations,2,742s.
- Les deux contrôles préliminaires m5,T7,r2,q6 et m6,T3,r3,q0 ont également
  échoué à produire une fuite, en0,136s et3,714s respectivement.

Aucune optimisation n'a échoué techniquement dans ces trois balayages.
L'oracle linéaire rationnel sur tout P et celui de la face ont la même valeur
aux derniers vecteurs testés. Cela fournit des encadrements exacts ; cela ne
prouve pas l'égalité des deux minima quand leur largeur reste positive.
Les phases numériques de découverte utilisent des flottants standard Python,
explicitement séparés des vérifications rationnelles. Aucune impossibilité
générale ni couverture exhaustive du générateur de paramètres n'en est déduite.

Le fichier exact_bounds.json extrait20cas où la largeur est EXACTEMENT0 :
un témoin rationnel sur la face et des potentiels duals couvrant toutes les
orbites centrales prouvent le minimum GLOBAL d'énergie. Construction0,138s,
vérification indépendante0,059s. Ces20certificats ne remplacent pas un théorème
général sur tous les profils minimaux. Ils certifient la direction opposée
à la fuite pour leurs paramètres seulement.

Commandes exactes exécutées pour la découverte, chaque processus borné590s :

```bash
python3 -B experiments/round21_escape/search.py experiments/round21_escape/higher_scan.jsonl --case higher --iterations 100
python3 -B experiments/round21_escape/search.py experiments/round21_escape/commensurate_scan.jsonl --case commensurate --iterations 100
python3 -B experiments/round21_escape/scan_minimal.py experiments/round21_escape/ternary_new.jsonl --min-m 7 --max-m 12 --iterations 150
python3 -B experiments/round21_escape/scan_actual.py experiments/round21_escape/actual_faces.jsonl --iterations 150
python3 -B experiments/round21_escape/scan_stronger.py experiments/round21_escape/higher_new.jsonl --iterations 80
```

Les trois premières utilisaient la version conservée dans search_v1.py ;
search.py a ensuite reçu la sélection de la vraie face et l'exposition de la
base LP, sans effacer ces archives. Les journaux complets et les paramètres
sont conservés. search_summary.json détaille aussi les largeurs rationnelles
et les cas d'égalité exacts. Un seul processus de calcul de ce sous-agent a
été actif à la fois ; aucun processus ne reste lancé.

## Notes de session et portée

Le lot a d'abord recherché une fuite sur la face AC, puis a distingué cette
face éventuellement vide de la vraie face argmin_P V, toujours non vide.
Cette recherche a conduit au critère constructif CP. La réduction de période
est une conséquence analytique de CP et IG ; les tests finis ne l'établissent
pas seuls. La nouveauté, la portée majeure et la formalisation compilée
restent non établies.

Le contrôle automatique a rejeté la création de
proofs/central_profile_feasibility.md, hors du périmètre de fichiers initial
du sous-agent. La preuve a été rédigée dans proofs/variance_escape.md, chemin
déjà autorisé, et le parent a retenu ce nom. Aucun chemin rejeté n'a été écrit.
Aucun fichier antérieur, README,STATE,registre ou commit n'a été modifié par
ce sous-agent. Pas de push, publication, contact, paiement ou nouvelle licence.
