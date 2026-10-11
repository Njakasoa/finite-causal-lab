# Session62 — recherche pure cube après le jalon61

Base73d8243, documents d'orientation relus, historique préservé. Objectif
majeur actif. Sol6.1Max réutilisé dans round62_pure_cube ; root possède
round62_search et les fichiers de suivi. Claude56 reste terminé en erreur
API de sortie, sans résultat mathématique ; aucune relance ni nouvel envoi.
Aucune limite de durée Claude n'est introduite. Chaque expérience Python
est bornée par signal540s ; moins de quatre processus de calcul simultanés.

## Résultats root au checkpoint

- Découverte numérique :120profils CP,480cartes,152racines numériques,
  aucun candidat admissible. Paramètres, graine62001, erreurs et sorties
  conservés dans round62_search/projected.py et projected.json.
- Contrôle exact fini : les120classes CP et la couverture des quatre cartes
  sont vérifiées ;450cartes à marges impossibles,30cartes restantes exclues
  par subdivision Bernstein rationnelle. Aucun zéro du déterminant sur
  l'intervalle pertinent dans ces30cas. Pas de racine flottante utilisée.
- Audit de domaine : quatre faux positifs de faisabilité pour78,s−1 sont
  détectés. L'inégalité manquante est α+3ρ+s/r≥2. L'élimination symbolique
  de φ donne28facettes exactes ; la correction concorde sur480cartes.
  Le diagnostic initial reste archivé, sans remplacer son résultat d'échec.

Commandes exécutées :

```
python3 -B -m experiments.round62_search.check_finite
python3 -B -m experiments.round62_search.audit_facets
python3 -B -m experiments.round62_search.eliminate_soft_mass
python3 -B -m experiments.round62_search.audit_facets --corrected
```

Le contrôle fini a été renforcé après son premier passage par la vérification
explicite des congruences CP et de l'unicité des480cartes. Le second passage
est favorable en6,890s. Comparaison corrigée favorable en6,605s.

## Obligations encore ouvertes

Sol construit un polynôme tangentiel universel pour tenter de fermer les
quatre cartes, sans diviser par un déterminant possiblement nul. Le signe
sur un lot fini n'est pas une preuve sur le domaine continu des paramètres.
La couverture universelle par H0∪H1 reste ouverte, avec d'autres branches
que les quatre cartes pure cube. La borne universelle32 et le degré6
certifié restent inchangés. Aucune nouveauté ou portée majeure annoncée.
Le raccord final du lanceur, les empreintes finales et la contre-revue
seront ajoutés après gel des fichiers scientifiques.

## Résultat uniforme79 et contre-vérification

La tentative G universel sur la relaxation continue échoue ; les signes
négatifs sont conservés dans le dossier Sol. Ils n'établissent aucun
optimum admissible. Une autre voie ferme la carte79 : combinaison des
marges pour s−1, réduction entière à trois familles pour s+1. Les deux
familles d3 sont conservées malgré une masse douce nulle.

Ga>0 sur les trois familles contredit la stationnarité sans inversion.
Root reconstruit le polynôme depuis PC52 via864évaluations rationnelles
et des bornes de degré prouvées avant interpolation : il s'agit d'une
identité polynomiale, pas d'une inférence de signe sur grille.
Les256coefficients Bernstein coïncident avec ceux de la dérivation Sol ;
248positifs,8nuls, et les blocs de profil garantissent un signe strict
sur0<z/x,u/x<1. Rejeu root uniforme favorable en4,142s.

Le registre passe à236affirmations ; les234anciennes ne sont pas modifiées.
FCL235 reste le contrôle fini, FCL236 est l'exclusion uniforme de la carte79.
Les trois autres cartes restent ouvertes pour les deux signes. Le jalon
ne prouve pas la couverture H0∪H1 et ne change pas la borne universelle32.

## Clôture scientifique et raccord

Les contre-revues analytiques sont favorables. Le contrôleur Sol reconstruit
les huit matrices génériques, seize directions de masses, le certificat79
et les couvertures des30cas finis. Il n'importe aucun module historique ou
root ; il lit les paramètres et intervalles rationnels archivés.
Les programmes de découverte ne sont pas relancés pendant la reproduction.
Le lanceur62 rejoue six contrôles scientifiques : quatre root finis/marges,
le contrôleur indépendant Sol et la reconstruction matricielle root79.

Le gel explicite Sol précède la lecture et le contrôle de son manifeste.
La validation réelle de l'affectation round_sixty_two dans reproduce.py,
les comptes de préservation et les durées finales sont consignés dans
reports/round62_validation.json. La suite415tests inchangée reste celle
exécutée au jalon45 ; elle n'est pas relancée ni présentée comme fraîche.
Aucun push, publication, contact externe ou nouvel appel Claude.
