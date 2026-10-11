# Validation ciblée42

Base8126c3ca7a0e8b8259253aec44858d5c49b04426.
Les expériences anciennes≤41 ne sont pas rejouées.415tests passent ;
les fichiers scientifiques historiques sont comparés au commit de base.

```bash
PYTHONPATH=src python3 -B -m unittest discover -s tests -v
python3 -B experiments/round42_lower/check.py --all
python3 -B -m experiments.round42.reproduce
python3 -B experiments/round42_lower/reproduce.py --baseline
```

Le checker LP42 est exécuté par Sol, après correction de la sérialisation,
puis son rapport et son empreinte sont conservés. Le dernier contrôle
ne répète pas la conversion. Root exécute l’affectation round_forty_two
extraite de reproduce.main par AST, après initialisation d’un inventaire
portant explicitement le statut UNVALIDATED_INVENTORY_ONLY. Seul le succès
des six sous-audits remplace ce statut par PASS. La commande --all du
reproducer LP42 est vérifiée statiquement dans le lanceur ; le mode
--baseline est exécuté pour contrôler manifeste et mutations.

Le script d’intégration local est
`/tmp/finite-causal-round42-validation.py`. Les commandes publiques ci-dessus
et le lanceur global suffisent à rejouer les contrôles après le gel.
Le rapport exclut honnêtement la répétition du wrapper LP42 --all ;
le contrôleur qu’il appelle a effectivement exécuté toutes les cartes.

103mutations distinctes :96certificats,3manifestes,4géométriques.
L’échec tuple/liste, les rapports exacts, les paramètres des tentatives
négatives et l’unique appel Claude sont conservés dans leurs dossiers.
Chaque expérience est bornée sous600s ; Claude a le délai1800s autorisé.
