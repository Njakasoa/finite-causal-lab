# Contrelecture79 — critères résolus et continuation

Statut : `FROZEN_AUTHORIZED_ANALYTIC_DEGREE_REVIEW79`. Feuille distincte de78 ;
aucun fichier78 modifié, aucune expérience, aucun calcul symbolique ou numérique
propre. Les critères ci-dessous sont résolus par la contrelecture analytique ;
leur portée conditionnelle reste celle de `review.md`.
La preuve stable du constructeur est lue dans `experiments/round79_reduction/` ;
les sept critères sont traités dans `review.md`.

## Portée et quantificateurs à conserver

Fixer d'abord le contrat IG/CP/PB : un encodeur et un transducteur communs,
action avant observation, label seulement initial, m états persistants,
horloge externe, aucune graine persistante gratuite. Fixer le profil entier
CP canonique A2/S1 à huit populations positives et c,h>0. Étudier seulement
les quatre supports doux déclarés113/161/164/165, un contexte dur SP51, et
hard1000 strict : x>max(z,u)>0, w>0. Les masses peuvent être nulles ; toutes
les colonnes déclarées restent exposées par le même dual de leur couche.

Une borne conditionnelle sur cette strate ne prouve ni existence, ni
exhaustivité de tous les motifs, ni borne universelle de degré pour CP.
Il faut distinguer l'algébricité d'un point isolé, l'existence d'un témoin de
petit degré dans une famille plate, et l'algébricité de tous ses représentants.

## Sept obligations de preuve

1. Reconstituer les noyaux de marges et les coûts bruts, puis justifier leur
   transfert après projection physique. Les quatre variations contrôlées
   sont2zy,2zY,2z(y-w),2z(y-w), avec Y=y-x+z+u-w ; signes et facteurs
   non nuls doivent être exposés, non seulement testés sur un exemple.
2. Construire le polytope des seules masses, à coefficients rationnels,
   pour(θ,τ). Son image enθ doit être vide ou un intervalle fermé rationnel,
   singleton compris. Ne pas attribuer cette propriété à l'ensemble déjà
   filtré par stationnarité, branche et coûts réduits : ces filtres dépendent
   des potentiels et peuvent produire un ensemble différent.
3. Sur W=kerℓ, l'identité de coût doit annuler identiquement la variation
   douce de forme quadratique. La polarisation donne G(θ) indépendant deτ.
   Pour chaqueθ dans l'image marginale, choisir unτ marginalement faisable
   suffit à appliquer SG77 puis à obtenir G(θ)>0, frontières comprises.
   Une solution particulière rationnelle non positive sert au calcul de G,
   mais n'est jamais présentée comme le transport physique justifiant PD.
4. Dériver le système restreint4D et Cramer : det G de degré≤4,
   numérateurs de degré≤3, numérateur critique de degré≤6. Justifier
   séparément la stationnarité complète : la stationnarité sur W laisse
   un résidu normal, et la variation douce envoie v∈W surκz∇ℓ,κ≠0.
   Avec z>0, cela reconstruitτ de façon unique dans le corps deθ.
5. Traiter le cas critique plat sans confondre les quantificateurs. Dans
   le cadre générique, v est rationnel constant,τ affine rationnel enθ ;
   s'il existe un point admissible, l'intersection des contraintes linéaires
   de masses et de prix permet un témoin rationnel. Cela n'oblige pas tous
   les représentants d'une famille optimale continue à être algébriques.
   Voir ci-dessous la contradiction supplémentaire dans la branche stricte.
6. Aux bords et singletons, conserver les circuits issus de l'exposition
   intégrale du support déclaré. L'absence de direction de déplacement
   admissible n'efface pas une identité de coûts tendus ; une assertion
   d'Euler intérieur ne doit pas lui être substituée.
7. Racine critique et stationnarité ne suffisent pas à un optimum : vérifier
   masses, branche et tous les coûts réduits de chaque couche. Les prix
   libres doivent rester existentiellement quantifiés dans leur polyèdre
   complet. Un polyèdre non vide défini sur un corps réel K admet des prix
   dans K ; des prix réels arbitrairement choisis peuvent avoir un degré
   différent. En rang5 indépendant, conserver explicitement l'intervalleζ.

## Observation manuelle sur le cas plat

Avec qh=xy+zu-εh x²-Lh xw, la variation dure envoie v sur un facteur
rationnel non nul fois

    (y-2εh x-Lh w, x, u, z, -Lh x).

La platitude de l'énergie restreinte implique que ce vecteur est normal àW.
Pourℓ=y ouℓ=y-w, les composantes en z/u imposent u=z=0. Pourℓ=Y, la
composante en y fixe le multiplicateur puis celles en z/u imposent u=z=x.
Ces alternatives sont incompatibles avec x>max(z,u)>0. Cette dérivation a
été transmise à aligned78 puis intégrée au §6 de sa preuve stable, avec
les facteurs énergétiques vérifiés dans son contrôle unique. Aucune assertion de nouveauté historique.

## Continuité79

La preuve stable a reçu un avis favorable dans `review.md`. Garder
distincts : preuve analytique, contrôle exact du constructeur lu mais
non réexécuté par le relecteur, portée causale, et
formalisation compilée absente. Avant toute conclusion globale, exiger le
raccord exhaustif des motifs et des frontières de populations, qui ne
résulte pas de cette seule projection4D. Ne modifier aucun gel78.


Gel autorisé explicitement par la racine après confirmation des trois sources
finales par aligned78. Aucun nouveau calcul ; le manifeste est écrit en dernier.
Aucune écriture ne suit l'annonce du gel.
