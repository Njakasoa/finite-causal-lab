# Revue interne indépendante du manuscrit 0.5-local — 13 octobre 2026

J'ai relu en lecture seule `manuscripts/degree_six/main_v0_5.tex`, les
scripts `prepare.py`, `compile_wsl.py`, `verify.py` et le rendu PDF déjà
produit dans `attempt002`. Aucune source ni script n'a été modifié pour cette
revue ; je n'ai lancé aucune compilation PDF ou Lean. Le source final est
`ee1b77cfd0fc36202bfbeadaf523ad3c2590e9b090cba0bbe3b33758648e118b`
(SHA-256), et le PDF de `attempt002` est
`446ddcb16bf9ef714601cf4edae06cffc448c26bd0256cbd8cff18d1c648b732`.

## Correspondance au certificat Lean G029

La section de couverture présente correctement **G029 : 322 modules,
2020 déclarations auditées, dont 156 nouveaux théorèmes**. Elle distingue
les 310 modules et 466 entrées de G028 conservés des douze nouveaux modules
recompilés ; elle ne revendique pas une recompilation des 310 anciens.
Les dix nouveaux identifiants Lean insérés dans le tableau appartiennent
tous à l'audit G029 ; les 47 identifiants du tableau sont uniques et audités.
La mention G029 figure dans le source et dans le PDF final. Le certificat
G029 examiné a l'empreinte
`1352a39d5960144e1e65d1c8cd1fd46ce552205af13e6200c1cc7c3417d9acbd`.

La formulation de NP53.1 dans le statut et le tableau respecte sa signature
compilée : profil D6 réellement CP éventuel sur une classe résiduelle non
vide, couplage `Coupling.Feasible`, racine D6 et égalité énergétique
`Coupling.energy B δ = pencilEnergy θ` explicites. Le corps porte bien sur
les **4096 cellules spatiales** `B_e`, non sur une hypothèse d'algébricité
des cellules par couche. L'inclusion de `ℚ(E*)`, l'existence d'une cellule
irrationnelle et la divisibilité par six sous algébricité de toutes les
cellules sont les trois conclusions du wrapper. Le manuscrit laisse ouverte
dans ce module la réalisation du degré minimal par un témoin particulier.
Le théorème analytique `thm:field` et sa preuve de 0.4 sont conservés
intacts ; le texte ajouté indique clairement la portée conditionnelle de
la formalisation.

Les passages GH disent que la vraie norme sur les modes indépendants et le
témoin CP normalisé sont compilés, mais que l'égalité spectrale requiert
encore une racine stationnaire positive ; son existence, la réduction du
minimum relaxé général, FCL-071 et FCL-072 restent ouvertes. Le manuscrit
ne transforme pas ces résultats conditionnels en théorème opérationnel
général. Il sépare de même la borne compilée
`κ/den(x)^6` de la conséquence en `N^{-270}`, qui suppose encore la borne
de hauteur explicite `den(x) ≤ 2025(4N)^45` pour les vraies énergies finies.
La constante explicite du théorème analytique de hauteur, le liminf strict
des rayons entiers et le résultat Presburger complet sont annoncés comme
ouverts en Lean.

## Intégrité du texte et du rendu

J'ai comparé les environnements protégés de 0.4 et 0.5 : les **14 énoncés
mathématiques et 13 preuves** sont identiques octet pour octet dans ces
environnements. La bibliographie contenant **15 références** est identique.
Les 57 labels du source 0.5 sont distincts, et tous les `\ref`/`\eqref`
renvoient à un label présent. Le script `prepare.py` final reproduit
en mémoire exactement le source 0.5 depuis le 0.4 gelé et G029 ; le
nouveau contrôle dans `verify.py` exige désormais cette égalité. La
correction finale de notation `\Q(B_e:e\in[16]^3)` est ainsi reproductible.

Le PDF `attempt002` provient du source final : les empreintes du snapshot,
du PDF et du journal correspondent à `compilation.json`, avec code retour
zéro, outil Tectonic épinglé, `--untrusted`, `--only-cached`, sans commande
shell échappée ni publication. Le texte extrait contient les passages G029,
NP53.1, GH/FCL-071/072 et les réserves sur hauteur, rayons et Presburger.
Le rendu compte **25 pages**, contre 24 pour 0.4 ; chaque page contient du
texte, aucun `??` ou caractère U+FFFD n'apparaît et aucun span extrait ne
dépasse la page selon le contrôle des boîtes. Le journal ne signale ni
caractère manquant, ni référence indéfinie, ni commande TeX inconnue. Il
conserve de petits avertissements typographiques : une boîte `Overfull`
de 3,97 pt vers les lignes 661–662 et trois `Underfull` dans la
bibliographie, répétés par les passes Tectonic. Je n'en déduis pas un
défaut scientifique ou une perte de texte ; la page 21 a aussi été relue
visuellement par le responsable du lot.

La première compilation `attempt001`, réussie sur l'ancien SHA `f41c…`,
reste conservée. Elle précède la correction de la notation du corps ; le
rendu final et cette revue portent sur `attempt002` et le SHA `ee1b…`.
`verify.py` requiert cette revue avant de copier le PDF et d'émettre son
rapport de validation ; ma revue ne remplace pas ce contrôle final.

Je ne relève pas de divergence bloquante entre le manuscrit 0.5, les
signatures G029 citées et les limites scientifiques annoncées. L'audit
d'antériorité reste borné et aucune priorité historique nouvelle n'est
établie par cette synchronisation.
