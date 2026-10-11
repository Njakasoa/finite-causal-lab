# Audit de l'appel Claude49

Un seul appel réellement lancé, après l'autorisation explicite de transmettre
le prompt préparé49. L'essai antérieur a été refusé par le contrôle automatique
avant tout démarrage ; il ne constitue pas un deuxième appel au modèle.
Aucun autre document joint, aucun outil Claude activé. Le modèle demandé et
rapporté est claude-opus-5-5, effort high ; exécution normale408,152s.
Aucun timeout d'exécution : les retours d'observation ne relancent pas le
processus. Cette règle persiste pour les prochains appels.

La réponse propose une identité annulant les corrections de rang un sur le
support twoA haut. Son argument est repris et explicité dans
proofs/extreme_stationarity_obstruction.md ; les comptes indépendants45
adaptés vérifient22identités polynomiales et rejettent huit mutations dans
experiments/round49_extreme/verification.json. Claude n'a pas exécuté ce
contrôle : l'audit exact est effectué localement après sa réponse.

L'exclusion utilise la borne λ<1/4 de EG40 et la borne physique X≤1/2.
Le calcul algébrique seul ne vérifie pas ces hypothèses ; leurs contrats
et l'argument de signe sont relus séparément. Aucune extrapolation aux
collisions dotées de colonnes supplémentaires positives, à tout IG ou à
une priorité historique. L'autorisation49 ne doit pas être réinterprétée
comme une autorisation d'envoyer des documents supplémentaires.
