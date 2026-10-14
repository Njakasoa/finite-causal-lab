#!/usr/bin/env python3
"""Prepend the checked G038 frontier while preserving every previous section."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
r = read(REPO / 'experiments/lean_global_20261012/validation_038/verification.json')
assert sha(REPO / 'reports/claims.json') == read(HERE / 'registry_integration.json')['registry_after_sha256']
assert r['goal_complete'] is False
a = r['development_attempts']
heading = '## Lean : régularisation singulière et récupération entière orientée — 13 octobre 2026'
text = f'''{heading}

**L’énergie singulière et le retour canonique sont compilés.** L’énergie IG est un supremum EReal sur tous les potentiels centrés. Pour tout mélange (1−η)B+ηB0, avec B0 non négatif, η→0 et finalement 0≤η<1, son énergie converge vers celle de B, y compris +∞. La faisabilité est conservée lorsque B et B0 appartiennent à la même fibre IG. La domination quadratique transfère un majorant réel explicite sans supposer la finitude de toutes les énergies. Les permutations indépendantes des labels de chaque mode transportent exactement domaines, degrés, profils, objectifs, énergie étendue et graines ; les permutations ramenant une orientation donnée au profil canonique sont construites.

**Une seule période positive précède toutes les données de récupération.** Pour m,T≥2 et 0<r<m, Lean construit P>0 avant q0, les groupes hauts, la graine et la cible. Pour toute orientation possédant r labels hauts par mode, toute vraie graine naturelle A0 de structure GH à q0≥2mT et toute cible IG faisable rationnelle B de cette orientation, il construit des tenseurs naturels pour chaque q≥q0 dans la classe q0 modulo P. Marges, support GH et profil centré sont exacts ; les cellules normalisées convergent vers B et |A(e)−qB(e)| possède une borne commune à toutes les tailles et cellules. La graine et les tenseurs récupérés ne sont pas déclarés minimiseurs énergétiques. Ni densité rationnelle ni récupération des cibles irrationnelles ne sont encore prouvées.

**Le contre-exemple exceptionnel est intégré et relié au vrai B0.** À m=4,T=2,r=2,q=16, une graine naturelle structurée et un couplage IG faisable ont une énergie +∞ à la pente physique 1/2. La direction grossière xK est dans le noyau de la référence canonique B0, contrairement au contraste haut-bas uniforme, d’énergie quadratique 4. L’orthogonalité de δ à xK ne suffit donc pas à assurer une énergie finie pour tout couplage plus déconnecté. Le prototype antérieur et ses 63 artefacts restent intacts ; sa promotion à G038 complète les ouvertures historiques décrites plus bas sans réécrire les archives.

**Le limsup général reste ouvert.** G037 conserve l’extraction des vrais minimiseurs et le minimum énergétique fini, atteint, minorant le vrai liminf de chaque classe. Restent la densité affine rationnelle exacte, la majoration de la vraie norme bords inclus et le limsup récupérant ce minimum, puis l’égalité de limite, le critère complet du noyau, la positivité des classes obstructives et les conséquences D6/générales/opérationnelles. Le pont causal général FCL-073, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G038](experiments/lean_global_20261012/validation_038/verification.json) couvre **421 modules et 2681 déclarations publiques auditées**, dont 105 nouvelles. Les 410 objets et 905 entrées G037 sont conservés ; 11 modules fraîchement recompilés, 45 contrôles de génération, 9 dépendances épinglées, {len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f} s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les {a['attempts']} essais, dont {a['failed_or_timed_out_attempts']} échecs, conservent {a['files']} traces exactes. Registre : 262 affirmations et 40 jalons formels. Les 26 fichiers manuscrits 0.2–0.14 et 128 artefacts de vérification antérieurs sont préservés ; synchronisation 0.15 en cours.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Aucun nouvel appel Claude pour ce lot : la consultation abstraite terminale antérieure est corrigée et vérifiée indépendamment. CLI WSL, un tour, 128000 tokens de sortie maximum et 45 minutes strictes, sans relance automatique ni Batch. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.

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
print(json.dumps({'status': 'PASS_G038_LOCAL_STATE_SYNC', 'goal_complete': False}))
