#!/usr/bin/env python3
"""Record the fully audited actual scalar relaxation identity; full goal stays open."""
from pathlib import Path
import hashlib
import json
SESSION = Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/experiments/lean_global_20261012')
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
status = 'PASS_LEAN_ACTUAL_RELAXATION_SCALAR_IDENTITY'
reports = []
for p in SESSION.glob('validation_*/verification.json'):
    r = json.loads(p.read_text())
    if r['status'] == status:
        reports.append((p,r))
assert reports, 'No successful complete replay'
REPORT, report = sorted(reports)[-1]
assert len(report['builds']) == 81 and report['audited_declarations'] == 561
assert report['new_audited_declarations'] == 37
assert report['actual_relaxation_scalar_formula_formalized']
assert report['actual_relaxed_minimum_first_order_formalized']
assert not report['full_tensor_norm_asymptotic_formalized']
assert not report['general_cp_iff_formalized']
assert all(sha(REPO/p)==h for p,h in report['source_sha256'].items())
registry_path = REPO/'reports/claims.json'
assert sha(registry_path)==report['registry_before_sha256']
original = json.loads(registry_path.read_text())
registry = json.loads(registry_path.read_text())
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 8
entry_id = 'LEAN-ACTUAL-RELAXATION-SCALAR-IDENTITY-20261012'
entry = {
    'id':entry_id,'status':status,'date':'2026-10-12','base_commit':report['base_commit'],
    'language':'Lean 4','lean':report['lean'],'mathlib_commit':report['dependencies']['mathlib'],
    'scope':'Exact identity for every natural q>=6 between the actual real tensor '
            'relaxation retaining integral margins, the constructed scalar maximum '
            'and the actual norm of the central reference tensor. Independent '
            'three-vector l3 tests, all-layer chord lower bound, balanced minimizer '
            'derived rather than assumed, weighted AM-GM norm bound covering boundary '
            'competitors, and stationary reference margins proved. Actual lambda_q/q '
            'tends to 1. Full q^3 tensor-gap limit, general CP sufficiency, causal '
            'reduction and historical formal catchup remain open.',
    'modules':list(report['builds']),'audited_declarations':report['audited_declarations'],
    'new_audited_declarations':report['new_audited_declarations'],
    'allowed_logical_axioms':report['allowed_logical_axioms'],
    'new_axioms':False,'sorry':False,'native_decide':False,
    'remaining_obligations':report['remaining_obligations'],
    'novelty_established':False,'external_publication':False,
    'verification':str(REPORT.relative_to(REPO)),'verification_sha256':sha(REPORT),
    'source_manifest':report['source_sha256'],'elapsed_seconds':report['elapsed_seconds']}
entry.update({k:v for k,v in report.items() if k.endswith('_formalized')})
registry['formal_verifications'].append(entry)
report_rel = str(REPORT.relative_to(REPO))
title = 'Lean : identité exacte de la relaxation scalaire — 12 octobre 2026'
brief = (
    '**Pour tout q≥6, le véritable minimum relaxé λ_q est égal au maximum '
    'scalaire et à la norme du tenseur central de référence.** La minoration '
    'utilise un vrai test ℓ3 à deux niveaux sur toutes les couches0à3 ; le '
    'minimiseur équilibré est construit, sans symétrie ou support central '
    'supposés. La majoration découle d’un certificat AM–GM pondéré contre '
    'tous les vecteurs indépendants admissibles, y compris au bord. Les '
    'marges pondérées stationnaires sont calculées exactement. Lean prouve '
    'aussi q+5/8≤λ_q≤q+1 pour q≥6 et λ_q/q→1.\n\n'
    f'Le [rejeu intégral]({report_rel}) passe en {report["elapsed_seconds"]:.3f}s : '
    '**81modules,561déclarations auditées dont37nouveaux théorèmes**, sans '
    'avertissement,sorry ni nouvel axiome. Les102entrées du jalon précédent '
    'et les4976fichiers historiques protégés sont conservés. Le registre '
    'contient neuf jalons formels et toujours262affirmations scientifiques.\n\n'
    '**Le point2 complet reste ouvert.** Prochaine obligation : construire '
    'un majorant entier uniforme d’ordre q⁻³, puis prouver courbure, stabilité, '
    'Taylor, extraction et récupération pour conclure la limite complète. '
    'CP général, raccord causal et rattrapage historique restent dans le '
    'périmètre. Manuscrit/PDF inchangés, priorité historique non établie ; '
    'objectif actif, tout local, sans commit ni publication.\n')
updates = {}
def prepend(p,text):
    old=p.read_text();assert title not in old
    first,rest=old.split('\n',1)
    updates[p]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
for n in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
    prepend(REPO/n,brief)
prepend(REPO/'formal/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/')+
    '\nCe jalon ferme l’identité scalaire qui restait ouverte aux checkpoints '
    'antérieurs conservés ci-dessous. La limite du défaut entier q³(M_q−λ_q) '
    'ne découle pas de la seule identité de relaxation.\n')
prepend(REPO/'manuscripts/degree_six/README.md',
    'Manuscrit et PDF inchangés. Le compagnon Lean prouve désormais, pour '
    'tout q≥6, l’identité du vrai minimum relaxé avec le maximum scalaire '
    'et la norme du tenseur de référence, ainsi que λ_q/q→1. '
    f'Rejeu :81modules,561déclarations auditées ; voir [validation](../../{report_rel}). '
    'Le majorant entier en q⁻³ et la limite complète restent ouverts. Tout reste local.\n')
p=REPO/'formal/degree_six/FORMALIZATION_PLAN.md';t=p.read_text()
old='| Identifier le vrai minimum relaxé au quotient scalaire | Ouvert ; équilibrage compilé, minoration par les couches et norme exacte de référence restent à démontrer |'
assert old in t
t=t.replace(old,'| Identifier le vrai minimum relaxé au quotient scalaire | Compilé et audité : TensorTwoLevelTest, TensorScalarLower, TensorWeightedNorm, TensorReferenceWeighted, TensorRelaxationScalar ; égalité exacte pour tout q≥6, norme réelle de référence et λ_q/q→1 |')
t+='\nDernier jalon :'+REPORT.parent.name+' PASS,81modules,561déclarations auditées '+\
   'dont37nouveaux théorèmes. L’identité scalaire de la vraie relaxation est '+\
   'close pour q≥6. Prochaine étape : majorant entier préalable uniforme '+\
   'd’ordre q⁻³, puis courbure et stabilité globale. Le point2 complet, CP '+\
   'général, réduction causale, conséquences et rattrapage historique restent ouverts.\n'
updates[p]=t
p=SESSION/'tensor_limit_obligations.md';t=p.read_text()
t+='\n## Identité scalaire désormais compilée et auditée\n\n'+\
   REPORT.parent.name+' passe :81modules,561déclarations dont37nouveaux théorèmes. '+\
   'L’étape3 est close : minoration par un test normalisé à deux niveaux et '+\
   'par la corde des quatre couches, majoration AM–GM pondérée et marges '+\
   'stationnaires du tenseur de référence. Pour tout q≥6, le vrai lambda_q '+\
   'égale scalarReference et norm(referenceTensor q) ; lambda_q/q→1. '+\
   'Étapes4à9 et rattrapage au-delà de D6 restent ouverts.\n'
updates[p]=t
p=SESSION/'scalar_relaxation_next_steps.md';t=p.read_text()
t=t.replace('Plan de preuve pour le point2, à formaliser. Il ne constitue pas un nouveau\nthéorème compilé.',
    'Plan historique du raccord scalaire, désormais compilé et audité par '+REPORT.parent.name+'.\nLes étapes au-delà de cette identité restent ouvertes.')
t=t.replace('Les deux preuves de valeur décrites ci-dessous restent à formaliser.',
    'Les deux preuves de valeur décrites ci-dessous sont maintenant compilées et auditées :\nTensorScalarLower et TensorReferenceWeighted, réunies dans TensorRelaxationScalar.')
updates[p]=t
attempts=[json.loads(p.read_text()) for p in SESSION.glob('attempt_*.json')
          if p.name.split('_DegreeSix_')[-1].split('.')[0] in {
              'TensorTwoLevelTest','TensorScalarLower','TensorWeightedNorm',
              'TensorReferenceWeighted','TensorRelaxationScalar','TensorScalarAudit'}]
stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
       'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
p=SESSION/'session.md'
updates[p]=p.read_text()+'\n## Jalon : identité scalaire de la véritable relaxation\n\n'+\
    brief.replace('(experiments/','(../../experiments/')+\
    '\nLes preuves conservent les4096cellules, les trois vecteurs indépendants et '+\
    'les marges entières. Aucun axiome de formule scalaire, de stationnarité ou '+\
    'de symétrie d’un minimiseur n’est ajouté. Les erreurs de développement '+\
    'sont archivées avec sources, commandes, sorties et empreintes : '+\
    f'{stats["attempts"]}tentatives, dont{stats["failed_attempts"]}échecs ; '+\
    f'maximum{stats["maximum_seconds"]:.3f}s. Quatorze générateurs et neuf dépendances '+\
    'figées vérifiés. Commande : `timeout 590s python3 -B experiments/lean_global_20261012/'+\
    'verify_tensor_scalar.py > experiments/lean_global_20261012/tensor_scalar_replay.log 2>&1`. '+\
    'Un processus Lean au rejeu, deux threads, plafond540s par compilation. Les262affirmations '+\
    'et toutes les entrées préexistantes sont conservées ; neuvième jalon formel séparé. '+\
    'Objectif intégral actif, sans accès réseau, sous-agent, commit ou publication.\n'
baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
         'manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in baseline['files'].items() if p not in allowed}
assert all(sha(REPO/p)==h for p,h in protected.items())
registry_path.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
for p,t in updates.items():p.write_text(t)
actual=json.loads(registry_path.read_text())
for field in ['claims','external_source_audits','manuscript_drafts','manuscript_outputs']:
    assert actual[field]==original[field]
assert actual['formal_verifications'][:-1]==original['formal_verifications']
assert all(sha(REPO/p)==h for p,h in protected.items())
assert all(sha(REPO/p)==h for p,h in report['source_sha256'].items())
integrity={'status':status,'verification':report_rel,'formal_entry':entry_id,
    'historical_protected':len(protected),'historical_sources_unchanged':True,
    'previous_milestone_inputs_preserved':report['previous_milestone_inputs_preserved'],
    'registry_prior_entries_preserved':True,'development_attempts':stats,
    'actual_relaxation_scalar_formula_formalized':True,
    'full_tensor_norm_asymptotic_formalized':False,'general_cp_iff_formalized':False,
    'goal_complete':False,'no_commit':True,'registry_sha256':sha(registry_path),
    'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in updates}}
(SESSION/'tensor_scalar_final_integrity.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':status,'modules':len(report['builds']),
    'audited_declarations':report['audited_declarations'],'new_theorems':report['new_audited_declarations'],
    'formal_entries':len(actual['formal_verifications']),'elapsed_seconds':report['elapsed_seconds']},ensure_ascii=False))
