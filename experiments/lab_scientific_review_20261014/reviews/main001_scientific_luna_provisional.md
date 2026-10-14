# Relecture scientifique provisoire — article principal 001

**Cible de travail, non finale :** `drafts/main001.tex`, SHA-256 `ae9d4123906560c3829d313d809672bf834cef2a85887a74510654361da35123`. Cet avis est propre à cette version et devra être réévalué sur le principal 002 et ses figures.

## Points substantiels à intégrer

1. **Le résultat universel à trois tours n’est pas défini de façon autonome dans le principal (lignes 700–721).** Le théorème parle de « paramètres admissibles du problème IG » et sa preuve répartit les cas selon `k`, `h`, `r f_H` et les branches GM-ext/CG/RP/EP/FD/AW. Ces objets et acronymes n’ont pas de définition dans le principal; en particulier `h` n’y est pas défini. Donner les contraintes exactes sur `(m,r)` et les paramètres de profil, définir `h` et `f_H`, puis expliciter les quatre cas ou renvoyer à un énoncé précis du supplément. La même définition IG/CP est nécessaire pour interpréter le théorème de degré 32 (lignes 675–698) et les « classes IG/CP » de la discussion.

2. **La limite de classe, qui porte une part majeure du résultat, reste difficile à évaluer depuis le corps de l’article (lignes 535–615).** `B`, `δ`, les pentes admissibles et le minimum `C_s` ne sont définis que partiellement; l’ensemble de paires réalisables et les fractions `f_L,f_H` sont reportés au supplément. Le résumé de preuve (616–628) invoque compacité, borne inférieure et réalisation par graines sans montrer le lemme qui relie ces objets à `q^3(M_q-λ_q)`. Conserver les détails dans le supplément, mais ajouter ici la définition exacte de l’ensemble admissible et un énoncé de réduction inférieur/supérieur qui rend le quantificateur du théorème contrôlable.

3. **La borne multiplicative de composition est analytique dans le texte, mais ne doit pas hériter du tag Lean de la borne additive (lignes 194–215).** La signature compilée retrouvée dans `formal/degree_six/DegreeSix/GeneralCausalStability.lean` est `DegreeSix.GeneralCausal.transcript_tv_le`: elle établit `α+Tβ` pour les lois de transcript, avec mêmes espaces finis, écart d’encodeur uniforme par label, écart des noyaux conjoints observation/état par tour, et toute politique comportementale. `preparation_tv_le` étend cette borne aux préparations mélangées. Je n’ai pas trouvé de signature générale compilée pour `1-(1-η)∏(1-ε_t)`; le résultat `controlled_calendar_error_is_product_failure` concerne un calendrier particulier et n’est pas la borne générale de stabilité. Séparer les niveaux : `A,L` pour la borne additive et `A` pour la borne produit, à moins d’indiquer une déclaration Lean exacte. Préciser aussi que chaque `ε_t` borne uniformément l’échec conditionnel au fait que les deux histoires soient encore couplées.

4. **La comparaison ligne à ligne suppose un même alphabet d’états identifié (lignes 194–201).** « Machines de même interface » ne dit pas explicitement que leurs espaces d’états sont communs, alors que la TV des noyaux observation–état suivant compare des mesures sur cet espace. Nommer cet alignement dans l’hypothèse, ou formuler une relation de couplage entre espaces d’états.

## Éléments bien circonscrits dans cette version

- Les contrats C1/C2/C3, l’ordre machine/préparation/politique, le rôle de l’action neutre et l’absence de graine commune persistante hors mémoire sont énoncés explicitement.
- Le principal distingue la loi marginale de transcript de la loi jointe au label (143–147), la portée intégrée d’une graine privée (217–225), et les preuves analytiques, contrôles exacts et résultats Lean.
- Les quatre applications indiquent correctement quelles conclusions viennent de théorèmes universels et lesquelles reposent sur calcul exact ou preuve analytique. L’exemple Dirac précise la préparation ponctuelle et la politique déterministe; le cas `n=12` ne présente pas la minimalité mémoire comme une nouvelle spécialisation Lean.
- L’énoncé à T=3 affirme une portée analytique universelle à cet horizon, tandis que le degré six à tous horizons reste explicitement ouvert. Le passage sépare bien les 450 obligations encore ouvertes des 450 cartes finies rejetées (723–738).

## Portée de cet avis

Lecture scientifique et éditoriale du texte, avec vérification ciblée des signatures Lean citées ci-dessus. Je n’ai pas compilé ce TeX, reconstitué les certificats du supplément, ni re-prouvé les arguments de C1/C2/C3. Cet avis n’établit aucune nouveauté externe et ne remplace pas la revue finale de la version 002 et de ses figures.
