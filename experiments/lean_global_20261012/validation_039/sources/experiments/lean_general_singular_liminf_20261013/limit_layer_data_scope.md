# Degrés IG limites — aucune stationnarité imposée

`GeneralTensorGHLimitLayerData` prouve (finiteGHA/q)→m−h et ghLowerLayerDegree/q→igLowerDegreeSlope, h=Tr mod m. Il réutilise la limite supérieure G034 et l'identité de masse, puis la stabilisation du véritable indice GH. Les cas h=0, k=0 et k=T−1 sont conservés. Le résidu fini supérieur lorsque h=0 n'est pas supprimé du problème fini.

Sous les convergences effectives A_n(e)/q_n→B(e) et centeredLayerDeviation_n→δ, la correction divisée par q_n s'annule. Les degrés de couche de B sont donc exactement les pentes IG, sans prémisse de stationnarité de B. Pour des données naturelles de masse mq+r, marges q/q+1 et support GH adjacent, les masses exactes des deux couches sont dérivées par `gh_amplitude_layer_masses` : elles entraînent le centrage mode par mode de δ. Les marges unitaires de B entraînent sa masse m.

La convergence cellulaire et celle du profil restent des hypothèses explicites ; ce module ne construit pas la sous-suite, ni tous les profils/graines, ni un minimiseur de l'énergie. La positivité stricte, connexité, inversibilité et atteinte restent absentes. Le pont causal, les bornes supérieures et la limite entière générale par classe ne sont pas clos.
