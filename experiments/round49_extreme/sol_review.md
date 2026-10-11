# Contre-revue analytique EX49 — Sol6.1Max

**Avis favorable, sans correction requise.** Lecture intégrale de
`proofs/extreme_stationarity_obstruction.md`, `audit.py`, `count_model.py`,
EG40 etST. Les contrats de ces dépendances concordent. Cette revue ne
modifie ni la preuve ni les sources auditées.

Le point essentiel est la combinaison des conditions de stationnarité
complète avec la borne EG40 d'une vraie selle globale. EG40 fournitλ<1/4
pour les deux signes et les deux ordres, grâce à la positivité semi-définie
projetée ; son argument traiteD=0 par adjugée. Cette borne ne s'applique
pas à un simple point stationnaire formel ou à un point arbitraire de la
relaxation. EX49 l'utilise uniquement sous son contrat de selle physique.
La borneCO x≤1/2, reprise dansST.1, donneX≤1/2. Les populations positives
assurent que les catégories requises pour cette borne sont présentes.

La normalisation est correcte. Le résidu construit dansaudit.py est

    (Mhat(θ,η)v−3T bhat)_z−ρ(Mhat(θ,η)v−3T bhat)_y
      =9pqT[(Mv−b)_z−ρ(Mv−b)_y].

L'identité contrôlée le représente par3T fois le membre droit annoncé.
Diviser par3T>0 donne donc exactement le facteur3pq du texte. Les deux
corrections de rangun s'annulent parce queu_z−ρu_y=0 etV_z−ρV_y=0.
Les directions de masses sont reconstruites par comptes : la variationθ
contribueτX(ρ−ν), la variationη contribuezéro. Les signes et coefficients
de la masse durek3=2αS−θ concordent avec le support1000/P10.

Les inégalités de la décomposition signée sont suffisantes :

- ε=1−ρ>0, c',h',ρ,X>0 et0<αS<1.
- Pour s=+1, A=α+q<2 carα<1,q≤1 ;pour s=−1, A=α−q<1<2.
  La masse douceσ=2(A−3ε)≥0 donneε≤A/3<2/3, donc
  6−8ε+2ν>2/3 pourν≥0.
- W=c'ρ+(2/3)h'(3−A)>0.
- Sousλ≤1/4 et0≤ν≤1, chaque terme soustrait à(3X−2)W est
  non négatif :ρ(1−4λ),θν,(1−ν)/2,2ναS etle produit
  (1/4−λ)(6−8ε+2ν), ainsi queσ.
- La stationnarité imposeεΦ=c'ρk3(1−ν)X≥0, doncΦ≥0.
  La factorisation donneΦ≤(3X−2)W ;ainsiX≥2/3. AvecX≤1/2,
  on obtientΦ≤−W/2<0, contradiction stricte.

Aucune division parD,NX,θ,k3 ouσ n'intervient. Leurs zéros et les
sous-supports contenus restent admissibles. La preuve n'utilise pas
l'ordre entreλ etν. Les colonnes supplémentaires d'une collision active
complète ne sont couvertes que si leurs masses sont nulles, exactement
comme annoncé. La complémentationTP39 conserve cette restriction.

Reproduction non destructive réalisée :

```bash
python3 experiments/round49_extreme/audit.py --output /tmp/ex49_sol_verification.json
```

RésultatPASS0,040s :22identités polynomiales,8mutations rejetées.
Un second contrôle exact compare le modèle extrême avec l'adaptation
indépendante45 paramétrée par`build(s,'high','twoA')` du dossierP01L49 :
Mhat,bhat,τ,αS,ρS etles six masses douces sont identiques pour s=±1.
Les listes de cellules twoA haut sont aussi identiques pourA<B etA>B.
Aucun fichier geléP01L49 ouML49 n'a été modifié par cette comparaison.

Les huit mutations exercent les identités polynomiales elles-mêmes,
notamment le signe du termeθ, la masse douceσ, le seuil deX etle terme
k3. Le compte22 correspond à onze identités par signe. EG40 reste une
dépendance antérieure ;son certificat n'a pas été recalculé dans cette revue.
Le résultat est une obstruction analytique avec audit exact, sans
formalisation compilée, priorité historique ou rationalité globale.
