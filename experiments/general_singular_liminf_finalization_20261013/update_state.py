#!/usr/bin/env python3
"""Record the checked local frontier without changing historical notes."""
from pathlib import Path
import hashlib
import json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=REPO/'experiments/lean_global_20261012/validation_036/verification.json';r=read(p)
assert r['status']=='PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF' and r['goal_complete'] is False
assert sha(REPO/'reports/claims.json')==read(HERE/'registry_integration.json')['registry_after_sha256']
s=r['general_singular_ig_liminf_scope'];a=r['development_attempts']
assert s['gh_exact_raccord_completed'] is True and s['full_singular_limit'] is False
text=f'''## Lean : noyau IG singulier et minoration conditionnelle des clusters — 13 octobre 2026

**Le vrai test normalisé IG est compilé, supports singuliers compris.** Au pas d’amplitude q⁻², le produit fini a un reste cubique contrôlé, le centrage pondéré est exact et la correction q⁴ du normaliseur est dérivée. Le test appartient finalement au vrai domaine de T vecteurs indépendants non négatifs de norme ℓT unitaire, bords inclus. L’énergie est un supremum EReal sur tous les potentiels centrés, pouvant valoir +∞. La bijection u=(m/T)x identifie exactement l’objectif −cδ·u/m−Q_B(u)/(2m) à l’objectif physique −cδ·x/T−mQ_B(x)/(2T²). Aucune inversibilité, connexité ni borne positive sur les cellules de B n’est supposée.

**Le raccord GH est exact dans sa portée conditionnelle.** Fixer m,T≥2,0<r<m, un choix high indépendant entre modes mais fixé le long d’un filtre non trivial, q→∞, et des tenseurs naturels de masse mq+r, marges q/q+1 et support GH adjacent finalement. Sous les convergences explicites A/q→B et profil centré→δ, Lean dérive les masses GH, l’évaluation de la référence égale au vrai minimum relaxé λ, qR→−scalarRootSlope·δ/m et les contraintes IG de B (non-négativité, marges unitaires, masse m, support et degrés limites), ainsi que le centrage de δ. Tout cluster fini L du vrai écart q³(norm(A)−λ) vérifie Φ(B,δ)≤L ; si Φ=+∞, cet écart diverge vers +∞. Le cas de reste de couche nul reste inclus.

**La limite IG entière générale et le pont causal restent ouverts.** Le lot ne construit pas l’extraction high/profil/B depuis tous les minimiseurs, ni le liminf global par classe. Restent transport des incréments, graines pour tous les profils/classes, densité et régularisation rationnelles, limsup, finitude et atteinte de l’énergie minimale, vraie limite entière complète et correspondances D6/générales/opérationnelles. FCL-073 conserve ses profils et son développement scalaire G034/G035, mais son pont causal général est ouvert. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées, correspondances historiques et antériorité restent ouverts. Le goal intégral demeure actif.

Le [certificat G036](experiments/lean_global_20261012/validation_036/verification.json) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouvelles. Les 381 objets et 695 entrées G035 sont conservés ; {r['freshly_recompiled_modules']} modules fraîchement recompilés, {len(r['generation'])} contrôles de génération, 9 dépendances épinglées, {len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f} s, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les {a['attempts']} essais de développement, dont {a['failed_or_timed_out_attempts']} échecs, conservent {a['files']} traces exactes. Deux journaux gardent des conseils informatifs ring_nf, sans avertissement ni erreur. Registre : 262 affirmations et 38 jalons formels. Les 20 artefacts manuscrits0.2–0.11 sont préservés ; synchronisation0.12 en cours.

Orchestration Claude Opus5.5High / Sol Max / Luna Max conservée. Le CLI Claude WSL garde un tour, plafond128000tokens de sortie et45minutes strictes, sans Batch ni relance automatique. La consultation abstraite terminée a fourni le plan analytique, ensuite implémenté et vérifié en Lean ; aucun fichier privé n’y était joint. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.

'''
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md']:
 path=REPO/name;old=path.read_text()
 assert '## Lean : noyau IG singulier et minoration conditionnelle des clusters' not in old
 end=old.index('\n')+1
 path.write_text(old[:end]+'\n'+text+old[end:])
print(json.dumps({'status':'PASS_G036_LOCAL_STATE_SYNC','goal_complete':False}))
