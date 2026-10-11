# Revue 49 — support doux extrême twoA, triangle haut, motif 1000/P10

**Statut** : preuve analytique manuelle. Je n'ai exécuté aucun calcul et aucun contrôle machine n'a été fait. La section 6 propose une vérification exacte.

## 1. Énoncé obtenu

**Proposition (manuelle, non contrôlée).** Pour s = ±1, il n'existe aucune stationnarité complète M(θ,η)v = b5 sur ce support si les cinq conditions suivantes sont réunies :

1. les huit populations sont strictement positives ;
2. trois masses sont ≥ 0 : la masse dure `cube001` (k3 = 2αS − θ), la masse `cube011` dure (θ) et la masse douce `cube111` (σ4) ;
3. la forme de branche donne X > 0 et 0 ≤ ν ≤ 1 ;
4. λ ≤ 1/4 ;
5. X < 2/3, ce qu'implique ST puisque ST donne X ≤ 1/2.

Plus précisément, sous les hypothèses 1 à 4, toute stationnarité impose **X ≥ 2/3**.

L'argument n'utilise ni Cν, ni K, ni D, ni ν > λ, ni la positivité de M. Il n'effectue aucune division par NX ou par D. Le cas D = 0 est donc couvert, puisque v satisfait Mv = b5 directement. Les masses nulles sont couvertes, car seules des inégalités larges sur les masses servent.

## 2. Notations

- p = 1/l, q = 1/r, T = p + q.
- c′ = 3pq·t1 = 2q − p > 0 et h′ = 3pq·t2 = 2p − q > 0. On note que c′ + h′ = T et que **2c′ + 4h′ = 6p**.
- ε = 1 − ρ. On a ε > 0 car r − b > 0. On a aussi ρS = 1 − ε + sq.
- u = α + sq.

Masses douces (normalisées par t2) :
- σ1 = 2(ε − sq) pour `cube110` ;
- σ2 = 2 − 2α pour `cube101` ;
- σ3 = 4ε pour `cube011` ;
- σ4 = 2(u − 3ε) pour `cube111`.

Masses dures (normalisées par t1) :
- k1 = 2ε − 2αS + θ, k2 = 2ρ − θ, k3 = 2αS − θ, k4 = θ ;
- d'où **k1 + k3 = 2ε** et k2 + k4 = 2ρ.

Valeurs sur la tranche Pν :
- V0 = V4 = V6 = 0, V1 = V7 = X, V5 = νX ;
- V2 = X − νZ ;
- V3 = A = X + δ, avec δ = (1 − ν)Z.

## 3. La ligne z − ρy : les deux corrections de rang 1 s'annulent

On a v0vec_z / v0vec_y = b/r = ρ et w0vec_z / w0vec_y = 2ρ/2 = ρ. La combinaison e_z − ρe_y appliquée à Mv − b5 élimine donc exactement les deux termes de rang 1. Le paramètre η disparaît aussi, car les lignes dures ne touchent que les catégories 0, 1, 6 et 7.

**Second membre.** b5_z − ρ·b5_y = 2rρ(1 − ρ − s/(3r)) + 2sρ/3 = 2rρε. Après multiplication par 3pq, on obtient 6pρε.

**Coefficients sur y et z** (calcul manuel). La composante z de Bv est le coefficient de e3. La composante y est la somme des coefficients de e2 et de e3.

Partie dure :
- H_z = 2k2·A + k4(2A − νX) = 4ρA − θνX ;
- H_y = H_z + k1(X − 2νZ) + k3(2V2 − νX).

Partie douce :
- S_z = (σ1 + σ2)(A + δ) + 2σ4·δ + 2A − 2αS·νX ;
- après simplification, S_z = X(4 + 2ε − 2u − 2ναS) + (1 − ν)(6 − 8ε)Z ;
- S_y = S_z − 2σ3·νZ.

On utilise k1 + k3 = 2ε et σ3 = 4ε. On obtient alors l'identité suivante, sans division :

```
3pq·[(Mv−b5)_z − ρ(Mv−b5)_y] = ε·Φ − c′ρ·k3·(1−ν)·X
Φ := c′(2ρX + 4ρZ − θνX) + h′(S_z + 8ρνZ) − 6pρ
```

La stationnarité donne εΦ = c′ρ·k3·(1 − ν)X ≥ 0. Comme ε > 0, on en déduit **Φ ≥ 0**.

Contrôle du terme en θ : la dérivée de H_z − ρH_y par rapport à θ vaut (ρ − ν)X. Cela concorde avec Bθv = (·, −X, −νX, ·, ·).

## 4. Identité de signe exacte

On pose Z = λX et on utilise 2c′ + 4h′ = 6p. On utilise aussi 6 − 8ε + 2ν, qui provient de (1 − ν)(6 − 8ε) + 8ρν. Calcul manuel :

```
Φ = (3X − 2)·[c′ρ + (2/3)h′(3 − u)]
    − c′X·[ρ(1 − 4λ) + θν]
    − h′·[ X((1−ν)/2 + 2ναS + (1/4 − λ)(6 − 8ε + 2ν)) + (2/3)σ4 ]
```

Signes de chaque morceau :
- **c′ρ + (2/3)h′(3 − u) > 0**, car u = α + sq < 2 (α < 1 et q ≤ 1).
- **ρ(1 − 4λ) + θν ≥ 0**, car λ ≤ 1/4 et θ, ν ≥ 0.
- **(1 − ν)/2 + 2ναS ≥ 0**, car ν ≤ 1 et αS > 0.
- **6 − 8ε + 2ν > 0** : σ4 ≥ 0 donne ε ≤ u/3 < 2/3.
- **σ4 ≥ 0** est une hypothèse de masse.

Donc Φ ≤ (3X − 2)·(quantité > 0). Si X < 2/3, on obtient Φ < 0, ce qui contredit Φ ≥ 0. Avec ST (X ≤ 1/2), on a même Φ ≤ −½[c′ρ + (2/3)h′(3 − u)] < 0.

**Remarque d'échelle (heuristique).** Au premier ordre, la ligne z − ρy impose X(2c′ + 4h′) ≈ 6p, soit X ≈ 1. ST impose X ≤ 1/2. L'obstruction tient à cette différence d'échelle.

**Statut de λ ≤ 1/4.** Je n'ai pas cherché le seuil optimal en λ. Le seul acquis est qu'avec ST, λ ≤ 1/4 suffit.

## 5. Identités secondaires (manuelles, non nécessaires à la preuve)

- **μ2 = 2 + αS/3 + σ4/3 > 2.** Sur ce support, μ2 n'est donc jamais centrale : un régime nouveau aurait exigé μ1 ∈ (1,2). Ce point est désormais sans objet.
- **j1 + j3 + k3 = 1 − 3α − σ4/2.** Ici j1 = 1 − ρS − η est la masse `ligne10` et j3 est la masse `ligne01`. Les masses dures imposent donc α ≤ 1/3 − σ4/6.

## 6. Dépendances à auditer et vérification proposée

Dépendances à auditer :
- **X ≤ 1/2 et λ < 1/4.** Ce sont des acquis du prompt. Il faut vérifier qu'ils valent pour les deux ordres permis. Le résultat ne demande que X < 2/3 et λ ≤ 1/4.
- **Portée.** Rien n'est transféré à d'autres supports. L'annulation repose sur σ3 = 4(1 − ρ) et sur la forme douce twoA. Le cas des colonnes supplémentaires en collision n'est pas couvert.

Vérification proposée (Fractions exactes, **non exécutée**). L'identité est polynomiale : elle doit valoir pour des rationnels arbitraires, sans aucune contrainte de signe.

```python
from fractions import Fraction as F
E={0:(0,)*5,1:(1,0,0,0,0),2:(0,1,0,0,0),3:(0,1,1,0,0),4:(0,)*5,5:(0,0,0,1,0),6:(0,)*5,7:(0,0,0,0,1)}
def Bv(t,v):
    i,j,k=t; o=[F(0)]*5
    for x,y in ((i,j),(i,k),(j,k)):
        d=[E[x][n]-E[y][n] for n in range(5)]; c=sum(d[n]*v[n] for n in range(5))
        for n in range(5): o[n]+=d[n]*c
    return o
def check(l,r,a,b,s,X,Z,nu,th,et):
    l,r,a,b,s=map(F,(l,r,a,b,s)); al,rh,alS,rhS=a/l,b/r,(a-s)/l,(b+s)/r
    f,g=(a-s/3)/l,(b+s/3)/r; v0=3*(2*f+g)-3; t1,t2=(2*l-r)/3,(2*r-l)/3
    hard={(1,2,4):2-2*rh-2*alS+th,(0,3,4):2*rh-th,(0,2,5):2*alS-th,(0,3,5):th,
          (1,0,6):1-rhS-et,(1,1,6):et,(0,0,7):rhS-v0+th+et,(1,0,7):v0-th-et}
    soft={(3,1,6):2-2*rhS,(3,0,7):2-2*al,(2,1,7):4-4*rh,(3,1,7):-6+2*al+4*rh+2*rhS,
          (3,3,4):1-alS,(3,3,5):alS}
    v=[X,X-nu*Z,Z,nu*X,X]; V0=[a,r,b,-(a-s),-(b+s)]; W0=[-2*al,2,2*rh,-alS,rhS]
    b5=[2*a*(1-f),-2*s/3,2*b*(1-g),(a-s)*(1-f),(b+s)*(1-g)]; Mv=[F(0)]*5
    for tw,sup in ((t1,hard),(t2,soft)):
        for t,m in sup.items():
            for n,c in enumerate(Bv(t,v)): Mv[n]+=tw*m*c
    P1=sum(x*y for x,y in zip(V0,v)); P2=sum(x*y for x,y in zip(W0,v))
    for n in range(5): Mv[n]-=2/(l+r)*P1*V0[n]+2*(l+r)/9*P2*W0[n]
    row=(Mv[2]-b5[2])-rh*(Mv[1]-b5[1])
    p,q=1/l,1/r; cp,hp=2*q-p,2*p-q; eps=1-rh; u=al+s*q; sig4=-6+2*al+4*rh+2*rhS; lam=Z/X
    Phi=(3*X-2)*(cp*rh+F(2,3)*hp*(3-u))-cp*X*(rh*(1-4*lam)+th*nu) \
        -hp*(X*((1-nu)/2+2*nu*alS+(F(1,4)-lam)*(6-8*eps+2*nu))+F(2,3)*sig4)
    return 3*p*q*row == eps*Phi - cp*rh*(2*alS-th)*(1-nu)*X
```

Suite recommandée :
1. Exécuter ce contrôle sur quelques points rationnels pour s = ±1, puis faire une vérification symbolique.
2. Si le contrôle passe, consigner le résultat comme « obstruction exacte, support extrême twoA, s = ±1, sous les hypothèses ST et λ ≤ 1/4 ».
3. Mettre à jour le registre des affirmations et STATE.md.

Aucune nouveauté historique n'est affirmée.
