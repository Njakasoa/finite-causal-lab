#!/usr/bin/env python3
"""Record the compiled true class-limit frontier without rewriting history."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
r = read(REPO / 'experiments/lean_global_20261012/validation_039/verification.json')
assert sha(REPO / 'reports/claims.json') == read(HERE / 'registry_integration.json')['registry_after_sha256']
assert r['goal_complete'] is False
a = r['development_attempts']
heading = '## Lean : limite entière générale par classe et densité énergétique — 14 octobre 2026'
text = f'''{heading}

**La limite normique entière générale par classe est compilée.** Pour chaque format fixé m,T≥2 et 0<r<m, Lean construit D≥0, une même famille finie de profils centrés et une période suffisante P>0 avant toutes les classes s<P. Dans chacune, le minimum variationnel sur les couples orientation/profil possédant une vraie graine naturelle GH de cette classe est fini et atteint par un couplage IG faisable. Le vrai écart q_n³(M_qn−λ_qn) converge vers ce minimum pour TOUTE suite q_n→∞ finalement congrue à s modulo P. M_q optimise tous les tenseurs naturels de masse mq+r ; λ_q est le vrai minimum relaxé. La graine n’est jamais supposée minimisante. Les constantes de classes différentes ne sont pas affirmées égales et la période n’est pas déclarée minimale.

**La borne supérieure est construite depuis le candidat énergétique atteint.** La densité rationnelle conserve exactement masse, marges, degrés et support nul dans chaque fibre IG, puis les énergies convergent aussi en EReal, +∞ inclus. Une vraie référence canonique transportée permet de rendre le support dominant positif à coût énergétique arbitrairement petit, puis de rationaliser sans perdre cette positivité. G038 récupère des tenseurs naturels de profil exact sur toute la classe avec offset cellulaire borné. Le défaut AM–GM et le Poincaré de couche localisent tous les vrais maximiseurs, bords inclus. Le test inverse normalisé restitue chacun exactement ; compacité et expansion G036 majorent la vraie norme. Cette majoration donne le limsup du minimum entier ; G037 donne le liminf. Le cas exceptionnel T=2 à reste nul emploie M=λ exact et une constante de classe nulle, sans coercivité supposée.

**FCL-075 intégral et le raccord causal restent ouverts.** Restent classification et positivité des classes obstructives, critère complet du noyau et formule pseudo-inverse, constantes des déficits inverse-puissance et correspondances complètes D6/générales/opérationnelles. Une récupération directe des cibles irrationnelles peut encore être formalisée séparément ; la preuve de limite entière traite déjà les optimiseurs irrationnels par approximation énergétique. FCL-073 causal, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G039](experiments/lean_global_20261012/validation_039/verification.json) couvre **434 modules et 2761 déclarations publiques auditées**, dont 80 nouvelles. Les 421 objets et 1117 entrées G038 sont conservés ; 13 modules fraîchement recompilés, 46 contrôles de génération, 9 dépendances épinglées, {len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f} s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les {a['attempts']} essais, dont {a['failed_or_timed_out_attempts']} échecs, conservent {a['files']} traces exactes. Registre : 262 affirmations et 41 jalons formels. Les 28 fichiers manuscrits 0.2–0.15 et 155 artefacts de vérification antérieurs sont préservés ; synchronisation 0.16 en cours.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Consultation abstraite ciblée sur la normalisation terminée en 120.520 s, un tour et 14134 tokens de sortie, dont 8454 de raisonnement, sans fichier privé joint. CLI WSL, plafond 128000 tokens et 45 minutes strictes, sans relance automatique ni Batch. Les résultats retenus sont contre-vérifiés et compilés indépendamment. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.

'''
targets = []
for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md'):
    path = REPO / name
    old = path.read_text()
    assert heading not in old, name
    end = old.index('\n') + 1
    targets.append((path, old[:end] + '\n' + text + old[end:]))
for path, content in targets:
    path.write_text(content)
print(json.dumps({'status': 'PASS_G039_LOCAL_STATE_SYNC', 'goal_complete': False}))
