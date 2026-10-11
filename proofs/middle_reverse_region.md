# MR46 — obstruction d'une masse après projection par ν

Preuve analytique et contrôle rationnel indépendant PASS. Aucune nouveauté
historique ni formalisation compilée revendiquée. Les conventions d'interface,
d'action avant observation, de préparations, de quantificateurs et de mémoires
sont celles de RESEARCH_QUESTION.md et TP39.

## Portée exacte

On conserve T3,k1, les huit populations entières positives, c,h>0, le support
dur contenu dans1000/P10 et le support doux contenu dans p10/A<B. Les masses
nulles sont admises. On suppose x=w=X>u>z>0, λ=z/X, ν=u/X, donc
0<λ<ν<1. Le triangle doux est bas et s=+1. La région exclue est exactement
le simplexe0 du domaine correspondant dans `experiments/round39/line_domains.json` :
les sommets d'indices [0,1,2,3,4], en coordonnées (α,ρ,p,q), sont

    (0,1,0,0), (2/15,11/15,1/15,2/15), (1/7,5/7,0,0),
    (2/13,19/26,1/13,1/26), (2/9,13/18,1/9,1/18).

L'appartenance à ce simplexe suffit ; sa frontière est incluse lorsque les
tailles et rapports restent stricts. Le simplexe1 n'est pas exclu par ce
résultat. La réalisation IG n'est pas présumée pour un point de la relaxation.
Le complément TP39 transporte cette région vers1110/p01, triangle haut,
s=−1, par (α,ρ,p,q)→(1−α,1−ρ,p,q). Aucune phase entière supplémentaire
n'est fermée : le catalogue reste à36 cas signés ouverts.

## Projection et singularités

Employer Mhat=9pq(p+q)M et bhat=3pq b, τ=3(p+q)(2q−p)>0.
Les matrices de variation en θ et η sont notées Mt et Me. À ν fixé, poser

    Pν(X,Z)=(X,X−νZ,Z,νX,X),
    Kν=Pνᵀ Mhat(0,0) Pν, dν=Pνᵀ bhat,
    D=det Kν, (NX,NZ)=adj(Kν)dν.

Les deux identités quadratiques h=xy−x²+zu=0 et x(w−x)=0 sur cette
image impliquent PνᵀMtPν=PνᵀMePν=0. Les vraies rangées de stationnarité
imposent donc, sans hypothèse d'inversibilité,

    Kν(X,Z)=3(p+q)dν,
    D X=3(p+q)NX, D Z=3(p+q)NZ.

ST et la borne X≤1/2 impliquent ν>1/3, comme dans MP45. Le certificat
ci-dessous donne NZ>0 sur le simplexe0 et 1/3<ν<1. Puisque Z=z>0,
l'identité d'adjugée impose D>0, puis NX>0 puisque X>0. En particulier,
un candidat singulier est impossible dans cette région. Ni Ψ⁻¹ ni le
polynôme critique C ni une hypothèse de positivité définie ne sont employés.

## Masse ligne11

Poser vnum=Pν(NX,NZ) et R=Mhat(0,0)vnum−bhat D. Les pivots y et w,
contrôlés aussi directement avec Mt et Me, donnent

    θ=Ry/(τ NX), η=−(Ry+Rw)/(τ NX).

La masse dure normalisée de la ligne11 vaut m11=3μ1−3−θ−η. Par conséquent,

    m11=[(3μ1−3)τ NX+Rw]/(τ NX)=−H/(τ NX),
    H=−Rw−(3μ1−3)τ NX.

Le second certificat donne H>0. Le dénominateur est strictement positif,
donc m11<0, contradiction. La preuve utilise la stationnarité complète et
les bornes physiques ; elle ne transforme pas une fenêtre partielle en selle.

## Certificat et vérification

Deux polynômes sont certifiés après retrait exact de monômes positifs et,
pour H, d'un facteur p+q. Le changement ν=1/3+2t/3, 0<t<1, donne des
degrés Bernstein respectifs (7,3) et (10,4). Les6325 coefficients comprennent
4709 positifs et1616 nuls. Les faces où tous les coefficients pertinents
s'annulent sont exclues par p,q>0 et 2p−q,2q−p>0. Aucun facteur s'annulant
dans l'intervalle physique de ν n'est retiré.

Le constructeur utilise les différences de paires du modèle40 ; le checker
reconstruit M et b avec les comptes de catégories du modèle45. Il retrouve
NX et NZ à partir de l'équation radiale affine

    Qrad=β(ψX+νψu)−(bX+νbu)V+Θ=NZ−λ NX,

puis vérifie les identités d'adjugée. Il recalcule chaque coefficient par
une formule combinatoire directe, inverse la conversion et inspecte les31
faces paramétriques non vides. Dix mutations de portée, signe, coefficients,
facteurs et faces sont rejetées. Voir `experiments/round46/reverse_verification.json`.

Les essais sur le simplexe voisin, y compris avec la borne plus forte
ν>(p+q)/(p+4q), restent mixtes et sont conservés. Cela ne prouve ni une
selle admissible dans ce simplexe, ni une impossibilité générale.
