# État reprenable — 10 octobre 2026

**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**
Aucune percée majeure ni priorité scientifique n’est déclarée acquise. Deux
familles infinies sont résolues analytiquement ; elles forment une contribution
candidate dans le périmètre audité. Ne pas marquer le goal achevé au seul motif
qu’un jalon ou les tests passent. Aucun blocage ni autorisation manquante.

## Résultats actuels

- Forme normale par partitions successives : tout transducteur à m états est
  dominé sur chacune de ses masses de mots constants par un transducteur dont
  l’état après émission est f_t(label). Preuve : `proofs/partition_refresh.md`.
- Mélanges statiques : supports disjoints et facteurs symétriques suffisants
  pour toute diagonale ; optimum uniforme explicite pour tous n,m,T.
  Preuve : `proofs/round2_candidates.md`.
- Mémoire dynamique : optimum exact pour n=m+1, tous m>=1,T>=2. Les ambiguïtés
  rare/plein sont réparties également ; les biais sont déterminés par une
  équation scalaire monotone unique. `proofs/one_missing_state.md`.
- Si T=mk+1 : t résout (m+1)t^(k+1)-(m-1)t-1=0 et
  E=1/(m+1)-(1-t)^T/(1+(m-1)t).
- Extension prouvée et relue n=m+2, tous horizons : un label ignoré, budget
  initial supplémentaire égal à deux ; `proofs/round3_notes.md`.
- Pour ces deux familles, mettre à jour la mémoire bat strictement toute
  mémoire latente fixe dès m>=2,T>=3 ; cas m=1 ou T<=2 sans gain strict.
- Une bijection causale transfère exactement les optima à l’interface révélant
  X puis répondant X+u mod n : UN Q pour TOUTES politiques adaptatives.
- n3,m2,T3 : optimum (13 sqrt(13)-41)/18 ; témoin rationnel47/144.
  n4,m2,T3 : optimum (17 sqrt(17)-55)/32 ; témoin rationnel17/36.

Ces preuves couvrent tous les noyaux joints émission/transition dépendant du
temps, avec préparation unique uniforme et horloge externe. Ni émission d’état
HMM à budget identique, ni stationnarité, ni compteur interne gratuits supposés.
La mémoire du test final n’est pas limitée. Aucune formalisation compilée.

## Vérification et provenance

`python3 reproduce.py` : PASS, **46 tests, 24 cas certifiés, 256 paires**.
Dernier temps total2,926s ; tests1,592s. Journal `reports/round2_validation.log`.
Les quatre archives de certificats se régénèrent à l’identique ; vérificateurs
séparés, arithmétique Fraction, manifeste de provenance contrôlé. Aucun
certificat ou manifeste n’est réécrit par défaut. Python3.12 standard seulement.

- Premier certificat : 6a1554f070c2943bc418e12132cfe2033f980423bf3b252345b1a32e6feb171e
- Témoin commutation : 6ef8e520cfaf4caa406f406da0255a6f2526e1c1cf64cc953f41abf9c53975db
- Contrôlé : dff06a7eab5d6af17cd18100c2f9068a9ae49de629d60be09b1dd6351566be39
- Étoiles : 576f74c35f3a8d8a6f2a10c6d93d95d2211f3a859ee71f227f5a4a57dbece904

Les recherches flottantes sont bornées, avec graines et limites archivées.
Les 1800 redémarrages généraux supplémentaires n’améliorent pas la construction
analytique ; les essais non guidés sont souvent médiocres. Aucun argument
d’optimalité ne repose sur leur échec. Les preuves sont relues par des agents
distincts de la même session, sans expertise externe.

## Audit et décisions

C3 reste l’unique cible principale. Le premier résultat à un état est désormais
relié pour tout T à la région diagonale de Kubjas–Rosen Th4.1 et Kahle et al.
Th4.1. Il est conservé comme contrôle, pas comme découverte.

`literature/round2.md` compare notamment rang non négatif approché, HMM/tenseurs,
Fliess1975, Wu–Noé2010 et Yang et al.2023. Ce dernier fournit un reset du dernier
symbole sous KL prédictive : c’est un précurseur structural direct à citer.
Les métriques, classes, initialisations et horizons diffèrent de la domination
TV finie et des formules du labo. Aucun antécédent identique identifié dans ce
corpus borné ; cela ne certifie ni priorité ni importance majeure. L’extension
n=m+2 est postérieure à cette boucle d’audit et nécessite un complément ciblé.

L’audit initial des huit sources demandées et du catalogue OpenAI reste dans
literature/. Commit catalogue consulté : fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb.
Deux manuscrits examinés partiellement ; aucune formalisation OpenAI compilée.

## Prochaine action précise

1. Conserver et auditer la contribution n=m+1/m+2, avec comparaison ciblée à
   Yang et al.2023 et aux projections L1 de modèles latents. Éviter une longue
   accumulation de sources sans travailler le problème.
2. Attaquer n=m+3, d’abord n5,m2,T3. Le coût de deux labels pleins confondus
   devient (m+2)/n<1 : l’étoile n’est plus imposée. À T2, m+1 labels pleins sont
   possibles ; cela invalide l’argument strict de saturation, mais pas à lui
   seul la formule prolongée. Ne pas transformer une preuve inapplicable en
   contre-exemple. Chercher une classification analytique ou un témoin exact.
3. Pour n,m arbitraires, exploiter la normalisation par partitions et le sac
   à dos initial. Le nombre de labels pleins est borné par le coût de coupure
   C_(m,2)(K)<=n ; sa suffisance à plusieurs temps n’est pas établie.
4. Si le résultat devient assez stable et distinct, envisager une formalisation
   ciblée. Lean/lake absents ; aucune installation globale autorisée, aucune
   branche quantique justifiée à ce stade.

## Dépôt et autonomie

Dépôt Git local isolé du parent, branche codex/first-milestone, sans distant.
Premier jalon au commit cedc528. Le nouvel instantané est donné par git log -1.
Patchs exportés dans reports/first-milestone.patch et reports/second-milestone.patch,
hors suivi pour éviter l’autoréférence. Aucun push, publication, contact, licence
ou planificateur ajouté. Aucun calcul de recherche laissé en arrière-plan.
Tous les changements locaux appartiennent au labo ; le Git parent est préservé.
