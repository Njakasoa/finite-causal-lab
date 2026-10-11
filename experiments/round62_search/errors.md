# Erreurs et pistes rejetées62

## Domaine de marges incomplet

Le domaine proposé pour la carte78 omettait α+3ρ+s/r≥2.
Quatre faux positifs exacts sont conservés dans facet_verification.json.
L'élimination symbolique confirme la correction ; la comparaison corrigée
sur480cartes passe. Un domaine élargi peut encore servir pour une preuve
de positivité, mais ne décrit pas exactement les marges admissibles.

## Mauvaise lecture root de la borne stationnaire renforcée

Dans un message de coordination, root a proposé k=(2p−q)/(9q) pour
b≥1−k(1+a), confondant le paramètre c de la preuve61 avec un nombre de
couches. Après relecture de t3_obligations.md61 et probe_tangent.py62,
le bon coefficient est k=(2l−r)/(3l)=(2q−p)/(3q).
La formule erronée n'a été introduite dans aucun calcul ni certificat.
Elle aurait rejeté à tort un point frontière du diagnostic tangentiel.
La correction a été transmise immédiatement à Sol. Aucune borne plus
forte n'est importée de ce raisonnement.
