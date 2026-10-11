# Réduction entière complémentaire de57+

Statut : preuve analytique marginale, indépendante du certificat de
stationnarité. Aucune exclusion du profil CP restant n'est déduite
ici. Toutes les inégalités de masse sont fermées.

On garde les notations d'`elimination.md`, s=+1. Les huit populations
entières positives donnent a0≥2, k=r−b0≥2 et r≥k+1. Comme h=2r−l>0,
p/q=r/l>1/2. Les marges hard impliquent

    Fh=3−4α−3ρ−q≥0.

Le certificat direct est Fh=hard ligne00+hard cube001 : les termes θ
et p s'annulent. Il ne requiert aucune masse strictement positive.

La masse soft cube011/2 donne Fp=−1+α+ρ+q≥0. Donc

    Fh+3Fp=−α+2q≥0.

Puis α≥(k−1)q par Fp et ρ=1−kq. On obtient k≤3. De α=a0p≤2q
et p/q>1/2, on déduit a0<4. Ainsi a0∈{2,3} et k∈{2,3}.

Pour k=2, Fh donne 4a0p≤5q. Comme p/q>1/2, ceci impose a0=2,
p/q≤5/8. Les lignes soft01 et10 donnent

    φ≥3−8q,  φ≤1−p,  donc 8q−p≥2.

Avec p>q/2, on a r<15/4, donc r=3. Enfin 3/l∈(1/2,5/8] force l=5.
Le seul profil de cette branche est (l,r,a0,b0)=(5,3,2,1).

Pour k=3, les bornes α≥2q et α≤2q donnent α=2q, soit a0r=2l.
Les mêmes lignes soft donnent maintenant φ≥3−12q et φ≤1−2q+p,
donc 10q+p≥2. Si a0=2, p=q et 4≤r≤11/2 : r=l∈{4,5}.
Si a0=3, p=2q/3 et 4≤r≤16/3 ; l=3r/2 entier impose r pair,
donc (l,r)=(6,4). Ce dernier candidat viole toutefois une autre marge hard :

    hard ligne00 + hard cube010
      =3−6α−ρ+2p−q=−1/6<0.

Il reste donc exactement deux profils marginaux dans cette branche.

Le critère CP AR52, 2rn≡a0−2b0−1 (mod l), exclut (4,4,2,1)
et (5,5,2,2) : le membre gauche est nul modulo l, le membre droit non.
Le seul autre profil est CP, dans la classe suivante :

| (l,r,a0,b0,s) | Classe CP de Q |
|---|---|
| (5,3,2,1,+1) | Q≡19 (mod45) |

La faisabilité des trois profils marginaux est contrôlée par des masses
explicites non négatives : choisir respectivement
(θ,φ)=(11/30,2/5),(1/2,0),(2/5,3/5) pour les profils
(5,3,2,1),(4,4,2,1),(5,5,2,2). Il ne s'agit pas de témoins énergétiques.

Il s'agit d'une classification marginale entière, pas d'un scan borné
présenté comme uniforme. Les frontières k=3 et cube011=0 sont conservées.
Le certificat uniforme basé sur les quatorze masses traite un domaine
continu plus large et n'a pas besoin de cette réduction.
