# Revue indépendante Sol Max du workflow G041 — 14 octobre 2026

Statut : **PASS_G041_WORKFLOW_SOL_REVIEW**. Aucun blocage trouvé sur les
trois versions ci-dessous, confirmées stables par root et Luna. Cette revue
précède l'ouverture des barrières de gel/rejeu ; elle ne constitue pas un
certificat de rejeu G041 ni une autorisation de clôturer l'objectif intégral.

| Script | SHA-256 examiné |
|---|---|
| generate_audit.py | 7cbdca6bc24072596ee0fac4a7c5722e7bc6466a00476208c395a729d43d6f0e |
| prepare_scope.py | 90935038386953e3f7503a57455fd1ab73071fca59653bf80f7d9d487dc97ebc |
| verify.py | acf2f378a6acc080eabf405f3aa8d1cd84496924a139742aca8c644652e034fd |

Les trois scripts ont été lus entièrement dans leurs versions successives,
puis leurs empreintes ont été vérifiées avant et après le contrôle final.
Le générateur observe l'inventaire root final, épinglé par
`final_inventory_acceptance.json`, SHA-256
`66c13fef197b453bf713b2498590f03c4b4b041a6bb11a59cc5e82591b50a7c6`.
L'ordre des imports est topologique ; les 23 sources sont distinctes des 446
modules G040. Les 166 noms publics sont uniques, et le fichier
`GeneralCausalHorizonAudit.lean` existant est exactement le texte attendu.
Les 23 sources et leurs reçus de compilation propre correspondent à
l'acceptation root. Aucune génération ou compilation n'a été lancée par
cette revue.

Le contrôle final a appelé uniquement les fonctions de lecture
`ordered_modules`, `names`, `require_accepted_inventory`, `source_inventory`,
`source_text`, `manuscript_preflight_inputs`, `preserve` et `prior_artifacts`.
Il a vérifié les 1603 entrées G040, les 446 objets et journaux déjà archivés,
les 4976 fichiers historiques protégés, le registre 262/42, les groupes
32 manuscrits / 254 vérifications / 63 prototypes / 16 finalisations, les
dépendances épinglées et le commit de base. Les six fichiers de suivi
(registre et cinq documents) ont les mêmes empreintes avant et après.
Les imports ont utilisé `python3 -B`, avec les gardes main intactes.

Le runner réel partagé impose 540 secondes, puis SIGTERM et SIGKILL après
cinq secondes si nécessaire ; le rejeu appelle les commandes séquentiellement
avec Lean `-j2`. Les anciens objets sont recopiés et contrôlés, les seuls
24 modules nouveaux sont recompilés. Les ensembles de sources, axiomes,
générateurs, traces et empreintes sont contrôlés avant et après ; les erreurs
ou avertissements bloquent le certificat. L'exception PB historique emploie
son générateur gelé G028. Une recherche locale bornée n'est pas transformée
en assertion universelle par ce workflow.

Le préflight manuscrit 0.18 contrôle le draft et onze entrées de pipeline.
Le reçu `root_release.json`, créé après G041, est explicitement exclu de ce
gel : il n'y a pas de dépendance circulaire entre la preuve et sa publication
locale dans le manuscrit. Les notes de session mutables de root et Sol sont
exclues des entrées figées. Les revues scientifiques et tous les artefacts
de consultation Claude sont conservés ; la consultation reste distincte des
preuves indépendamment compilées.

Le domaine et les dix obligations ouvertes concordent exactement dans
prepare_scope et verify. Le modèle Machine existe pour tout T ; le terminal
minimax porte sur m>0, T≥2, |L|=mq+r>0 et une action neutre, avec état Fin m.
Le supremum sur toutes les préparations est réellement défini et identifié
au supremum ponctuel. La domination contrôlée couvre déjà les autres types
finis d'observation ; l'extension du minimax au-delà d'observations indexées
par L ou sans action neutre est distincte. Les identités/atteintes terminales
à T=0/1, budgets ≤m et padding, rationalisation générale, graines privées
persistantes, variantes d'histoire/mémoire/précédence, FCL-071 historique,
NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées,
correspondances historiques énergie/profil et antériorité restent ouverts.
FCL-073 et FCL-075 intégraux ainsi que l'objectif majeur ne sont pas clos.

Les barrières SCOPE_FREEZE_AUTHORIZED, FREEZE_AUTHORIZED et REPLAY_AUTHORIZED
étaient toutes False pendant le contrôle. Root ouvrira ensuite seulement
les cinq booléens de gel/rejeu/confirmation des claims, avec un reçu
`workflow_authorization.json` prouvant qu'il s'agit des seuls écarts aux
versions examinées. Tout autre changement réclame une nouvelle revue des
empreintes. Luna devra encore vérifier le vrai certificat après rejeu.

Un essai du contrôleur de revue a utilisé le mauvais nom
`verify.DOMAIN_DESCRIPTION` et s'est arrêté avec AttributeError avant les
contrôles de fond. Le contrôleur a été corrigé vers
`REQUIRED_DOMAIN_DESCRIPTION` et `REQUIRED_REMAINING_OBLIGATIONS` ; le contrôle
final complet a terminé avec code 0 en 0.814 seconde. Cette correction n'a
modifié aucun script cible. Aucun main, gel, rejeu, registre, document,
manuscrit ou goal n'a été exécuté ou modifié par la revue.
