# Certificats complets de masses PL67

Les trois cas56−,56+,57+ sont couverts par80simplexes. Le contrôle exact
reconstruit la stationnarité depuis l'énergie scalaire et vérifie396000
positions de coefficients,335447positifs,293faces exclues dont trois
singletons arithmétiques56+. Les singularités et masses nulles restent admises.

Rejouer le contrôle sans écraser la sortie archivée :

    python3 -B -m experiments.round67_co.check --output /tmp/round67-root.json

Le programme de découverte, distinct de ce vérificateur, est
full_mass_probe.py. Les trois fichiers allmass*.json conservent les témoins,
tentatives échouées et paramètres. Le builder certificate.py sélectionne
les témoins puis le vérificateur recalcule tous les signes et frontières.
Le booléen initial false des trois cellules56+ signifie qu'une ancre
continue manque ; l'exclusion entière/CP est contrôlée séparément.

Les diagnostics co*.json eteliminate*.json restent des résultats de
recherche, sans exclusion uniforme déduite. Le modèle indépendant Sol
et son contrôle figurent dans experiments/round67_review/.
