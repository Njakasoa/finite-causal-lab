# Complément d’audit OpenAI math — 12 octobre 2026

Instantané public : `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`.
La copie locale partielle contient les sources textuelles des manuscrits et
les énoncés comparateurs Lean. Ce complément préserve l’audit du11 octobre
(`reports/openai_math_audit.md`) et approfondit les familles140,373,374,
avec une lecture limitée de certificats087. Il ne prétend pas auditer les
719 manuscrits. Deux agents LunaMax ont lu séparément mémoire et transport.
Claude Opus 5.5 High a terminé une contrelecture de deux lemmes publics,
avec un timeout de 3 600 s. Les lemmes sont jugés corrects sous leurs
hypothèses ; aucun théorème externe global n’est certifié.

## Comparaison avec notre recherche

| Source primaire inspectée | Hypothèses décisives | Utilité et limite |
|---|---|---|
|140 : Memory and precision in noiseless Gaussian regression, introduction10–90, streaming37–95/135–195/271–325, endpoint9–63|Signal sphérique, lignes gaussiennes indépendantes non choisies, état fini, sortie depuis état terminal/indice d’arrêt, graine indépendante des données ; dimension asymptotique|Comptabilité des destinations d’un bloc et audit des graines. Aucune borne automatique sur notre transcript complet, accessible à une politique adaptative ; aucun coefficient IG importé.|
|140 : Posterior replicas, sections02-replicas34–81 et01-model-endpoint292–346|Lois des paires signal-message identiques, projection indépendante de toute leur loi jointe, corrélation totale finie ; fixation de graine pour succès moyen sous un prior|Lemme d’information conditionnelle et contrôle des quantificateurs. Il faut construire localement les répliques et justifier ces hypothèses avant de l’appliquer. Fixer une graine ne préserve pas automatiquement une garantie pour chaque préparation.|
|373 : Coulomb Monge, introduction15–48, proof85–105, splitting/local/infima|Mesure continue particulière, coût Coulomb, plans de la forme(Id,T2,T3)#μ ; support d’égalité imposé par un dual|Argument de capacité de branches. Les noyaux stochastiques peuvent partager les masses ; l’obstruction aux paires de cartes ne les exclut pas.|
|374 : Sharp One-Third Stability of Brenier Maps, introduction/finite_stability/moments|Source uniforme convexe continue, coût quadratique, applications optimales, métriqueW2|Analogie géométrique seulement. L’exposant1/3 ne se transfère pas à notre variation totale causale.|
|087 : sous-preuve scalaire/segments et trois scripts de certificat|Intervalles rationnels, contrôle fini, argument analytique entre nœuds et dans les queues|Patron pour de futures expressions non polynomiales. Bernstein et les certificats rationnels étaient déjà présents dans le labo ; aucune nouvelle exclusion issue de ces scripts.|

Les numéros de lignes et empreintes complets sont dans les deux dossiers Luna
et `experiments/round73/root_sources.json`. Les références au contexte local
sont ancrées au commit72 `bde6914caae6dc7b88d709ecbed919f12adcf691`, avant
l’ajout du présent jalon.

## Trois transpositions invalides réfutées exactement

`experiments/round73/check_transfer_guards.py` utilise Python standard et
Fraction, sans logarithmes flottants : les entropies dyadiques sont calculées
exactement en bits.

- Deux signaux peuvent avoir les mêmes marginales sans les mêmes lois avec
  le message. Avec S1=W bit uniforme et S2 indépendant, K=0,H(W)=1 et
  2I(S1;W)=2 bits : la version affaiblie du lemme serait fausse.
- Une matrice de succès3×3, nulle sur la diagonale et1 ailleurs, donne succès
  2/3 pour chaque signal sous une graine uniforme, mais chaque graine fixe
  échoue sur un signal. Elle préserve seulement le succès moyen sous le prior.
- Une application déterministe ne partage pas une source atomique de masse1
  entre deux cibles de masses1/2. Le noyau frais(1/2,1/2) réalise la cible.

Ces exemples ne réfutent aucun des lemmes publics correctement énoncés et
ne reproduisent aucun théorème gaussien ou Coulomb global.

## Contrelecture Claude terminée

Les identités d’information reposent sur les lois communes des paires
(signal, message), la finitude de la corrélation totale et l’indépendance
conjointe de la projection auxiliaire vis-à-vis des signaux et du message.
La version conditionnelle exige ces conditions après conditionnement.
Si un message dépend de l’état antérieur, celui-ci doit figurer dans les
données utilisées pour les répliques postérieures ; le prior obtenu peut
être non uniforme. Cette application par blocs reste à auditer séparément.

Le second argument fixe une graine pour le succès moyen sous un prior et
compte les états après padding. Il ne fournit pas une graine qui conserve
la garantie pour chaque signal. Cette distinction est directement illustrée
par notre deuxième contre-exemple exact.

La première tentative Claude n’a rendu aucun avis : son plafond de sortie
de 16 000 tokens a été atteint pendant la réflexion après 642,903 s. Une
unique relance du même prompt public avec le plafond de 128 000 a réussi
en 322,771 s ; aucun timeout. Réponse brute, paramètres, empreintes et tri
scientifique figurent dans `experiments/round73_claude/`. L’exemple de canal
binaire suggéré à la fin de l’avis reste conservé sans import scientifique.

## Suite concrète et portée

Pour un noyau K de margesμ,ν, la contrainte de capacité est
`∫_S K(B|x)dμ≤ν(B)`. Si un support certifié force K(B|x)=1 surS, alors
μ(S)≤ν(B). Dans nos modèles finis, ces inégalités de base sont déjà des
conséquences des marges. Une amélioration demanderait une combinaison avec
les contraintes de stationnarité ou de causalité, démontrée localement ;
ce n’est pas un théorème nouveau importé de373.

La famille140 ne permet pas d’ajouter une graine persistante gratuite à
notre simulateur. L’ordre reste : u_t choisi selon H_(t−1), puis y_t et
le nouvel état émis. Le contrat général fixe UN encodeurE versm états puis
UN transducteurQ pour toutes les préparations et politiques ; le label
initial disparaît aprèsE. L’horloge et l’observateur extérieur sont explicités.
L’état terminal du lecteur gaussien et notre transcript sont deux variables
différentes.

Aucun programme tiers exécuté, aucune installation, aucune compilation
Lean. Les fichiers de défis avec `sorry` sont des énoncés de comparaison,
sans conclusion sur la preuve séparée. Celle-ci n’a pas été compilée ici.
Le reproducteur087 demande SOURCE-MANIFEST.json, absent de l’arbreGit
épinglé examiné ; les scripts ont seulement été lus statiquement.

Le résultat72 reste inchangé : trente cartes mixtes ouvertes, dont vingt-six
horsH0∪H1 ;158 sans circuit, populations absentes et raccord global ouverts.
Borne universelle32 et degré maximal certifié6 inchangés. Aucun théorème
externe ne ferme un cas restant, aucune nouvelle priorité historique ou
percée majeure n’est établie. L’objectif majeur demeure actif.
