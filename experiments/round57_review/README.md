# Tour57 — contre-revue énergétique EF56

Base `6e108536`. Travail Sol6.1Max, séparé de la construction root.
Langage standard Python, calcul rationnel exact, aucun solveur ou agent
supplémentaire. Aucune modification d'un lot antérieur.

Deux résultats distincts sont examinés :

- **EE57**, preuve analytique dans
  `proofs/energetic_exclusion_ef56.md` : sous les hypothèses T4, groupes2+2
  et huit catégories positives, les sept orbites EF56 ne peuvent être
  simultanément serrées à un potentiel énergétique global optimal. D'autres
  orbites serrées sont permises. Cette preuve seule ne traite pas les
  extrémités à six orbites du segment.
- **SO57**, contre-revue favorable du certificat root et de
  `proofs/four_round_scalar_optimum.md` : pour m9,T4,r5,q≡6mod40,
  E=16854/7949 et C_IG=4494400/558234423. Toute complétion du segment
  fermé EF56 est séparée de cette énergie par au moins15730400/63186601.

Les deux contrôles autonomes n'importent aucun code historique ni root :

```bash
python3 -B experiments/round57_review/check_exchanges.py --output /tmp/ee57-replay.json
python3 -B experiments/round57_review/check_scalar.py --output /tmp/so57-review-replay.json
```

`check_scalar.py` lit uniquement les données de
`experiments/round57_exact/certificate.json`. L'option `--certificate`
permet d'indiquer un autre fichier. Chaque contrôle est limité à540secondes
par alarme ; les exécutions de référence durent respectivement environ
0,003et0,006seconde. Les options `--output` évitent de modifier les sorties
gelées. Voir `review.md`, `errors.md` et le manifeste pour la portée,
les incidents conservés et les empreintes.

Les vérifications finies soutiennent les preuves analytiques. Elles ne
constituent ni une formalisation compilée, ni une classification universelle
des circuits de rang5, ni une revendication de nouveauté historique.
