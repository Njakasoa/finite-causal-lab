#!/usr/bin/env python3
"""Integrate G044 after independent math and pre-registry checks."""
import copy
import hashlib
import json
from pathlib import Path
import sys
from verify import HERE,REPO,FOLDER,STATUS,BASE,read,sha,write,preservation,scope_inputs,check_artifacts

DOCUMENTS=('README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md')
REGISTRY=REPO/'reports/claims.json'
CERT=FOLDER/'verification.json'
ENTRY='LEAN-GENERAL-D6-CLASS-CONSTANT-20261014'


def evidence():
    baseline,prior,_=preservation(check_registry=False)
    scope,inventory=scope_inputs();r=read(CERT)
    check_artifacts(FOLDER,r,prior,scope,inventory)
    review=read(HERE/'independent_global_review.json')
    assert review['status']=='PASS_G044_INDEPENDENT_GLOBAL_REVIEW'
    assert review['independent'] is True and 'luna' in review['reviewer'].lower()
    assert review['blocking_findings']==[] and review['returncode']==0
    assert review['verification_sha256']==sha(CERT) and review['performed_before_registry_mutation'] is True
    assert review['review_sha256']==sha(HERE/'reviews/luna_global_review.md')
    assert review['counts']=={'modules':len(r['builds']),'audited_declarations':r['audited_declarations'],
        'new_audited_declarations':r['new_audited_declarations'],
        'freshly_recompiled_modules':r['freshly_recompiled_modules'],'generation_checks':len(r['generation'])}
    assert len(r['builds'])==489 and r['freshly_recompiled_modules']==2 and len(r['generation'])==51
    completion=read(HERE/'independent_requirements_math_review.json')
    assert completion['status']=='PASS_G044_ORIGINAL_GOAL_MATHEMATICAL_REQUIREMENTS'
    assert completion['independent'] is True and 'luna' in completion['reviewer'].lower()
    assert completion['verification_sha256']==sha(CERT) and completion['blocking_findings']==[]
    assert completion['unverified_mathematical_requirements']==[]
    assert completion['review_sha256']==sha(HERE/'reviews/luna_requirements_math_review.md')
    assert completion['objective']==read(HERE/'goal_checkpoint.json')['goal']['objective']
    assert completion['full_lab_solved'] is False and completion['novelty_established'] is False
    assert read(HERE/'goal_checkpoint.json')['goal']['status']=='active'
    return baseline,scope,inventory,r,completion


def section(r,inv):
    return f'''## Lean : raccord des constantes D6 et clôture du périmètre demandé — 14 octobre 2026

**Le raccord D6/général est compilé sur les classes compatibles.** Pour m=16, T=3, r=10, une même borne D, famille finie et période suffisante P sont construites depuis le terminal IG général. Si s<P possède un témoin q0 avec q0%P=s et q0%45=7, la vraie constante variationnelle de cette classe vaut gamma·pencilEnergy(theta), gamma=2025/524288, pour la racine physique theta explicitement isolée. Le vrai gap normique tend vers cette constante et les deux déficits opérationnels vers trois fois cette valeur. Le raccord utilise les identités des vrais minima et l’unicité des limites sur q0+45P·n. Aucune égalité n’est affirmée pour une classe incompatible ni entre toutes les classes. Le degré algébrique six est attaché à la même constante.

**Le périmètre original FCL-073/075 est établi dans son contrat.** Pour m,T≥2 et 0<r<m fixés, G034–G044 couvrent tous les vrais minimiseurs, les degrés des deux couches, la famille finie des profils centrés, le développement scalaire, la limite IG atteinte par classe, les supports singuliers et la pseudo-inverse, la récupération nécessaire au limsup, les classes nulles/strictement positives et les conséquences opérationnelles. Une machine commune sert toutes préparations et politiques modulaires adaptatives ; action avant observation, temps externe et toute mémoire persistante comprise dans m états. Les approximants rationnels sont exactement normalisés ; une atteinte rationnelle générale n’est pas annoncée. L’audit indépendant vérifie les exigences mathématiques originales ; la finalisation vérifie séparément registre, documents et préservation.

Le [certificat G044](experiments/lean_global_20261012/validation_044/verification.json) couvre **489 modules et {r['audited_declarations']} théorèmes publics audités**, dont {r['new_audited_declarations']} nouveaux ; {inv['compiled_non_theorem_declarations']} autre(s) déclaration(s) explicite(s) sont compilées. Les 487 objets et 2117 entrées G043 sont préservés ; 2 modules fraîchement recompilés, 51 contrôles de génération et {len(r['source_sha256'])} entrées gelées. Rejeu {r['elapsed_seconds']:.3f} s et contre-vérification indépendante avant registre. Registre : 262 affirmations et 46 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; une nouvelle version locale pourra incorporer G042–G044.

**Le labo général reste ouvert.** Les témoins construits D/P ne sont pas identifiés sans preuve à la période précise IG.1 et à la liste précise IG.2. Une période raffinée ne descend pas automatiquement à une période plus grossière. Les mémoires privées mises à jour, la mesure complète Ω×paths, T=0/1 spectral et autres interfaces sont des extensions distinctes du contrat initial. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et audit primaire d’antériorité restent séparément ouverts. Ni résolution de tout le labo, ni période minimale, ni limite unique sans classe, ni nouveauté ou priorité ne sont revendiquées. Claude Opus 5.5 High / Sol Max / Luna Max conservés ; CLI Claude, 128000 tokens de sortie maximum et 45 minutes strictes. Tout local, sans commit, push ni publication.

'''


def integrate():
    assert not (HERE/'integration.json').exists()
    baseline,scope,inv,r,completion=evidence()
    before=read(HERE/'registry_before.json');assert sha(REGISTRY)==baseline['registry_before']['sha256']
    data=copy.deepcopy(before)
    remaining=('Périmètre original FCL-073/075 établi par G034–G044 dans le contrat fixé m,T≥2, 0<r<m et interface modulaire, '
        'après audit indépendant des exigences mathématiques. Les témoins suffisants D/P ne sont pas identifiés à IG.1/IG.2 précis ; '
        'ces identifications historiques et les variantes de mémoire/interface/horizon restent distinctes. Le labo général, '
        'FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent ouverts. '
        'Aucune nouveauté, résolution totale du labo, période minimale ni limite unique sans classe ne sont affirmées')
    for claim in data['claims']:
        if claim['id'] not in {'FCL-073','FCL-075'}:continue
        old=[i for i,s in enumerate(claim['status']) if s.startswith('FCL-073 et FCL-075 intégraux restent ouverts')]
        assert len(old)==1
        claim['status'][old[0]]=remaining
        claim['status'].append('G044 : raccord du vrai minimum variationnel IG général aux constantes D6 sur chaque classe compatible ; mêmes données D/P et coefficients gamma·E pour le gap, 3gamma·E pour les deux déficits. Égalité par unicité des limites, hypothèses et restriction de classe explicites, aucune énergie/profil ou limite postulés')
        for path in [*inv['sources_sha256'],str(CERT.relative_to(REPO)),
          str((HERE/'scope.json').relative_to(REPO)),str((HERE/'reviewed_inventory.json').relative_to(REPO)),
          str((HERE/'reviews/root_research_review.md').relative_to(REPO)),
          str((HERE/'reviews/luna_final_research_review.md').relative_to(REPO)),
          str((HERE/'reviews/luna_requirements_math_review.md').relative_to(REPO))]:
            if path not in claim['evidence']:claim['evidence'].append(path)
    data['formal_verifications'].append({'id':ENTRY,'date':'2026-10-14','status':STATUS,'language':'Lean 4',
      'lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],'base_commit':r['base_commit'],
      'verification':str(CERT.relative_to(REPO)),'verification_sha256':sha(CERT),'compiled_modules':len(r['builds']),
      'audited_declarations':r['audited_declarations'],'new_audited_declarations':r['new_audited_declarations'],
      'new_compiled_non_theorem_declarations':inv['compiled_non_theorem_declarations'],
      'freshly_recompiled_modules':2,'preserved_compiled_modules':487,'previous_milestone_inputs_preserved':2117,
      'frozen_inputs':len(r['source_sha256']),'generation_checks':51,'elapsed_seconds':r['elapsed_seconds'],
      'scope':scope,'original_goal_mathematical_requirements_verified':True,'full_lab_solved':False,
      'novelty_established':False,'external_publication':False})
    old_note='45 jalons formels (dernier G043)';assert data['note'].count(old_note)==1
    data['note']=data['note'].replace(old_note,'46 jalons formels (dernier G044)')
    inserted=section(r,inv);staged={};chain={}
    for relative in DOCUMENTS:
        path=REPO/relative;old=path.read_text()
        assert sha(path)==baseline['previous_final_integrity']['state_documents_sha256'][relative]
        end=old.index('\n')+1;new=old[:end]+'\n'+inserted+old[end:]
        staged[path]=new;chain[relative]={'before_sha256':sha(path),'after_sha256':hashlib.sha256(new.encode()).hexdigest()}
    assert len(data['claims'])==262 and len(data['formal_verifications'])==46
    backups=HERE/'integration_baseline';assert not backups.exists()
    for relative in (*DOCUMENTS,'manuscripts/degree_six/README.md'):
        target=backups/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes((REPO/relative).read_bytes())
    REGISTRY.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    for path,content in staged.items():path.write_text(content)
    write(HERE/'integration.json',{'status':'PASS_G044_LOCAL_INTEGRATION','verification_sha256':sha(CERT),
      'registry_before_sha256':baseline['registry_before']['sha256'],'registry_after_sha256':sha(REGISTRY),
      'documents':chain,'inserted_section':inserted,'original_goal_math_verified':True,'full_lab_solved':False})
    print('PASS_G044_LOCAL_INTEGRATION')


def final_check():
    assert not (HERE/'final_integrity.json').exists()
    baseline,scope,inv,r,completion=evidence();integration=read(HERE/'integration.json')
    before=read(HERE/'registry_before.json');data=read(REGISTRY)
    assert sha(REGISTRY)==integration['registry_after_sha256'] and integration['verification_sha256']==sha(CERT)
    assert len(data['claims'])==262 and len(data['formal_verifications'])==46
    changed=[]
    for old,new in zip(before['claims'],data['claims']):
        if old!=new:changed.append(old['id'])
        assert set(old)==set(new)
        for key in old:
            if old['id'] not in {'FCL-073','FCL-075'} or key not in {'status','evidence'}:assert old[key]==new[key]
    assert changed==['FCL-073','FCL-075']
    assert data['formal_verifications'][:-1]==before['formal_verifications'] and data['formal_verifications'][-1]['id']==ENTRY
    for key in before:
        if key not in {'claims','formal_verifications','note'}:assert data[key]==before[key]
    for relative in DOCUMENTS:
        path=REPO/relative;content=path.read_text();piece='\n'+integration['inserted_section']
        assert sha(path)==integration['documents'][relative]['after_sha256'] and content.count(piece)==1
        assert hashlib.sha256(content.replace(piece,'',1).encode()).hexdigest()==integration['documents'][relative]['before_sha256']
        assert sha(HERE/'integration_baseline'/relative)==integration['documents'][relative]['before_sha256']
    assert sha(REPO/'manuscripts/degree_six/README.md')==baseline['previous_final_integrity']['state_documents_sha256']['manuscripts/degree_six/README.md']
    result={'status':'PASS_GENERAL_D6_CLASS_CONSTANT_FINALIZATION','math_validation_sha256':sha(CERT),
      'previous_final_integrity_sha256':baseline['previous_final_integrity']['sha256'],
      'independent_global_review_sha256':sha(HERE/'independent_global_review.json'),
      'independent_global_review_note_sha256':sha(HERE/'reviews/luna_global_review.md'),
      'independent_math_requirements_review_sha256':sha(HERE/'independent_requirements_math_review.json'),
      'independent_math_requirements_review_note_sha256':sha(HERE/'reviews/luna_requirements_math_review.md'),
      'compiled_modules':len(r['builds']),'audited_declarations':r['audited_declarations'],
      'new_audited_declarations':r['new_audited_declarations'],
      'new_compiled_non_theorem_declarations':inv['compiled_non_theorem_declarations'],
      'freshly_recompiled_modules':2,'generation_checks':51,'frozen_inputs_preserved':len(r['source_sha256']),
      'registry_claims':262,'registry_formal_verifications':46,'registry_sha256':sha(REGISTRY),
      'state_documents_sha256':{p:sha(REPO/p) for p in (*DOCUMENTS,'manuscripts/degree_six/README.md')},
      'session_notes':str((HERE/'notes/session.md').relative_to(REPO)),'session_notes_sha256':sha(HERE/'notes/session.md'),
      'post_validation_artifacts_sha256':{str(p.relative_to(REPO)):sha(p) for p in HERE.iterdir() if p.is_file() and p.name!='final_integrity.json'},
      'integration_baseline_sha256':{str(p.relative_to(REPO)):sha(p) for p in (HERE/'integration_baseline').rglob('*') if p.is_file()},
      'original_goal_mathematical_requirements_verified':True,'local_administrative_requirements_verified':True,
      'goal_status_at_finalization':'active','goal_status_update_pending':True,
      'full_lab_solved':False,'novelty_established':False,'external_publication':False,'base_commit':r['base_commit']}
    write(HERE/'final_integrity.json',result)
    print(json.dumps({'status':result['status'],'sha256':sha(HERE/'final_integrity.json'),'goal_status_update_pending':True}))


if __name__=='__main__':
    assert sys.argv[1:] in (['integrate'],['final-check'])
    integrate() if sys.argv[1]=='integrate' else final_check()
