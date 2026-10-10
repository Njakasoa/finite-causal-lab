# Trois tours : projection sur les moyennes de blocs

Boucle27. Proposition de ClaudeOpus5.5High, contre-vérifiée par root et
Sol6.1Max. Preuve analytique ; pas de formalisation compilée ni nouveauté
revendiquée. Conserver le contrat et toutes les mémoires d’IG. Fixer T=3,
m,r et une classe CP ; l=m−r. Les deux marges de couche restent séparées.

Pour un profil delta, noter delta_bar sa moyenne dans chacun des blocs
(mode,type), et W=||delta_bar||²=m/(lr) Σ_t sigma_t², où sigma_t est la
somme haute dans le mode t. La projection n’est PAS supposée être un profil
CP entier ; F est ici prolongée à tous les vecteurs rationnels tangents.

**TP.** Avec alpha de UR et lambda_perp=2+alpha>0,

    F(delta)≥F(delta_bar)=W/lambda_perp.                (TP.1)

Si delta est constant par bloc, on a donc F(delta)=N/lambda_perp.
Tout tel profil CP ayant N>N0 est strictement exclu de l’optimum global.

Preuve. Le groupe des permutations internes à chaque bloc préserve P.
Un tenseur invariant sous ce groupe est uniforme à motif de types fixé.
Pour une couche à un haut, ses trois masses de motifs sont forcées par les
marges hautes ; pour une couche à deux hauts, les trois masses sont forcées
par les marges basses. Les couches à zéro ou trois hauts ont un seul motif.
Toutes ces masses coïncident avec B0 ; c’est donc l’unique tenseur invariant.

La convexité de F et son invariance donnent F(delta_bar)≤F(delta). Puisque
delta_bar est lui-même invariant, symétriser tout B ne peut augmenter son
énergie ; le minimum est atteint en B0. La formule UR et le centrage haut
Σsigma_t=0 donnent exactement W/(2+alpha). Ce dernier centrage exclut le
contraste commun de types, dont la valeur propre est différente.

Pour un profil constant par bloc, W=N. Le témoin UR vérifie

    E0=(N0−W0)/2+W0/(2+alpha)≤N0/(2+alpha),

car alpha≤0 et W0≤N0. Dès N>N0, E(delta)>E0, ce qui prouve l’exclusion
globale. Cela ne prouve pas que tous les autres profils non minimaux soient
exclus, et ne s’étend pas sans argument aux couches intermédiaires à T>3,
où les marges ne déterminent plus les masses de tous les motifs.

TP fournit aussi la borne combinée max{g(N),W/(2+alpha)} avec GN, sans
supposer une décomposition additive de F entre les deux sous-espaces.
Une telle additivité n’est pas établie hors de B0 fixé.
