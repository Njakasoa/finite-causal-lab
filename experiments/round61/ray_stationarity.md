# Intervalles de stationnarité et exclusion d’un rayon entier

Preuve analytique et certificats Fraction distincts. Aucun degré nouveau,
aucune couverture universelle d’alignement ni priorité historique annoncés.
Contrat IG/CP/PB conservé : un encodeur/transducteur pour toutes préparations
et politiques, action avant observation, label initial seulement, m états,
horloge externe et aucune graine persistante gratuite. m,T,r sont fixes
avant q→∞ ; les marges de chacune des couches sont conservées.

## 1. Critère général, à direction fixée

Fixer un potentiel invariant v, une paire de catégories (i0,i1) d’un
même groupe et type, toutes deux présentes, et g=v_i1−v_i0. Les charges
de ces catégories diffèrent de1. K_i est leur multiplicité totale.
Pour chaque couche j, soit F_j(v) la face de transport minimisant
Σ_c beta_c(c·v)² sous ses marges. Pour s>0, F_j(sv)=F_j(v), puisque
le coût est multiplié par s².

Définir la fonction linéaire des masses

    D_g,j(beta) = Σ_c beta_c [ c_i1/K_i1 ((c·v)−v_i1)
                             −c_i0/K_i0 ((c·v)−v_i0) ].

Elle vaut u_type,j fois la différence des moyennes conditionnelles des
T−1autres potentiels. Le facteur u est déjà inclus : il ne faut PAS
le multiplier une seconde fois. Calculer ses bornes exactes d^-_g,j et
d^+_g,j sur F_j(v), par témoins primaux et duaux rationnels si v est
rationnel.

Si sv est un potentiel optimal énergétique, complémentarité impose
beta_j∈F_j(v). La différence des deux équations L_beta(sv)=delta donne

    1 = s [(T−1)g − Σ_j D_g,j(beta_j)].                 (R61.1)

Donc A^-_g≤1/s≤A^+_g, où

    A^-_g=(T−1)g−Σ_j d^+_g,j,
    A^+_g=(T−1)g−Σ_j d^-_g,j.

Lorsque 0<A^-_g≤A^+_g, toute échelle admissible appartient à
I_g=[1/A^+_g,1/A^-_g]. Deux intervalles disjoints suffisent à exclure
TOUT rayon s>0. Les intervalles par contraste ne conservent pas toutes
les corrélations entre réponses : une intersection non vide ne prouve
pas l’existence d’une selle. Pour A^-≤0, on conserve directement
l’inégalité sur1/s, sans inversion illégitime.

Le raisonnement s’applique également aux couplages non invariants :
leur moyennage conserve marges, optimalité de transport et stationnarité
au potentiel invariant fixé. Les masses nulles sont autorisées.

## 2. Application au rayon CT29

m9,T3,r4,q6mod10, groupes de tailles2et1, populations
(4,1,1,3 ; 3,2,2,2). Poser v=potentiel CT29 projeté divisé par8 :

    v=(−83/1080,457/1080,−53/432,1/432 ;
       −79/540,14/135,−7/54,53/216).

Il appartient à W. Les quatre contrastes sont(1/2,1/8,1/4,3/8),
y=−1/16,Y=−9/16. Le constructeur exact et le contrôleur sans solveur
reconstruisent les14colonnes de chaque couche, un dual de transport et
un témoin optimal. Les faces contiennent respectivement7et6colonnes
serrées. Seize certificats primaux-duaux donnent les extrema nécessaires.

| Contraste | Intervalle nécessaire pour s |
|---|---|
| AL | [640/837,640/831] |
| AH | [30/17,15/8] |
| BL | [8/5,5/3] |
| BH | [80/89,80/81] |

La borne inférieure AH dépasse la borne supérieure AL de14050/14127>0.
Aucune échelle s>0 ne permet donc une stationnarité énergétique.
Une séparation plus directe évite même l’inversion : pour tout couplage
sur les deux faces, A_AL≥831/640 etA_AH≤17/30, donc

    A_AL−A_AH ≥ 281/384 > 0.

Or les deux équations de stationnarité exigeraient simultanément
s A_AL=s A_AH=1. Leur différence est incompatible avec s>0.

Contrairement à l’argument60 au point s=1, aucune saturation d’une borne
de contraste n’est supposée. En particulier tous les0<s<1, où les quatre
contrastes sont strictement inférieurs à1/2, sont exclus.

Cette conclusion concerne une direction fixe et son rayon entier, pas
toutes les directions exposant la même face ni les potentiels hors des
deux plans en général. Le résultat est compatible avec l’optimum scalaire
CT29 déjà connu ; il constitue un critère de rejet plus fin, pas une preuve
de la conjecture d’alignement.

Rejeu : python3 -B -m experiments.round61_ray.check
