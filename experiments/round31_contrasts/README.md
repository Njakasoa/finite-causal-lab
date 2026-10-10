# Boucle31 — Ordre global des contrastes

Base972ab45, un seul calcul de découverte sur une seule classe nouvelle.
Standard Python/Fraction, un processus de calcul à la fois, alarmes460s.
Aucune modification d'anciens fichiers, aucun commit.

La preuve est `proofs/global_contrast_order.md`. La question universelle
x≤u,z≤w reste ouverte. Le résultat exact principal est l'échec d'un
ordre des résidus conditionnels couche par couche à un véritable optimum
global. Une borne générale0≤g≤1/(T−1) et le vrai sous-gradient PB sont
démontrés séparément.

Le générateur `build.py` peut importer les anciens outils rationnels.
Le checker `check.py` ne fait aucun import du dépôt, n'utilise aucun
optimiseur et reconstruit les populations CANONIQUES, les28orbites,
marges, stationnarité, duals, CP, connexité et rangs. Il rejette16mutations.
`reproduce.py` vérifie les empreintes puis régénère séquentiellement
certificat, vérification et extraction des archives dans un dossier temporaire.

Commande de reproduction depuis la racine :

```
python3 -B experiments/round31_contrasts/reproduce.py
```

La découverte FW et ses apparentes violations, ainsi que la fermeture
exacte rejetée à deux hyperplans, restent conservées. Elles ne sont
jamais présentées comme des contre-exemples à l'ordre faible.
