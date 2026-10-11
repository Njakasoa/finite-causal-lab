# Découverte et diagnostics59

Les deux refined_*.json conservent les raffinements des profils58 non
convergés. Seul le m29 a motivé la reconstruction exacte O59 séparée.
Le m33 redevient scalaire ; son ancien écart était numérique.

alignment_scan.py teste les deux alignements, graine59002, profilsT3à7,
réservoir500, au plus100exécutions et330secondes de recherche avant arrêt.
Chaque optimisation est bornée individuellement. Les sorties sont des
indices flottants, jamais une preuve d'optimalité ou d'impossibilité.

Le scan des deux alignements a terminé100profils en78,414s, graine59002,
réservoir500 construit en1978tirages. Aucun candidat ne passe simultanément
les deux seuils de décalage et le seuil de gap. Ce résultat borné n'établit
aucune union universelle. Les itérés les plus éloignés des deux plans sont
conservés dans alignment_refinement_queue.json pour une éventuelle reprise.
