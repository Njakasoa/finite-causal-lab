# Prochaine preuve : courbure par défaut AM–GM

## Frontière après le rejeu validation_009

La courbure globale au bord, la tangente exacte, le contrôle du résidu et le majorant effectif de norme C0/q³ sont désormais compilés et audités : 107modules,686déclarations dont57nouvelles. Le théorème final integer_norm_gap_upper porte sur tous les q≥7200 et les véritables minima, sans hypothèses de faisabilité ou de stabilité supposées. La suite ouverte est la stabilité, Taylor, extraction et récupération pour la limite complète, puis le raccord causal et le rattrapage historique. Le plan antérieur ci-dessous est conservé comme historique.

Plan de formalisation, pas un résultat compilé. Conserver la portée et la
constante C0 du manuscrit. Le constructeur exists_uniform_rounded_tensor est
désormais disponible ; son intégration complète est attestée par le rejeu
nouveau, pas par ce plan.

## Coordonnées normalisées

Prendre y=twoLevelProfile highIndicator t_q. Prouver y>0, y³≥1/32 et
Σ_i y_ti³=1 à partir de t_q∈[1,1+1/q] et6+10t_q³≤32. Pour un profil
admissible x, poser z=x/y, α=z³−1 et Δ=x³−y³=y³α. Alors z≥0,
z³≤32, donc z≤4. Les poids y³ ont somme globale3 et moyenne pondérée
Σ_v y_v³α_v=0. Pas de dérivée aux coordonnées nulles de x.

## Défaut quantitatif avec constantes rationnelles

Pour x,y,z∈[0,4], poser S=x²+xy+y². Les inégalités S≤48 et
S≤8(x+y) donnent S²≤384(x+y). L’identité
(x³−y³)²=(x−y)²S² puis la somme des trois paires donnent

  Σ_paires (x³−y³)² ≤384(x+y+z)Σ_paires(x−y)².

Or (x³+y³+z³)/3−xyz=(x+y+z)Σ_paires(x−y)²/6.
Le défaut AM–GM est donc au moins Σ_paires(x³−y³)²/2304.
Cette constante locale est plus faible que celle du manuscrit, mais la
borne de graphe suivante est assez forte pour conserver sa constante globale.
Tous les cas nuls sont inclus ; aucune racine cubique auxiliaire nécessaire.

## Graphe central et variance pondérée

Définir Q(α) comme somme sur les cellules centrales complètes des trois
carrés de différences. Toute paire de sommets de modes distincts peut être
complétée par une troisième étiquette : bas0si la paire contient déjà un
haut, haut6sinon. Vérifier highIndicator t0=0 et highIndicator t6=1 dans
tous les modes. Chaque différence au carré entre modes distincts est≤Q.
Deux sommets d’un même mode utilisent un sommet d’un autre mode : leur
différence au carré est≤4Q. Il faut construire ces complétions dans Lean.

Avec w_v=y_v³, Σw=3 et Σwα=0, l’identité de variance donne

  Σ_w w_w(α_v−α_w)²=3α_v²+Σ_w w_wα_w² ≥3α_v².

Le membre gauche est≤12Q, d’où α_v²≤4Q etΣ_vα_v²≤192Q.
Comme0≤w≤1, Σ_vΔ_v²≤Σ_vα_v²≤192Q. Cette preuve évite min/max
et ne suppose aucune connexion du support d’un concurrent arbitraire.

Sur une cellule centrale, ∏_v y_v=t_q^(l+1)/(6+10t_q³)≥1/32.
Si A_e≥κq sur toutes ces cellules, le défaut tangent global est au moins

  κq Q/(32*2304) ≥κq ||Δ||²/(32*2304*192).

Le dénominateur14155776 est inférieur au dénominateur83165184 de la
constante du manuscrit :16*16²*3²*48*47. Affaiblir à cette dernière pour
retrouver exactement γ(κ), et donc C0. Prouver toutes ces inégalités avant
l’application ; elles ne doivent pas être prises comme hypothèses.

## Tangente et gradient sans différentiation préalable

Pour C_e=A_e∏y_v, weighted_evaluate relie l’objectif à Σ_e C_e∏z_v.
La partie linéaire AM–GM vaut (1/3)Σ_v margin(C)_v z_v³.
Utiliser all_margin_test et les sommes normalisées pour obtenir
G_A(y)+(1/3)Σ_v margin(C)_v α_v. Le défaut quantitatif ci-dessus
fournit une vraie inégalité globale, jusqu’au bord.

Pour le tenseur central équilibré construit, les marges pondérées donnent
margin(C)_v=λ_q y_v³+(t_q−t_q²)δ_v/(6+10t_q³). Donc le coefficient
résiduel de Δ est exactement

  g_v=(1−t_q)t_q^(1−3σ_v)δ_v/3.

G_A(y)=λ_q suit des masses centrales ; ne pas le supposer. Avec |δ_v|<2880,
t_q−1≤1/q et t_q≤2, obtenir |g_v|≤2*2880/(3q). Une somme de carrés
non négative complète le carré du terme linéaire contre γq||Δ||² et donne
le majorant C0/q³. L’existence du maximum et λ_q≤M_q sont déjà compilées.
La stabilité et les dérivées/Taylor nécessaires au raccord complet viennent
ensuite ; cette route ne les remplace pas.
