# Commandes reproductibles P01L49

Base :ebd85d694392fc50bc77bbbf3f95617ffe5516bc. Répertoire :racine du dépôt.
Python standard/Fraction,un calcul à la fois,chaque processus avecalarme530s.

| Commande | Rapport | Résultat |
|---|---|---|
| `python3 experiments/round49_p01_certificate/check_domains.py` | domain_verification.json | PASS1,787s,17simplexes,14sommets,4mutations |
| `python3 experiments/round49_p01_certificate/build.py` | certificate.json | PASS86,723s,813960coefficients |
| `python3 experiments/round49_p01_certificate/check_certificate.py` (première version) | failures/wrong_order_closed_margins.* | Arrêt par assertion de support avant vérification de coefficients |
| `python3 experiments/round49_p01_certificate/check_certificate.py` (corrigé) | verification.json | PASS90,747s,24identités,527faces,25+4mutations |
| `python3 experiments/round49_p01_certificate/freeze_manifest.py` | manifest.json | Empreintes des sources,rapports,preuve et dépendances |
| `python3 experiments/round49_p01_certificate/check_certificate.py --baseline` | sortie standard | Contrôle de l'inventaire gelé |

Le constructeur local utilise les différences de paires40 ;le contrôle
reconstruit les comptes45 etcompare chaque carte au rapportroot
`experiments/round49_p01/corrected_full.json`. La conversion directe Pascal,
l'inverse etles évaluations rationnelles ne réutilisent pas la construction
des coefficients. Le contrôle complet rejoue la géométrie etses mutations.
Écrire les nouveaux rapports dans/tmp via--output après le gel.
Aucun fichierroot,round49_p01,ML49 oulot≤48 n'a été modifié ;aucun commit,
nouveau sous-agent,solveur flottant ourecherche IG réalisé.
