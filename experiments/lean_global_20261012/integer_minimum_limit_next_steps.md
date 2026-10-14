# Suite après la limite effective des minima D6

Le périmètre reste la formalisation intégrale de l’avancement historique.
PB global et la limite D6 sur q≡7mod45 sont maintenant raccordés aux vrais
objets tensoriels. Leur fermeture ne clôt pas les obligations ci-dessous.

1. Formaliser les conséquences algébriques de la limite : avec λ_q/q→1,
   prouver d’abord les limites tensorielles q⁴(1−M_q⁻³/λ_q⁻³)→3C et
   q⁷(λ_q⁻³−M_q⁻³)→3C. Les non-annulations doivent être dérivées à grand q.
   Une factorisation exacte de M³−λ³ suffit, sans supposer un théorème des
   accroissements finis. Ne les appeler pertes du succès opérationnel
   qu’après la réduction causale suivante.
2. Définir encodeur E(s|i), noyaux temporels Q_t(y,s'|s,u), trois tours,
   seize états incluant toute mémoire persistante et horloge externe. Le
   label n’est lu qu’une fois, avant la première action. Actions puis
   observations, pas de mémoire cachée, tirages privés frais, politiques
   causales à aléa indépendant ; un même E,Q pour tous i et toutes politiques.
   Formaliser les distributions du transcript et les quantificateurs
   inf_(E,Q) sup_(i,π) TV. Ne pas remplacer cette définition par1−M_q⁻³.
3. Prouver la réduction aux calendriers : purification de l’encodeur,
   redirection arrière des états après émission correcte, suppression des
   émissions hors blocs et réalisation de chaque tenseur entier par des
   partitions des16q+10labels en au plus seize blocs. Inclure les états,
   blocs et cellules absents, ainsi que les arêtes parallèles.
4. Prouver pour un calendrier le succès optimal ν(A)⁻³. La borne AM–GM doit
   couvrir toutes pondérations d’incidences. Pour l’atteinte, traiter
   composantes connexes et zéros, stationnarité du vrai maximiseur positif,
   normalisation par partie et fusion des composantes. Puis transport
   causal y_t=z_t+u_t, bijection triangulaire des transcripts, TV contre
   cible déterministe et politiques randomisées indépendantes. Relier
   finalement le succès minimax à M_q⁻³ et à ses deux limites.
5. Formaliser séparément les dérivées/hessienne dans les coordonnées
   probabilistes : G_A(p)=ΣA_e(p_0i p_1j p_2k)^(1/3), uniquement sur
   coordonnées strictement positives. Dérivées diagonales et mixtes,
   zéro entre coordonnées distinctes d’un même mode, borne de dérivées
   troisièmes sur compact intérieur et q⁻¹D²G_A(p*_q)→−16L_C/9.
   Conserver la preuve au bord déjà compilée par la voie AM–GM ; ne pas
   extrapoler une dérivabilité au bord.
6. Corps collectifs, exclusion des optima entièrement rationnels, incrément
   entier fixe, séparation quantitative et non-définissabilité Presburger :
   relire les énoncés exacts et toutes les hypothèses du manuscrit et des
   registres. Traiter les faces singulières et la rationalité des données
   sans supposer celle des optimums. La preuve de degré six seule ne
   formalise pas ces conséquences.
7. Inventorier les262affirmations scientifiques, leurs statuts et dépendances.
   Les preuves générales, autres tailles/horizons et congruences, classifications
   finies et contre-exemples ne sont pas automatiquement formalisés par D6.
   Distinguer énoncés démontrés, vérifications exactes archivées, observations
   numériques, assertions conditionnelles et problèmes ouverts. La proposition
   IG sur les autres classes modulo2700 reste distincte de la limite D6 close.

Tous ces points restent à formaliser et compiler. Préserver les sources
gelées, les échecs, le manuscrit et le PDF. La prochaine étape proposée est
le point1, puis le contrat causal, sans reprise de nouveaux supports.
Aucun commit, publication ni nouvelle recherche avant le rattrapage demandé.

L’inventaire initial est `historical_claim_correspondence_20261013.json` : les262énoncés, hypothèses, dépendances, pièces et statuts historiques y sont copiés avec empreinte de chaque affirmation. Il ne constitue pas un certificat de couverture. FCL-218 distingue le noyau tensoriel D6 compilé du raccord causal ouvert ; FCL-140 distingue PB global D6 de son énoncé sur tous les paramètres IG, encore à traiter. Les autres correspondances restent à auditer une par une.

## Calcul exact pour la prochaine formalisation des pertes

Poser u_q=M_q/q, v_q=λ_q/q et g_q=q³(M_q−λ_q). Lorsque q,M_q,λ_q
sont non nuls, les identités de corps à compiler sont

    q⁴(1−M_q⁻³/λ_q⁻³) = g_q (u_q²+u_q v_q+v_q²) / u_q³,
    q⁷(λ_q⁻³−M_q⁻³) = g_q (u_q²+u_q v_q+v_q²) / (u_q³ v_q³).

La première fraction du membre gauche vaut1−(λ_q/M_q)³. La factorisation
M³−λ³=(M−λ)(M²+Mλ+λ²) prouve les deux identités. Pour toute suite q→∞,
le majorant universel0≤M_q−λ_q≤C0/q³ et λ_q/q→1 donnent u_q→1 et v_q→1.
La positivité finale et les non-annulations en découlent. Sur la classe D6,
g_q→C est désormais compilé ; continuité des deux fractions donne3C.
Ce calcul est une préparation analytique locale, pas encore un théorème Lean.
Le lien à un succès opérationnel reste soumis au contrat et à la réduction
causale, même une fois ces identités tensorielles compilées.

Le relevé complémentaire `historical_evidence_inventory_20261013.json` contrôle l’existence et l’empreinte de869pièces locales distinctes : aucune base de fichier référencée n’est introuvable ; onze ancres Markdown ou sélecteurs JSON restent à contrôler. L’existence des fichiers ne vérifie ni leurs preuves ni leur couverture Lean.

L’inventaire conserve aussi les affirmations historiquement réfutées, par
exemple FCL-003 et FCL-007. Leur rattrapage doit formaliser le contre-exemple
et l’énoncé corrigé, jamais prouver la conjecture fausse. Une observation
numérique reste une observation ; une recherche bornée ne devient pas un
théorème universel du seul fait que son code ou son certificat est formalisé.
