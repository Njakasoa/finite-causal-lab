# Complément des marques : transport et garde arithmétique

Conserver les noms des groupes. Soit S l'involution L0↔L1,H0↔H1 dans
chaque groupe. Le transport n'=Sn,δ'=−Sδ,h'=−Sh,λ'_j=Sλ_j et
β'_(j,Sc)=β_(j,c) conserve la couche, les marges normalisées, les coûts,
les slacks, la stationnarité, l'énergie et la connexité. Les contrastes
x,z,u,w restent inchangés, mais

    y' = x−u−z+w−y.

Ce transport produit un autre problème de charge ; ce n'est pas une
constante modale ou une jauge commune de type. La réalisation par une
classe CP doit être contrôlée séparément. Réordonner les groupes échangerait
en outre le signe de y, sans affecter sa non-nullité.

Écrire a(q)=c q+d avec c=m−h_arith et d=r(k+1−T). Pour des fractions
strictement entre0et1, les fractions complémentaires sont réalisables
arithmétiquement à q' exactement lorsque

    c(q+q')+2d ≡ 0 mod N,
    N=lcm(Tl/gcd(T−k,Tl), Tr/gcd(k,Tr)).

Cette seule congruence admet une solution q' si et seulement si
gcd(c,N) divise2d. Elle exprime la complémentarité des parties
fractionnaires, pas à elle seule toutes les autres contraintes du modèle.

Pour NS58 : c=19,d=−20,N=325. L'inverse19^−1mod325 vaut154, donc
q+q'≡310mod325. Avec q=81, choisir q'=229. On obtient
a'=4331, d*_L=12993/65=199+58/65 et
d*_H=4331/25=173+6/25. Les populations transportées sont
A'=(2,11,7,3), deux modes, B'=(1,12,8,2), trois modes.
Chaque mode possède14marques ; le total des hauts marqués vaut12,
réparti en3,3,2,2,2. Les degrés entiers et leurs incréments satisfont
CP ; `check.py` les vérifie indépendamment pour la graine et sa période.

Le potentiel transformé vaut

    h'=(-122543493,14781216,-33039480,104589990;
        -122546996,14795228,-33025468,104604002)/656100279.

NS58 avait y=0,z=w et x−u=−17515/656100279. Le complément a donc
y'=x−u≠0, avec la même énergie704326304/218700093 et le même graphe
connexe. Les deux couches ont des nombres moyens de marques
1026/325 et814/325, encore strictement entre1et4.

La transformation échange les deux hyperplans
y=0 et y=x−u−z+w. Leur réunion est une piste compatible avec les
témoins contrôlés ; aucune nécessité de cette réunion n'est prouvée ici.
