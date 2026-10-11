# Revue analytique de la projection inverse root46

Revue favorable du raccord et de la preuve finale MR46. Aucun calcul nouveau n'est effectué dans cette revue.
Elle n'est pas une prémisse du certificat ST+θ MS46.

Avec ν=u/X fixé, employer

    Pν(X,Z)=(X,X−νZ,Z,νX,X).

Les deux formes libres h=xy−x²+zu et x(w−x) s'annulent identiquement
sur cette image. Les restrictions quadratiques de Mt et Me y sont donc
nulles, même pour des masses au bord. La vraie stationnarité implique

    Kν(X,Z)=3(p+q)dν.

Cette équation est obtenue avant toute inversion. En notant D=det Kν et
(NX,NZ)=adj(Kν)dν, elle donne

    DX=3(p+q)NX, DZ=3(p+q)NZ.

Si le certificat indépendant établit NZ>0 et si Z=z>0 est physique,
la seconde identité force D>0. La première donne ensuite NX>0, puisque
X>0. Cela traite directement D=0, sans supposer Ψ positive définie ou
transporter le déterminant MD44 de l'autre paramétrisation.

Pour vnum=Pν(NX,NZ), poser R=Mhat0 vnum−bhat D. Les deux pivots libres
restent ceux du modèle40 : Qt_y=−τNX, Qe_y=0, Qt_w=Qe_w=τNX. Les rangées
y,w de la vraie stationnarité donnent

    θ=Ry/(τNX), η=−(Ry+Rw)/(τNX), θ+η=−Rw/(τNX).

La masse dure ligne11 vaut donc

    (3μ1−3)−θ−η = [Rw+(3μ1−3)τNX]/(τNX).

Ainsi H=−Rw−(3μ1−3)τNX>0 contredit sa non-négativité. Le raisonnement
utilise seulement les masses du vrai couplage et ses rangées de
stationnarité. Les sous-supports et masses nulles sont admis ; aucune
égalité critique C=0 ni stabilité du prix dual p10 n'est requise.
La borne ν>1/3 provient de ST et de λ<ν comme en MP45.

Portée annoncée par root : triangle bas/s+, simplex 0 seulement ; les
signes mixtes du simplex 1 n'ont aucune conclusion d'existence. La preuve
`proofs/middle_reverse_region.md` a été relue entièrement. Le rapport
`experiments/round46/reverse_verification.json` donne PASS en 4,590 s :
6 325 coefficients, 4 709 positifs, 1 616 nuls, dix mutations rejetées.
L'audit T0 indépendant de ce dossier vérifie les matrices Mt,Me et donc
les pivots y,w pour tout v, y compris après cette paramétrisation. Aucun
trou identifié ; l'exclusion reste régionale, sans phase entière fermée.
