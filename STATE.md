# État reprenable — 10 octobre 2026

**Premier jalon achevé.** L'objectif n'est pas une découverte revendiquée :
c'est une famille exactement résolue avec audit, réfutation, code, certificats
et revue contradictoire. Aucune poursuite automatique programmée.

## Résultats vérifiés

- `python3 reproduce.py` : **35 tests réussis**, 14 cas certifiés et 256 paires
  de tables examinées, régénération identique octet par octet, statut PASS.
- Dernière reproduction complète : **2,277 s** ; tests **1,345 s** ; générateur
  **0,424 s** ; vérificateur séparé **0,370 s**. Versions et logs archivés.
- SHA-256 certificat :
  `6a1554f070c2943bc418e12132cfe2033f980423bf3b252345b1a32e6feb171e`.
- Contrôle a/b/c : minimax un pas 1/2 sous initialisation coarse sans label.
- Conjecture minimax un état >=1/2 sans contrainte de préfixe : réfutée par 5/12.
- Théorème lectures répétées : optimum réel
  `epsilon_T=1/2-(1-2^(-1/T))^T`, T>=2 ; infimum rationnel non atteint,
  deux états donnent erreur zéro. Preuve générale analytique, non formalisée.
- Sous première marginale uniforme imposée, optimum un état 1/2.
- Séparation ouverte/adaptative et règle de composition corrigée avec mémoire
  d'adaptateur explicitement comptée ; aucun facteur uniforme en T pour feedback
  de deux états. 32/256 paires ont gain strict, ratio maximal 2 dans cet espace.

## Décisions et antériorité

Trois candidats seulement dans `literature/candidates.md`. C1 local/global connu ;
C2 comparaison de normes connues ; C3 minimax mémoire retenu. T=2 explicitement
couvert par Aaronson et al. 2013 et Ganardi 2022. Pivot interne à C3 vers T>=3 :
preuve obtenue mais audit du produit multipartite incomplet. **Nouveauté non
établie**. Garder la réduction produit lors de toute nouvelle recherche.

Catalogue OpenAI consulté au commit
`fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` ; deux manuscrits lus partiellement,
aucune formalisation compilée. Les huit autres points d'entrée et limites sont
documentés. Ni Lean/lake, ni installation de dépendances, ni branche quantique.

## Fichiers et commandes

Tous les fichiers de ce dépôt ont été créés pour le labo ; le dossier était vide.
Voir `README.md` pour navigation, `reports/claims.json` pour le registre,
`reports/validation.log` pour commandes terminées et sorties, `reports/review.md`
et `reports/literature_review.md` pour corrections. Aucune tâche de calcul active.

Le dépôt local sur `codex/first-milestone` est isolé du Git parent. Aucun distant,
push ou licence ajouté. Le premier commit fournit un instantané ; son identifiant
se retrouve par `git log -1 --oneline`. Le patch correspondant est exporté dans
`reports/first-milestone.patch`, ignoré par Git pour éviter un patch autoréférent.

## Prochaine action précise

1. Relire la preuve C3 §7 puis auditer les approximations L1 par tenseurs produits
   de la diagonale binaire à T facteurs, corrélations multipartites et GHZ
   classiques. Lire les théorèmes primaires, comparer objets/quantificateurs,
   rechercher aussi les références anciennes. Ne pas inférer la nouveauté d'un
   silence de recherche.
2. Si la formule est déjà couverte, consigner la réduction exacte et conserver
   ce cas comme oracle de régression. La question adjacente est alors une source
   qui masque partiellement X avant plusieurs lectures contrôlées, avec une
   seule initialisation et mémoire rationnelle bornée. Aucune conclusion donnée
   ici pour cette famille non traitée.
3. En cas de théorème véritablement distinct et stable, seulement alors envisager
   une formalisation ciblée et une extension de ressources. L'installation d'un
   outil global, la publication et le push nécessitent autorisation.

Limites ouvertes : antériorité multipartite et corpus historique incomplets,
pas de minimisation générale de transducteurs, pas de coût d'horloge autonome,
pas de mémoire totale bornée du lecteur final, pas de preuve compilée.
