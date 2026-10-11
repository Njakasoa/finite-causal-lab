# Échec de raccord initial

Commande : python3 -B experiments/round50_scalar/profile_probe.py.
L'appel source(s) utilisait build(s,'low'), héritant du défaut event="p01"
du modèle49 copié. L'assertion triangle=='low' and event=='collision'
a arrêté le processus avant toute projection ou diagnostic (exit1).
Correction : build(s,'low','collision'). Aucun calcul scientifique fautif
n'a été accepté. Le lancement suivant a terminé1373profils en4,855s.
