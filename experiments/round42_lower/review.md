# Revue finale LP42

Résultat acquis : sous le contrat des supports bas1000/P10 etπ0/p00,
une stationnarité éventuelle exigeλ>1/2 et C(1)<0 ; elle ne peut avoir
qu'une racine simple dans(0,1). LD42 exclut D=0. Les masses nulles,
supports contenus, deux ordres, collisionν=λ à support contenu et
complément exact1110 sont explicités. Aucun support n'est fermé.

## Vérification exacte ciblée

Le constructeur utilise les différences de paires40. Le checker utilise
les produits extérieurs39 et reconstruit tous les coefficients. Chaque
conversion affine/Bernstein a une identité inverse ; la restriction
binomialeλ=Z/2 en a une seconde. Le bordλ=1/2, absent du premier
diagnostic d'intervalle, est vérifié explicitement et aussi reconstruit
directement avant substitution affine.

| Domaine | Cartes | Coefficients originaux | Négatifs j=6 | Temps checker |
|---|---:|---:|---:|---:|
| π0,s−1 | 4 | 167580 | 266 | 22,703s |
| π0,s+1 | 4 | 167580 | 261 | 10,948s |
| p00,s−1 | 20 | 837900 | 353 | 120,412s |
| p00,s+1 | 14 | 586530 | 679 | 61,906s |
| Total | 42 | 1759590 | 1559 | 215,976s |

Toutes les tranches j<6 sont non négatives et la tranche j=0 est
strictement positive sur les profils permis. La restriction inférieure
a1476741coefficients positifs et282849nuls, aucun négatif. L'audit
exhaustif des31faces par carte établit la stricte positivité à l'intérieur
et aux deux extrémités. Les96mutations scientifiques sont rejetées ;
le replay ajoute3mutations distinctes de manifeste.

Le premier checker a rejeté tuple/liste après JSON ; l'échec est conservé
dans serialization_failure.json. La correction ne change ni coefficient
ni fichier de certificat. Le contrôle complet a ensuite été relancé.
Le constructeur avait pris212,932s ; chaque expérience est sous550s.

## Réfutations et limites

La conjecture de positivité forte sur les domaines nécessaires est fausse.
Le témoin terminalc=0 trouvé par subdivision a motivé exactement six
perturbations entières, sans scan large. Le profilIG28/55 possède une
racine critique intérieure unique ; ses cinq résidus reconstruits
s'annulent exactement, maisν>1 et quatre masses dures sont négatives.
Les témoinsIGπ0etp00 sont aussi vérifiés par root à une valeur rationnelle
λ<1 avecC<0. Ils ne sont pas des selles.

Les représentations tentées du gap en queue et de deux bornes surRz
échouent ; ces échecs ne prouvent aucun signe réel négatif ni selle.
La prochaine obstruction doit traiter la racine unique surλ>1/2,
C(1)<0, avec dominance et masses reconstruites. Aucune
irrationalité globale, rationalité générale, nouveauté ou formalisation
compilée n'est revendiquée.
