# Revue contradictoire : proposition de minoration par réseau et cas m=3, T=4, r=1

**Statut.** Toutes les vérifications ci-dessous ont été faites à la main, sans outil, sans exécution et sans certificat machine. Ce sont des contrôles analytiques et arithmétiques manuels, pas une vérification exacte au sens du labo. Aucune nouveauté n'est revendiquée et aucune formalisation n'est en jeu. Les théorèmes GH, ES, EL et IG sont pris comme prémisses, dans les énoncés joints.

---

## 1. Erreurs fatales

**Aucune erreur fatale trouvée.** J'ai recalculé indépendamment tous les éléments suivants, et ils sont corrects :

- les paramètres ;
- les trois réseaux de profils ;
- les minima de N et les valeurs de D ;
- les trois constantes ;
- les marges de Bpair et Bq3 ;
- les deux équations propres L_Bδ=(15/4)δ, vérifiées coordonnée par coordonnée.

Les lacunes ci-dessous sont réparables. Certaines doivent l'être avant de pouvoir écrire « C est établi via IG ». Je les classe par gravité décroissante.

---

## 2. Lacunes à corriger, par gravité décroissante

### L1 (sérieuse) — La période 4 n'est pas celle d'IG, et Bpair/Bq3 ne sont pas des incréments de période 4

IG est énoncé par classe modulo P0, avec la formule IG.1. Ici :

- M_1=|E_1|=4·2³=32 et M_2=|E_2|=C(4,2)·2²=24 ;
- P0 = lcm(32/gcd(32,2), 24/gcd(24,1)) = lcm(16,24) = **48**.

Les classes d'IG sont donc modulo 48, pas modulo 4. Par ailleurs :

- Bpair a des masses par cellule 1/8 et 1/16, donc 4·Bpair n'est pas entier.
- Bq3 a des masses 1/12, donc 4·Bq3 n'est pas entier non plus.

Aucun des deux ne fournit donc l'« incrément période 4 » annoncé. Il faut exhiber un tenseur entier H4 ∈ 4P séparé. Celui-ci convient :

- **Couche 1, 8 cellules.** Pour chaque mode t, deux cellules : (H en t, L0 ailleurs) et (H en t, L1 ailleurs). Degrés obtenus : haut 2, chaque bas 3.
- **Couche 2, 4 cellules.** Paires hautes {0,1}, {2,3}, {0,2}, {1,3}. Les bas sont affectés ainsi :
  - {0,1} : L0 en modes 2 et 3 ;
  - {2,3} : L0 en modes 0 et 1 ;
  - {0,2} : L1 en modes 1 et 3 ;
  - {1,3} : L1 en modes 0 et 2.
  
  Degrés obtenus : haut 2, chaque bas 1.

Ces degrés valent exactement 4u_v = (3, 2) en couche 1 et 4(1−u_v) = (1, 2) en couche 2. Les masses sont 8 et 4.

Deux routes logiques sont ensuite valides ; il faut en écrire une explicitement.

1. **Route (a).** Garder IG tel quel. Les graines A0+jH4 fournissent une graine dans chacune des 12 classes modulo 48 incluses dans une classe modulo 4, avec q0≥24. IG donne alors 12 constantes C_s. La minoration universelle (§3) et les constructions (§4) montrent qu'elles sont toutes égales. Les 12 limites égales donnent ensuite la limite sur la classe modulo 4.
2. **Route (b).** Réécrire IG.16 avec H4 à la place de H=P0B0. On prend q−q0=jD+4t, 0≤t<D/4, avec D multiple de 4 tel que DB_ε soit entier. La preuve d'IG.16 n'utilise que l'intégralité, le support central et les incréments de degrés P·u_v. Elle passe donc, mais ce n'est pas l'énoncé IG joint.

Sans l'une de ces deux mentions, « limite sur q≡s mod 4 » n'est pas une conséquence littérale d'IG.

### L2 (sérieuse) — Les graines ne sont pas exhibées

D_s exige un tenseur entier A0 avec les propriétés suivantes : central, marges q0/q0+1, profil exactement δ, et q0≥2mT=24, q0≡s mod P0. Le texte n'en donne aucune.

**Simplification utile.** L'appartenance à une couche ne dépend que des modes hauts. Les étiquettes basses L0/L1 peuvent donc être réparties librement par mode, à l'intérieur de chaque couche. Une graine existe dès que :

- les degrés hauts de couche 1 somment à a ;
- les degrés hauts de couche 2 sont ceux d'un multigraphe sur les 4 modes à b arêtes ;
- les comptes bas sont des entiers positifs.

Graines vérifiées à la main :

- **q0=4, classe 0.** a=6, b=7.
  - Degrés de couche 1 : modes A (bas 2, 2 ; haut 2), modes B (L0 3, L1 2, H 1).
  - Degrés de couche 2 : modes A (2, 2, 3), modes B (1, 2, 4).
  - Multigraphe hauts de couche 2 : A0–B2 ×2, A0–B3 ×1, A1–B2 ×1, A1–B3 ×2, B2–B3 ×1. Degrés (3, 3, 4, 4).
  - Marges : 4, 4, 5 pour tous les modes.
- **q0=2, classe 2, profil −δ_pair.** a=2, b=5.
  - Couche 1 : deux cellules, avec H en B2 et H en B3 respectivement.
  - Couche 2 : paires {A0,A1}, {A0,B2}, {A0,B3}, {A1,B2}, {A1,B3}.
  - Comptes bas : A0 a L0 1/L1 1 dans chaque couche ; B2 a L1 1 en couche 1, puis L0 2/L1 1 en couche 2.
  - Profil obtenu : A=(1/4, 1/4, −1/2) et B=(−3/4, 1/4, 1/2).
- **q0=3, classe 3.** a=4, b=6.
  - Couche 1 : un H par mode ; chaque mode a L0 2, L1 1.
  - Couche 2 : les 6 arêtes de K4 ; chaque mode a L0 1, L1 2.
  - Marges : 3, 3, 4. Profil (1/2, −1/2, 0) dans chaque mode.

Ajouter H4 conserve le profil. Les incréments de degrés (3, 2) et (1, 2) égalent d*(q+4)−d*(q) et l'accroissement des marges moins celui-ci. On atteint ainsi q0≥24 dans toutes les classes modulo 48 requises.

**Ces graines doivent figurer dans le livrable**, de préférence avec un certificat exact séparé conforme aux règles du labo.

### L3 (moyenne) — Seuil de stabilisation k=1 et portée en q fini

**Couche GH à q fini.** La formule GH de la boucle 13 utilise k=floor[Tr(q+1)/n]=floor[4(q+1)/(3q+1)]. On a 4(q+1)/(3q+1)<2 si et seulement si q>1. Ainsi :

- **k=1 exactement pour q≥2** ;
- **k=2 à q=1.**

À q=1, la notation IG avec k=1 donne a(1)=0 : la couche 1 est vide et toute la masse b=4 est en couche 2. Cette notation reste cohérente en masses, mais l'étiquette k change. Toute affirmation à q=1 doit passer par la branche k=2 de GH.

**Atteinte de GH pour q≡1 mod 4.** Le critère GH est Tr | ka et Tl | (T−k)a :

- pour q≥2 : 4 | 2q−2 et 8 | 6(q−1), donc q≡1 mod 4 ;
- à q=1 : k=2, a=4, et l'on vérifie 4 | 8 et 8 | 8.

L'atteinte exacte vaut donc pour **tous** les q≡1 mod 4, q≥1, et pas seulement « en régime stabilisé ». Une construction explicite est A_q = R + ((q−1)/4)·H4, où R est la couche 2 de H4 (degrés bas 1, haut 2, masse 4). Elle a des degrés de couche constants sur hauts et bas, égaux à d*. L'égalité ν(A_q)=λ_q repose sur la caractérisation GH de la boucle 13 ; c'est une dépendance à citer. La formulation « régime stabilisé » n'est pas fausse, seulement plus faible que ce qui est disponible.

**Ne pas confondre les seuils.** Le seuil k=1 pour q≥2 concerne la couche du relaxé GH. Il ne dit rien du seuil ES/EL à partir duquel tous les minimiseurs entiers ont support central, marges équilibrées et profils bornés. Ce seuil-là est existentiel et non calculé. Les constantes C0, C2, C3 sont donc des limites. Aucune formule pour M_q−λ_q à q≥2 fini n'en découle, et aucune ne doit être suggérée.

### L4 (moyenne) — Hypothèses implicites de la proposition générale

La proposition est correcte sous les hypothèses suivantes, qu'il faut écrire.

1. **Intégralité et centralité.** On a s_e ∈ Z−ω_j seulement parce que δ provient de degrés entiers d'un tenseur entier. Les sommes nulles, par mode et globale sur les hauts, sont des **conséquences** à démontrer :
   - par mode : la masse de couche k vaut a(q) dans chaque mode, et Σ_i d*_{t,i} = l(T−k)a/(Tl)+rka/(Tr) = a ;
   - globale sur les hauts : les masses de couches sont forcées par les marges q/q+1, soit b = Tr(q+1)−kn, et k·a = Σ_hauts d*.
   
   Ces deux faits ne valent que pour des tenseurs centraux équilibrés, donc pour les minimiseurs au-delà du seuil ES. Ce cadre est celui d'IG ; il doit être cité.
2. **Moyenne nulle par couche.** On a Σ_{E_j} B_e s_e = Σ_v δ_v d^{(j)}_v(B) = (u_high−u_low)·Σ_hauts δ + u_low·Σ δ. Ceci est nul grâce aux deux sommes nulles, **et** parce que les degrés de couche de B ne dépendent que du type, avec des valeurs identiques dans tous les modes. La phrase « constants respectivement sur hauts/bas » doit signifier « constants aussi d'un mode à l'autre ». Les masses de couches (2, 1) sont alors forcées par le support et les marges 1, et les degrés valent exactement u : le cadre coïncide avec P. Ne garder que les marges totales serait faux, comme le rappelle déjà IG.
3. **Formulation de l'égalité.** « Sommes adjacentes encadrant 0 » doit s'écrire s_e ∈ {−f_j, 1−f_j} B-presque partout, où f_j = frac(ω_j). La preuve est l'inégalité (s+f)(s+f−1)≥0 pour s+f entier. Pour f_j=0, l'ensemble autorisé est {0, 1} ; avec la moyenne nulle, cela force s_e=0 sur le support. « Encadrer 0 » est ambigu dans ce cas.
4. **Monotonie.** La dérivée de N²/(TN−D) est N(TN−2D)/(TN−D)². Conclure au minimum en N_min exige **T·N_min ≥ 2D**. C'est une hypothèse à vérifier dans chaque cas ; ici on a 10≥5/4 et 8≥1. À défaut, la proposition fournit seulement la borne universelle Φ ≥ 2c²D/(mT²), qui est le minimum en N.
5. **Cas limite.** TN<D est impossible, car Q_B≥0. TN=D avec δ≠0 force Q_B(δ)=0 pour tout B, d'où Φ=+∞ via x=−tδ ∈ U. Correct.

### L5 (mineure) — Notation (u,v) ambiguë dans Bpair

« (1,0) » désigne deux orbites différentes selon la couche, car le nombre de hauts parmi les modes B vaut j−u. Il faut l'écrire. Il faut aussi préciser les masses par cellule :

| Couche | Orbite | Taille | Masse par cellule |
|---|---|---|---|
| 1 | (0,1) | 8 | 1/8 |
| 1 | (1,0) | 4 | 1/8 |
| 1 | (1,1) | 8 | 1/16 |
| 2 | (1,0) | 8 | 1/16 |
| 2 | (1,1) | 8 | 1/16 |

Le groupe de symétrie doit être précisé : permutations **à l'intérieur** de {0,1} et de {2,3}, sans échange A↔B, et échanges de bas seulement dans les modes A. Les bas des modes B ne sont pas symétriques.

### L6 (mineure) — q≡2 : la négation ne donne pas la réalisabilité

δ↦−δ envoie bien le réseau de la classe 0 sur celui de la classe 2. Elle conserve D (car f(1−f) est invariant sous f↦1−f), Φ (via x↦−x) et l'équation propre. En revanche, elle ne correspond à aucune opération sur les tenseurs. La graine de la classe 2 doit être exhibée séparément ; voir L2, q0=2.

---

## 3. Vérification de la proposition générale

- **Forme quadratique.** L_B = T·I − Σ_e B_e 1_e1_eᵀ, valable parce que tous les degrés de B valent 1. Donc Q_B(x) = T‖x‖² − Σ_e B_e s_e(x)². Correct.
- **Rayleigh.** Avec x=−tδ, on maximise f(t) = ctN/T − mt²Q/(2T²). On trouve t* = cNT/(mQ) et f(t*) = c²N²/(2mQ_B(δ)). Correct.
- **Égalité dans Rayleigh.** Elle a lieu si et seulement si δ est vecteur propre de L_B|U pour une valeur propre ℓ>0. Dans ce cas, Φ = c²N/(2mℓ) par IG.6 et Q_B(δ) = ℓN. C'est l'égalité de Cauchy–Schwarz entre δᵀL†δ et δᵀLδ.
- **Réseau.** s_e = Σ_t(d_{t,e_t}−d*_{t,e_t}) ∈ Z−ω_j, avec ω_j calculé à partir des degrés GH de **couche k**, y compris pour les cellules de couche k+1. C'est cohérent avec la définition de δ.
- **Borne D.** Pour s ∈ Z−f et une moyenne nulle, E[s²] ≥ f(1−f), avec égalité si et seulement si s ∈ {−f, 1−f}. On somme par couche, avec les masses limites w_j de B ; ce ne sont pas a(q), b(q). Correct.
- **Conclusion.** Φ ≥ c²N²/(2m(TN−D)) pour tout B ∈ P, y compris déconnecté, et tout δ du réseau admissible. Cet ensemble contient D_s.

Ce point est essentiel : la minoration est **uniforme en B**. Elle n'utilise aucune connexité, ce qui est compatible avec IG.13.

---

## 4. Vérification du cas m=3, T=4, r=1

### Paramètres

| Quantité | Valeur |
|---|---|
| k = floor(4/3) | 1 |
| h = Tr − km | 1 |
| β | 1/3 |
| l | 2 |
| a(q) | 2q−2 |
| b(q) | q+3 (a+b = n ✓) |
| d*_low = 3a/8 | 3(q−1)/4 ✓ |
| d*_high = a/4 | (q−1)/2 ✓ |
| u, couche 1 | low 3/4, high 1/2 ; masse 2·3/4+1/2 = 2 |
| 1−u, couche 2 | low 1/4, high 1/2 ; masse 1 |
| Somme des degrés hauts | 4·1/2 = 2 = 1·2 (couche 1) et 2·1 (couche 2) ✓ |
| p | 1/3 |
| g = 4·(1/3)·(2/3) | 8/9 |
| V = 32/9 − 2/9 | 10/3 |
| c = g/V | **4/15 ✓** |
| L = lcm(8,4) | 8 ; les profils sont dans (1/4)Z ⊂ (1/8)Z ✓ |
| R | ≥ 2·12/c² = 337,5 > 5/2 ; la contrainte de norme est inactive |

B0 vaut 1/16 sur les 32 cellules de couche 1 et 1/24 sur les 24 cellules de couche 2. Il appartient à P : couche 1, haut 8/16 et bas 12/16 ; couche 2, haut 12/24 et bas 6/24. ✓

### Classe q≡0 mod 4

- d*_low ≡ 1/4 et d*_high ≡ 1/2, donc bas = z−1/4 et haut = w−1/2.
- Somme nulle par mode : z0+z1+w=1. Somme globale sur les hauts : Σw=2.
- Par mode, ‖δ_t‖² = Σj(j−1) + 7/8 − w/2. En sommant sur les modes, **N = 5/2 + Σj(j−1)** ✓.
- Le minimum force exactement un 1 par mode et deux modes avec w=1. On obtient deux modes A=(−1/4, −1/4, 1/2) et deux modes B=(3/4, −1/4, −1/2). Tous ces profils sont équivalents sous les symétries de P.
- Fractions : ω_1 ≡ 3/4+1/2 ≡ 1/4 et ω_2 ≡ 1/2+1 ≡ 1/2, donc D = 2·3/16 + 1/4 = **5/8** ✓.
- C0 = (16/225)(25/4)/(6·75/8) = (4/9)/(225/4) = **16/2025** ✓.
- Valeur propre requise : ℓ = (TN−D)/N = 4 − 1/4 = **15/4** ✓.

### Classe q≡2 mod 4

d*_low ≡ 3/4 : bas = z+1/4, haut = w+1/2, Σw = −2. C'est l'image par négation de la classe 0. On a f_1 = 3/4, f_2 = 1/2, donc D = 5/8. Même N_min, même C. La graine est en L2.

### Classe q≡3 mod 4

- d*_low ≡ 1/2 et d*_high entier : bas = z−1/2, haut = w, avec Σw=0.
- Par mode, ‖δ_t‖² = Σj(j−1) + w + 1/2, donc **N = 2 + Σj(j−1)** ✓.
- Au minimum, w=0 partout et chaque mode vaut (±1/2, ∓1/2, 0).
- Fractions : f_1 = 1/2, f_2 = 0, donc D = **1/2** ✓.
- C3 = (16/225)·4/(6·15/2) = **64/10125** ✓.
- Valeur propre : ℓ = (8−1/2)/2 = **15/4**.

Les valeurs N suivantes sont au moins N_min+2, et la borne est croissante en N. Le minimum sur tout le réseau est donc atteint en N_min, sous réserve qu'un B atteigne l'égalité.

### Classe q≡1 mod 4

Le profil δ=0 appartient au réseau, D=0 et C=0. Voir L3 pour l'atteinte exacte en tout q≡1 mod 4.

Les constantes sont donc 16/2025 pour q≡0,2 ; 64/10125 pour q≡3 ; 0 pour q≡1. Par IG.10, les coefficients de déficit relatif du succès optimisé sont TC = 64/2025 et 256/10125. Ce sont des conséquences directes d'IG, non revérifiées au-delà.

### Bpair : marges

Orientation : en modes B, L0 porte +3/4.

**Sommes s_e par orbite :**

| Couche | Orbite | s_e |
|---|---|---|
| 1 | (0,1) | −1/2 + (−1/2 + 3/4) = −1/4 |
| 1 | (1,0) | 1/4 − 1/2 = −1/4 |
| 1 | (1,1) | 1/4 + 1/2 = 3/4 |
| 2 | (1,0) | 1/4 − 3/4 = −1/2 |
| 2 | (1,1) | 1/4 + 1/4 = 1/2 |

- Les valeurs sont dans {−f_j, 1−f_j} ✓.
- Moyennes : −1/4 − 1/8 + 3/8 = 0 en couche 1 et 0 en couche 2 ✓.
- Σ B s² = 1/16 + 1/32 + 9/32 + 1/4 = 5/8 = D ✓.

**Degrés de couche 1 :**

- haut A : 0 + 1/4 + 1/4 = 1/2 ;
- bas A : 1/2 + 1/8 + 1/8 = 3/4 ;
- haut B : 1/2 ;
- L0 de B : 1/2 + 0 + 1/4 = 3/4 ;
- L1 de B : 0 + 1/2 + 1/4 = 3/4 ✓.

**Degrés de couche 2 :** haut A 1/2, bas A 1/4 chacun, haut B 1/2, L0 de B 1/4, L1 de B 1/4 ✓. Toutes les marges valent 1.

### Bpair : équation propre

L_Bδ = Tδ − Σ_{e∋v} B_e s_e 1_e. Il faut donc Σ_{e∋v} B_e s_e = δ_v/4.

| Sommet | Contributions | Total | δ_v/4 |
|---|---|---|---|
| H de A | −1/16 + 3/16 − 1/8 + 1/8 | 1/8 | 1/8 ✓ |
| bas de A | −1/8 − 1/32 + 3/32 − 1/16 + 1/16 | −1/16 | −1/16 ✓ |
| H de B | −1/8 − 1/8 + 1/8 | −1/8 | −1/8 ✓ |
| L0 de B | −1/8 + 3/16 + 1/8 | 3/16 | 3/16 ✓ |
| L1 de B | −1/8 + 3/16 − 1/8 | −1/16 | −1/16 ✓ |

Les autres coordonnées s'en déduisent par symétrie. **L_Bδ = (15/4)δ est vérifié.** On en tire Φ = c²N/(2mℓ) = (16/225)(5/2)/(45/2) = 16/2025 : la minoration est atteinte.

### Bq3

Orientation : L0 = +1/2 dans chaque mode.

- **Couche 1.** Les cellules avec s = ±1/2 ont un H, puis un partage 2–1 des trois bas. Il y en a 4·6 = 24, de masse 1/12 chacune.
  - Haut : 6/12 = 1/2.
  - L0 en t : 3 positions de H × 3 motifs = 9 cellules, soit 9/12 = 3/4. Idem pour L1 ✓.
- **Couche 2.** Les cellules avec s=0 ont un L0 et un L1. Il y en a 6·2 = 12, de masse 1/12 chacune.
  - Haut : 6/12 = 1/2.
  - Bas : 3/12 = 1/4 ✓.
- Moyennes nulles par symétrie. Σ B s² = 2·1/4 = 1/2 = D ✓.

**Équation propre :**

- en H : les contributions s'annulent par symétrie, total 0 ✓ ;
- en L0 : 3·(1/2 + 1/2 − 1/2)/12 = 1/8 = δ/4 ✓, et symétriquement −1/8 en L1.

**L_Bδ = (15/4)δ est vérifié**, et Φ = (16/225)·2/(45/2) = 64/10125 ✓.

---

## 5. Passage global

- **Minoration.** Pour q assez grand, ES/EL donnent support central, marges équilibrées et un ensemble fini de profils pour tous les minimiseurs. Dans chaque classe modulo 48, IG.13 et §8 donnent liminf ≥ Φ(B,δ) pour toute limite B ∈ P, y compris déconnectée. La minoration du §3 est uniforme en B. La borne inférieure de chaque C_s s'en déduit. ✓
- **Majoration.** Elle utilise :
  - une graine (L2) ;
  - l'incrément H4 (L1) ;
  - B_ε = (1−ε)B + εB0, avec B ∈ {Bpair, Bq3}. B_ε est rationnel, à dénominateurs dans {16, 24, 12}, et positif sur toutes les cellules dominantes, ce qui est requis par IG.14–15. On a Φ(B_ε) ≤ Φ(B)/(1−ε) par IG.17.

  Pour chaque ε fixé, IG.15 s'applique à une famille entière sur toute la classe. On obtient limsup q³(M_q−λ_q) ≤ C/(1−ε) pour tout ε, sans échange de limites. ✓
- **Prudence sur la régularisation.** La mise en garde « pas de constante de famille singulière sans régularisation » est justifiée. Bpair et Bq3 ne chargent pas toutes les cellules dominantes ; par exemple, l'orbite (0,0) de couche 1 est absente de Bpair. IG.15 ne s'applique donc pas à A0 + jD·Bpair. Le contre-exemple 27/640 contre 27/320 rappelle que ce n'est pas une formalité.

---

## 6. Bilan

**Établi, sous les prémisses GH, ES, EL et IG, et après ajout des graines et de H4 :**

- lim q³(M_q−λ_q) = 16/2025 pour q≡0,2 mod 4 ;
- 64/10125 pour q≡3 ;
- 0 pour q≡1, avec atteinte exacte de GH pour tout q≡1 mod 4, q≥1.

**Non établi par ce dossier :**

- les valeurs à q fini, puisque le seuil ES n'est pas calculé ;
- l'unicité du B optimal ;
- la classification des calendriers optimaux ;
- toute uniformité en m ou T ;
- toute priorité.

**Actions requises avant de consigner le résultat dans le registre :**

1. Écrire la route (a) ou (b) de L1.
2. Archiver H4 et les trois graines avec un vérificateur exact distinct.
3. Corriger la notation (u,v).
4. Rendre explicites les hypothèses de L4, notamment T·N_min ≥ 2D.
5. Remplacer « régime stabilisé » par l'énoncé exact de L3, et ne pas confondre ce seuil avec le seuil ES.
