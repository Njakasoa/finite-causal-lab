#!/usr/bin/env python3
"""Record compiled global curvature and integer norm upper bound; full goal stays open."""
from pathlib import Path
import hashlib,json
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
status='PASS_LEAN_GLOBAL_CURVATURE_INTEGER_NORM_UPPER'
reports=[(p,json.loads(p.read_text())) for p in SESSION.glob('validation_*/verification.json')]
REPORT,r=sorted((p,r) for p,r in reports if r['status']==status)[-1]
assert len(r['builds'])==107 and r['audited_declarations']==686
assert r['new_audited_declarations']==57 and r['global_curvature_closed_domain_formalized']
assert r['integer_norm_gap_upper_q_minus_three_formalized']
assert not r['full_tensor_norm_asymptotic_formalized']
assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
p=REPO/'reports/claims.json'
assert sha(p)==r['registry_before_sha256']
original=json.loads(p.read_text());registry=json.loads(p.read_text())
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==11
entry_id='LEAN-GLOBAL-CURVATURE-INTEGER-NORM-UPPER-20261012'
entry={'id':entry_id,'status':status,'date':'2026-10-12','base_commit':r['base_commit'],
 'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
 'scope':'Global quantitative AM-GM curvature on the entire closed product of three '
 'independent nonnegative l3 unit spheres, including zero coordinates. Central graph '
 'completion and weighted coercivity are constructed. Exact central tangent and '
 'bounded first-layer residual yield, for every natural q>=7200, the actual '
 'minimum gap 0<=M_q-lambda_q<=C0/q^3, with '
 'C0=64*1800*16^2*48^2*47*2880^2=26488523603312640000. '
 'The integer competitor and every positivity, mass, margin and error hypothesis '
 'are discharged by universal rounding. Full asymptotic limit, stability, Taylor, '
 'recovery, causal reduction and historical catchup remain open.',
 'modules':list(r['builds']),'audited_declarations':686,'new_audited_declarations':57,
 'allowed_logical_axioms':r['allowed_logical_axioms'],'new_axioms':False,'sorry':False,
 'native_decide':False,'remaining_obligations':r['remaining_obligations'],
 'novelty_established':False,'external_publication':False,
 'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
 'source_manifest':r['source_sha256'],'elapsed_seconds':r['elapsed_seconds'],
 'replay_batches':r['replay_batches']}
entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
rel=str(REPORT.relative_to(REPO))
title='Lean : courbure globale au bord et majorant de norme en q⁻³ — 12 octobre 2026'
batches=' et '.join(f'{b["elapsed_seconds"]:.3f}s' for b in r['replay_batches'])
brief=(
 '**La courbure globale et le majorant effectif sont compilés.** Pour tout entier '
 'q≥7200, sans restriction de congruence, Lean prouve '
 '0≤M_q−λ_q≤C0/q³ pour les véritables minima tensoriels, avec '
 'C0=64·1800·16²·48²·47·2880²=26488523603312640000. La courbure '
 'porte sur trois vecteurs ℓ3 indépendants et tout leur domaine fermé, '
 'coordonnées nulles comprises. Le graphe central, sa coercivité, la tangente '
 'exacte et le résidu d’ordre1/q sont démontrés ; les hypothèses de masse, '
 'marges, support, positivité q/7200 et erreurs<2880 sont déduites du '
 'constructeur entier universel. La constante du manuscrit est conservée.\n\n'
 f'Le [rejeu intégral]({rel}) valide **107 modules, 686 déclarations auditées '
 f'dont 57 nouveaux théorèmes**, en deux lots bornés ({batches}). '
 'Chaque module est recompilé ; sources, objets et journaux du premier lot '
 'sont contrôlés avant reprise. Aucun avertissement, sorry ou nouvel axiome. '
 'Les138entrées du jalon précédent et les4976fichiers historiques protégés '
 'sont conservés. Douze jalons formels, toujours262affirmations scientifiques.\n\n'
 '**Le point2 complet reste ouvert.** Prochaines obligations : stabilité '
 'des maximiseurs, estimations de Taylor, extraction et récupération, puis '
 'limite complète. Le raccord causal, les conséquences et le rattrapage '
 'historique restent dans le périmètre. Manuscrit/PDF inchangés, priorité '
 'historique non établie ; tout local, sans commit ni publication.\n')
updates={}
def prepend(path,text):
 old=path.read_text();assert title not in old
 first,rest=old.split('\n',1)
 updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for n in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
 prepend(REPO/n,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
prepend(REPO/'manuscripts/degree_six/README.md',
 'Manuscrit0.2 et PDF WSL20pages inchangés. La courbure globale, bord inclus, '
 'et la proposition complète de majoration uniforme C0/q³ sont compilées '
 'pour les véritables minima, tous les q≥7200, avec la constante du manuscrit. '
 f'[Rejeu complet](../../{rel}) :107modules,686déclarations auditées, '
 '57nouveaux théorèmes. La limite complète, le raccord causal, les '
 'conséquences et l’antériorité restent à achever ; tout local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Majoration entière préalable uniforme de la norme en q⁻³ | Ouvert ; construction entière close, courbure et contrôle du gradient restent à formaliser |'
assert old in t
t=t.replace(old,'| Majoration entière préalable uniforme de la norme en q⁻³ | Compilé et audité : TensorIntegerNormUpper.integer_norm_gap_upper ; tous les q≥7200, C0 exact du manuscrit, véritable minimum entier et vraie relaxation |')
t=t.replace('| Courbure globale et contrôle du bord des simplexes | Ouvert |', '| Courbure globale et contrôle du bord des simplexes | Compilé et audité : TensorGlobalCurvature, domaine fermé entier, trois vecteurs indépendants, constantes14155776 et83165184 |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,107modules,686déclarations auditées '+\
 'dont57nouveaux théorèmes. Courbure globale au bord, tangente centrale exacte '+\
 'et majorant effectif C0/q³ clos. Stabilité, Taylor, extraction, récupération, '+\
 'limite tensorielle complète, raccord causal et rattrapage historique ouverts.\n'
updates[p]=t
for n in ['tensor_limit_obligations.md','integer_upper_next_steps.md','curvature_direct_next_steps.md']:
 p=SESSION/n
 old=p.read_text();first,rest=old.split('\n',1)
 updates[p]=first+'\n\n## Frontière après le rejeu '+REPORT.parent.name+'\n\n'+\
 'La courbure globale au bord, la tangente exacte, le contrôle du résidu et '+\
 'le majorant effectif de norme C0/q³ sont désormais compilés et audités : '+\
 '107modules,686déclarations dont57nouvelles. Le théorème final '+\
 'integer_norm_gap_upper porte sur tous les q≥7200 et les véritables '+\
 'minima, sans hypothèses de faisabilité ou de stabilité supposées. '+\
 'La suite ouverte est la stabilité, Taylor, extraction et récupération '+\
 'pour la limite complète, puis le raccord causal et le rattrapage '+\
 'historique. Le plan antérieur ci-dessous est conservé comme historique.\n\n'+rest.lstrip('\n')
mods={'QuantitativeAMGM','CentralGraphEnergy','TensorReferenceCoordinates',
 'CentralGraphCoercivity','TensorCubicDisplacements','TensorAMGMTangent',
 'TensorGlobalCurvature','TensorCentralWeighted','TensorCentralResidual',
 'QuadraticEnvelope','TensorIntegerNormUpper','GlobalCurvatureAudit'}
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
 if p.name.split('_DegreeSix_')[-1].split('.')[0] in mods]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
 'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : courbure globale et majorant de norme\n\n'+\
 brief.replace('(experiments/','(../../experiments/')+\
 '\nLes sources et journaux des essais sont conservés : '+\
 f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '+\
 f'maximum{stats["maximum_seconds"]:.3f}s. Dix-sept générateurs et neuf '+\
 'dépendances figées contrôlés. Rejeu : `timeout 590s python3 -B '+\
 'experiments/lean_global_20261012/verify_curvature.py`, puis `--resume '+\
 REPORT.parent.name+' '+r['phase1_sha256']+'`. Premier lot60modules, '+\
 'second47modules, avec contrôles des empreintes avant reprise et après '+\
 'chaque lot. Un processus Lean, deux threads. Les262affirmations '+\
 'scientifiques et les onze entrées formelles antérieures restent '+\
 'inchangées. Objectif intégral actif, sans réseau, sous-agent, commit '+\
 'ou publication.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
 'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path=REPO/'reports/claims.json'
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items():p.write_text(t)
actual=json.loads(registry_path.read_text())
for f in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
 assert actual[f]==original[f]
assert actual['formal_verifications'][:-1]==original['formal_verifications']
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in r['source_sha256'].items())
integrity={'status':status,'verification':rel,'formal_entry':entry_id,
 'historical_protected':len(protected),'historical_sources_unchanged':True,
 'previous_milestone_inputs_preserved':r['previous_milestone_inputs_preserved'],
 'registry_prior_entries_preserved':True,'development_attempts':stats,
 'global_curvature_closed_domain_formalized':True,
 'integer_norm_gap_upper_q_minus_three_formalized':True,
 'full_tensor_norm_asymptotic_formalized':False,'goal_complete':False,'no_commit':True,
 'registry_sha256':sha(registry_path),'replay_batches':r['replay_batches'],
 'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'curvature_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(r['builds']),'audited_declarations':686,
 'new_theorems':57,'formal_entries':len(actual['formal_verifications']),
 'replay_batches':r['replay_batches'],'elapsed_seconds':r['elapsed_seconds']},ensure_ascii=False))
