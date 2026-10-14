#!/usr/bin/env python3
"""Record the checked classwise lower-limit frontier and preserve history."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=REPO/'experiments/lean_global_20261012/validation_037/verification.json';r=read(p)
assert r['status']=='PASS_LEAN_GENERAL_MINIMIZER_EXTRACTION_AND_CLASS_LOWER' and r['goal_complete'] is False
assert sha(REPO/'reports/claims.json')==read(HERE/'registry_integration.json')['registry_after_sha256']
a=r['development_attempts']
claude=read(REPO/'experiments/claude_general_singular_limsup_abstract_20261013/run.json')
consultation_status='en cours, avec paramètres conservés localement' if claude['status'] in {'RUNNING','STARTING'} else 'terminée et archivée séparément, sans statut de preuve Lean'
text=f'''## Lean : extraction des vrais minimiseurs, atteinte et liminf IG par classe — 13 octobre 2026

**Les convergences IG ne sont plus des prémisses de l’extraction.** Pour m,T≥2 et 0<r<m fixés, toute suite q_n→∞ de vrais minimiseurs naturels possède une sous-suite strictement croissante où l’orientation haute et le profil centré sont exactement constants. Les cellules A/q et le vrai écart q³(M−λ) convergent conjointement, avec un cluster réel L dans [0,C], C construit par G033. Le tenseur limite satisfait toutes les contraintes IG fermées, le profil est centré et son énergie physique est ≤L. Zéros et supports déconnectés sont admis ; l’orientation peut différer entre modes.

**Le minimum énergétique de classe est fini et atteint, et minore le vrai liminf.** Une borne D et sa famille finie G034 sont choisies une seule fois avant toutes les périodes P>0 et tous les résidus s<P. Le domaine variationnel conserve uniquement les couples (high,δ) de cette famille possédant une VRAIE graine naturelle structurée de la classe à q≥2mT, sans exigence de minimalité de cette graine, et les couplages B faisables pour la même orientation. Les fibres vides contribuent +∞. La compacité de B et la semi-continuité inférieure de l’énergie EReal donnent l’atteinte ; un candidat fini est construit par extraction depuis les vrais minimiseurs de q=s+Pn. Pour toute suite divergente restant finalement dans la classe, ce minimum variationnel minore le liminf EReal exact de q³(M−λ). Aucune graine, convergence, valeur optimale ou limite de cluster n’est postulée dans le terminal global.

**L’égalité de limite IG et le pont causal général restent ouverts.** Une graine à une taille ne prouve pas une récupération sur toute la classe. Restent transport des incréments/orientations, récupération de tous les profils ensemencés, densité et régularisation rationnelles, limsup, période explicite suffisante pour l’égalité, positivité des classes obstructives, formule pseudo-inverse complète, correspondances D6/générales/opérationnelles et causal général FCL-073. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité restent ouverts. Le goal intégral demeure actif et non achevé.

Le [certificat G037](experiments/lean_global_20261012/validation_037/verification.json) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouvelles. Les 395 objets et 735 entrées G036 sont conservés ;{r['freshly_recompiled_modules']} modules fraîchement recompilés,{len(r['generation'])} contrôles de génération, 9 dépendances épinglées,{len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f}s, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les{a['attempts']} essais, dont{a['failed_or_timed_out_attempts']} échecs, conservent{a['files']} traces exactes. Registre : 262 affirmations et 39 jalons formels. Les 24 fichiers manuscrits 0.2–0.13 et 110 artefacts de vérification antérieurs sont préservés ; synchronisation 0.14 en cours.

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. La nouvelle consultation abstraite ciblée sur le limsup est {consultation_status} ; elle ne fournit aucune prémisse à G037. CLI WSL en un tour, 128000 tokens de sortie maximum et 45 minutes strictes, aucun code source joint, pas de relance automatique. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.

'''
targets=[]
for name in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md']:
 path=REPO/name;s=path.read_text();heading='## Lean : extraction des vrais minimiseurs, atteinte et liminf IG par classe';assert heading not in s;end=s.index('\n')+1;targets.append((path,s[:end]+'\n'+text+s[end:]))
for path,content in targets:path.write_text(content)
print(json.dumps({'status':'PASS_G037_LOCAL_STATE_SYNC','goal_complete':False}))
