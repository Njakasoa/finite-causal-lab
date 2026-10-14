# Version 0.2 de l'article et du supplément — journal des changements

Date : 14 octobre 2026. Auteur des corrections : Claude Opus 5.5 (Claude Code), à partir de la [revue indépendante](../independent_review_opus_20261014/REPORT.md).

## Livrables

| Fichier | Rôle |
|---|---|
| `manuscripts/lab_review/main_v0_2.tex` / `.pdf` | article, 22 pages (0.1 : 21) |
| `manuscripts/lab_review/supplement_v0_2.tex` / `.pdf` | supplément, 127 pages (0.1 : 123) |

- Les fichiers 0.1 et le ZIP 0.1 sont intacts ; leurs empreintes ont été revérifiées.
- Les sources 0.2 sont des copies de la 0.1, modifiées uniquement par les scripts de ce dossier : `edit_main.py`, `edit_bibliography.py`, `edit_supplement.py`, `edit_pass2.py`. Chaque remplacement doit correspondre à une seule occurrence, sinon le script n'écrit rien.
- Les empreintes sont dans `verification.json`.

## Nature des changements

Aucun nouveau théorème, aucune nouvelle formalisation Lean, aucun nouveau calcul de recherche. Les changements portent sur :
- les niveaux de validation ;
- l'exposition des preuves ;
- l'antériorité et la bibliographie.

Les 262 entrées du catalogue restent identiques au texte 0.1, donc à `catalogue_english.json`. Les remarques de relecture sont placées avant le catalogue.

## Article (`main_v0_2.tex`)

| Constat de la revue | Correction |
|---|---|
| `3<E*<4` présenté comme [L] | Th. « Reference class of degree six » : l'encadrement est marqué [X] (Annexe A), hors de l'énoncé compilé ; E* est défini |
| E* non défini | E* = (2m/c²)C_s = min F(B,δ), avec F = δᵀ(L_B\|_U)^†δ si δ ⊥ ker, +∞ sinon (formulation corrigée en seconde passe) |
| Antériorité : corrélations temporelles | Introduction et §« Methods, scope, and prior art » : BFK 2019, Kleinmann 2011, Vieira–Budroni 2022, Hoffmann 2018, Spee 2020, Mao 2022, Brierley 2015 ; la contribution candidate est restreinte au contrat VT minimax à étiquette adversariale, à la valeur tensorielle entière, au critère et aux constantes de classe |
| Prop. « Uniform bit » | « for any T » ; la valeur découle de Kubjas–Rosen, th. 4.1 ; le cas T=2 vient d'Aaronson et al. |
| Norme multilinéaire | Friedland–Gaubert–Han cité ; la normalisation générale en T renvoie à l'énoncé compilé |
| Prop. static | Zhang–Li–Guo, th. 2 cité ; renvoi FCL-053 et FCL-054 |
| Phrase BEH trop forte | BEH donne la borne inférieure via la représentation en blocs ; sa réalisation concerne des graphes simples ; la réalisation pour T=2 vient du critère d'atteinte de l'article |
| Renvoi « zero-weight histories » sans cible | Remplacé par l'identifiant Lean `preparation_tv_le` et son emplacement dans le supplément |
| Réserves Lean absentes | Graine privée (univers fixé, singletons mesurables) ; c≠0 pour la dichotomie laplacienne |
| Portée des bornes de degré par rapport à C_s | Th. 32 et th. « three rounds » : la borne vaut pour les classes satisfaisant les hypothèses du profil canonique |
| Formulations | « one-parameter rational pencil whose direction has rank ≤ 4 » ; ℓ → ℓ_N dans le th. m+1 ; figure 1 : Y_t → O_t |
| Bibliographie | `cao` : Z. Wang ; versions publiées de lu, cao, kubjas, glasser, aaronson et zhang ; 8 nouvelles entrées |

## Supplément (`supplement_v0_2.tex`)

| Constat | Correction |
|---|---|
| Prop. PB trop condensée | Nouvelle remarque `rem:PB-details` : (i) domaine du potentiel, avec un calcul montrant que le sup non centré égale le sup centré ; (ii) symétrie des modes ; (iii) l'étape de retour est abrégée, et la conclusion est compilée dans `DegreeSix.Balancing.physical_global_pb` (G003, forme générale G028) |
| P₀=2700 dit « sufficient period » | Désormais « the period used for this instance », distincte du P de Lean |
| Justification du réseau 1/90 | (1/45)ℤ suffit, à cause des dénominateurs 9 et 15 |
| Représentation en blocs absente | Nouveau paragraphe dans « Prior art and scope » |
| Antériorité | Paragraphes FGH, corrélations temporelles, préparations fixes et composition ; les 6 entrées bibliographiques jusque-là non citées le sont désormais |
| ε_D | Défini comme ε_N avec N=D |
| Congruences | 2q−10≡4 (9), q−5≡2 (15) |
| Annexe A | Borne supérieure écrite 3008137596435651958/10¹⁸ |
| Notation s (classe et succès) | σ_q dans la Prop. `prop:d6-compatible` |
| « natural witness » contre « actual seed » | Phrase d'équivalence ajoutée |
| Note de lecture | FCL-036 (autre classe de ressources) et FCL-055 (conjecture réfutée) ; remarques sur FCL-062, FCL-077 (C_s = 0 dans la classe) et FCL-233 (quantificateurs ; voir aussi FCL-254 et FCL-262) |
| Annexe M | Commentaire résiduel « Proposed insert » supprimé ; dépendances citées par identifiant FCL ; justification de g ≤ 2 et de la moyenne sur le stabilisateur ; conditions génériques (G1)–(G3) énumérées ; spécialisation justifiée par base de Gröbner (zéros et pôles des coefficients et des cofacteurs) ; connexité de la référence hors T=2, r=m/2 ; restriction de portée par rapport à C_s |
| Annexe N | Dépendances par identifiant ; origine des colonnes et des coûts du transport ; signes x,z,u,w ≥ 0 tirés de FCL-165 ; substitution de couche 2 ; catégories absentes (FCL-170) ; étape p* ∈ q(θ*)+H, par convexité et unicité, signalée comme ajoutée en 0.2 ; prix renommés π_K et π_L |
| Coefficient de positivité (Prop. 1.2) | Terme d'ordre η^j avec 1 ≤ j ≤ 2 |
| Provenance | Paragraphe « Version 0.2 » ; le ZIP 0.1 n'a pas été reconstruit |

## Contrôles

- **Seconde passe.** Une relecture indépendante (sous-agent) des passages modifiés a trouvé :
  - un défaut bloquant : la formule « E* = min δᵀL^†δ » est fausse sans la condition d'orthogonalité, avec un contre-exemple exact où le support est déconnecté ;
  - quatre points mineurs et quelques formulations.

  Tout est corrigé dans `edit_pass2.py`.
- **Points confirmés par cette relecture :**
  - remarque PB (i)–(iii) et lecture de `physical_global_pb` ;
  - connexité de la référence ;
  - dérivation du transport, échange de couche, catégories absentes et argument d'unicité ;
  - FCL-077 et FCL-233 ;
  - aucune référence ni citation indéfinie ; toutes les clés sont citées.
- **Compilation hors ligne.** Tectonic 0.17.0 (`--untrusted --only-cached`) : 0 Overfull, 0 référence indéfinie, 0 « ?? » dans le texte extrait.
- **Métadonnées des références nouvelles ou modifiées** : vérifiées le 14 octobre 2026, en lecture seule, sur l'API arXiv et Crossref.

## Non fait (reste ouvert)

- **Revue visuelle page par page** : non faite. Il n'y a pas de rastériseur PDF dans WSL, et poppler n'est pas installé ; seuls des contrôles textuels ont été faits.
- **Lemme Lean pour `3<E*<4`** : non ajouté. L'encadrement est marqué [X].
- **Thèse de Ganardi** (√2−1) : non citée, faute de métadonnées vérifiées.
- **Lisibilité du catalogue** (formules ASCII) : laissée telle quelle, pour garder l'identité avec `catalogue_english.json`.
- **Conflits de notation** : seuls s/σ et ℓ/ℓ_N ont été traités.
- **Registre** : `reports/claims.json` n'est pas modifié ; FCL-062 y garde l'ancienne formulation « partielle ».
- **ZIP de revue** : non reconstruit. Les chemins personnels et les sources `.tools` sont toujours dans le ZIP 0.1.
- **Versionnement** : aucun commit ni push à la date du changelog ; le dépôt a ensuite été publié sur GitHub le 14 octobre 2026 (commit `ab237de` pour ce dossier).
