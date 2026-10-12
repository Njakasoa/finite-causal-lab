# Session — stabilité et courbure du manuscrit D6, 12 octobre 2026

Demande poursuivie: «Oui, continue avec les preuves de stabilité et de courbure pour rendre le manuscrit autonome, On garde tout en local.» Goal applicatif déjà actif à la reprise, sans budget de tokens; aucun nouveau goal créé. Base locale propre: `0214b188dd7c0f6cdb244789600405df61f2b6a1`. README, STATE et RESEARCH_QUESTION lus avant poursuite. Aucun sous-agent utilisé.

## Résultat de rédaction

`manuscripts/degree_six/main.tex`, version0.2, 7947 mots: preuves détaillées dans le corps du manuscrit pour le paramètre scalaire, les dérivées, la courbure globale au bord, la construction entière du majorant, les cinq étapes de stabilité, le calcul hessien et l’identification variationnelle complète. Le Laplacien préserve U par une formule explicite sur les sommes de modes. La réalisation canonique découle de CP dans le texte, sans rendre un fichier de graines nécessaire à cette preuve.

L’ordre logique évite toute circularité: majorant entier construit et prouvé avant la stabilité des minimiseurs; cette stabilité borne leurs profils; le passage variationnel utilise ensuite une borne inférieure valable aux singularités et une récupération après régularisation. La localisation des maximiseurs en q⁻² découle d’une estimation globale. Aucune égalité sur toute limite déconnectée, aucune connexion supposée pour les concurrents proches, aucun seuil structural minimal annoncés.

La relecture locale `manuscripts/degree_six/proof_review.md` suit seize obligations. Elle est celle du rédacteur et n’est pas présentée comme une nouvelle contre-revue indépendante. Le guide du manuscrit et les trois fichiers d’état indiquent le jalon achevé et le prochain travail proposé. Le registre reçoit une entrée éditoriale séparée0.2; les262affirmations, les huit audits historiques et l’entrée0.1 sont conservés sans modification de leur contenu.

## Vérifications exécutées

```bash
python3 -B experiments/manuscript_stability_20261012/check_stability.py > experiments/manuscript_stability_20261012/stability_check.log 2>&1
python3 -B experiments/round52/reproduce.py --report experiments/manuscript_stability_20261012/round52_replay.json > experiments/manuscript_stability_20261012/round52_replay.log 2>&1
python3 -B experiments/round53/reproduce.py --report experiments/manuscript_stability_20261012/round53_replay.json > experiments/manuscript_stability_20261012/round53_replay.log 2>&1
python3 -B experiments/manuscript_stability_20261012/verify_manuscript.py > experiments/manuscript_stability_20261012/transcription.log 2>&1
python3 -B experiments/manuscript_stability_20261012/verify_manuscript.py > experiments/manuscript_stability_20261012/transcription_final.log 2>&1
```

Python standard, entiers et Fraction; plafond540secondes par expérience. Calculs scientifiques séquentiels, au plus un script et son enfant de rejeu actifs. Aucun nouvel appel Claude: les anciens compteurs dans les rapports sont de la provenance hors ligne.

Le contrôle de stabilité passe en 3.892 secondes. Il vérifie les constantes c=45/128, Γ=2025/524288, γ=1/598789324800 et C₀=26488523603312640000; les96marges de B₀,47arêtes d’un arbre couvrant,45directions tangentes; les2700résidus q=7200,…,9899 de l’arrondi. Les cellules résiduelles sont relues indépendamment pour contrôler masses et marges. Au total3882600lignes sont réparées dans cette période. La translation exacte q↦q+2700 ajoute les planchers5/21 et conserve résidus et déficits. Les paramètres et empreintes des tenseurs sont conservés dans `construction_period.json`.

Cette vérification arithmétique ne démontre pas les inégalités universelles de stabilité ou de courbure. Leurs preuves analytiques figurent dans main.tex. Les résultats observés sur la construction ne sont pas attribués à tous les minimiseurs.

D6: PASS en 19.050 secondes, cinq contrôles hors ligne. NP53: PASS en 1.028 secondes, deux contrôles. Certificat, singularités, mutations et degré six conservés. Le contrôle de transcription final passe en 1.796 secondes: polynômes, faisceau, charges,14masses, normalisation,73renvois,56labels,15références et chemins locaux. Un premier contrôle était déjà PASS; après ajout de la formule des sommes de modes, seul le contrôle de transcription a été répété. Les lots scientifiques inchangés n’ont pas été rejoués inutilement.

## Conservation et compilation

`baseline_sha256.json` gèle les4415fichiers suivis du jalon0.1. Le contrôle final retrouve4409fichiers inchangés et six modifications autorisées: README, STATE, RESEARCH_QUESTION, registre, main.tex et guide du manuscrit. Tous les anciens dossiers d’expériences, les preuves sources, contre-exemples et échecs, ainsi que les audits d’antériorité sont intacts. Le manifeste0.1 reste le constat du jalon0.1; son manuscrit est récupérable au commit0214b18. Le nouveau manifeste constate0.2 séparément.

Une tentative du compilateur intégré pour0.2 renvoie encore `unavailable`: «Finish Windows sandbox setup in Codex Settings before compiling LaTeX». `compiler.json` conserve ce résultat. L’ouverture du source dans Codex est mise en file. Aucun PDF, installation TeX ou preuve formelle compilée annoncés. Les contrôles de références, environnements et accolades ne sont pas une compilation TeX.

Le lanceur système `codex-linux-sandbox` étant absent, les commandes nécessaires ont utilisé l’examen automatique avec portée locale. Aucun rejet de permission n’a eu lieu; l’indisponibilité du compilateur est une limitation de configuration distincte.

## Antériorité et suite proposée

Les quinze textes primaires ciblés et les huit dossiers partiels ou non vérifiés restent ceux de l’audit initial; aucun nouveau texte lu n’est annoncé. Aucune priorité historique ni nouveauté des méthodes de convexité, AM–GM ou perturbation n’est revendiquée.

Le jalon demandé, intégrer ces preuves pour une lecture autonome, est achevé dans le source. Prochain jalon proposé: relecture scientifique indépendante du manuscrit complet, approfondissement Kunert–Martin/Kiefer et vérification des versions finales/corrigenda. Auteurs, affiliations et disponibilité des artefacts restent à préciser avant soumission; compilation PDF quand l’environnement la permet. L’objectif scientifique majeur historique du labo et les pistes164/165 restent distincts et non atteints par ce jalon de rédaction.

Tout reste local: aucun push, dépôt public, contact, paiement, nouvelle licence ou transmission extérieure. Sauvegarde par un commit local limité aux six fichiers autorisés et aux nouveaux artefacts de ce jalon.
