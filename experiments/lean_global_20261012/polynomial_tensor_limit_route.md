# Piste pour le raccord — identité polynomiale exacte en amplitudes

Plan non compilé, à vérifier avant toute utilisation comme résultat formel.
Il ne remplace pas l’objectif de la véritable limite tensorielle et ne ferme
aucune obligation par hypothèse. Il propose une preuve équivalente des tests
et du contrôle des restes avec moins de calcul différentiel abstrait.

## Identité exacte à établir

Soit y positif et unitaire, C=weightedTensor A y, β_ri=y_ri³,
λ=Φ_A(y), et g_ri=margin(C)_ri−λβ_ri. Écrire un autre profil positif
ou non négatif comme p_ri=y_ri(1+h_ri). La multilinearité donne exactement

  Φ_A(p)−λ = Σ_ri margin(C)_ri h_ri + Q_C(h)+R_C(h),
  Q_C(h)=Σ_e C_e(h_0h_1+h_0h_2+h_1h_2),
  R_C(h)=Σ_e C_e h_0h_1h_2.

Si p est lui-même unitaire, chaque mode satisfait
Σ_iβ_ri h_ri = −Σ_iβ_ri h_ri² −(1/3)Σ_iβ_ri h_ri³.
On en attend l’identité exacte

  Φ_A(p)−λ = Σ_ri g_ri h_ri
             +Q_C(h)−λΣ_riβ_ri h_ri²
             +R_C(h)−(λ/3)Σ_riβ_ri h_ri³.

Les égalités sont polynomiales. Pour A_q central équilibré à profil δ fixe,
g=(t−t²)δ/(6+10t³) est déjà relié à la stationnarité.
Comme qg→−(c/16)δ, C_q/q→B/16 et β_q→1/16,
le choix h=x/q² conduit au polynôme attendu en coordonnées d’amplitude

  −(c/16) dot(δ,x) −(1/32) quadratic(B,x),  c=45/128.

Le changement x=−c p donne γ objective(B,δ,p), γ=c²/32.
Ces coefficients diffèrent de la carte cubique du manuscrit par le facteur
3/16, qui doit être démontré, pas confondu avec une nouvelle normalisation.

## Construire les vrais tests inférieurs

Pour un potentiel centré x fixé, prendre
w_q,ri=x_ri−Σ_jβ_q,rj x_rj. Alors Σβ_q w_q=0 exactement et w_q→x.
Former v_q,ri=y_q,ri(1+w_q,ri/q²), puis normaliser séparément les trois modes.
La positivité et l’admissibilité doivent être dérivées pour q assez grand.
Les masses cubiques sont exactement

  U_q,r=1+3q⁻⁴V_q,r+q⁻⁶T_q,r.

Avec N_q,r=U_q,r^(−1/3), établir N³U=1 et N→1. L’identité factorisée

  (N−1)(N²+N+1)=−N³(U−1)

fournirait q⁴(N−1)→−lim V sans théorème de Taylor. Un télescopage du
produit N_0N_1N_2 traite la normalisation complète. La multilinearité
calcule le numérateur jusqu’au degré trois. Le vrai test normalisé devrait
alors converger vers le polynôme ci-dessus et être dominé par ν(A_q).
Appliquer seulement ensuite le supremum variationnel, y compris sur les
couplages singuliers et pour les énergies infinies.

## Borne supérieure à limite positive

Pour les maximiseurs, la localisation compilée fournit h_q=O(q⁻²)
car |r−1|≤|r³−1| pour r≥0. Extraire une limite de x_q=q²h_q borné.
L’identité de contrainte des cubes donne Σ_i x_ri=0 à la limite.
Les termes cubiques explicites, multipliés par q³, tendent vers zéro.
Le polynôme limite se majore par γ energy(B,δ) grâce à sa définition
variationnelle ; aucune égalité n’est supposée sur une limite déconnectée.

Cette voie pourrait décharger les mêmes obligations de tests, de restes et
de domination que le calcul hessien standard. La correspondance avec les
dérivées annoncées, l’extraction des couplages, la faisabilité CP et la
récupération restent à traiter explicitement. Préserver les deux plans et
choisir la voie la plus directe vers le théorème sur les vrais minima.
