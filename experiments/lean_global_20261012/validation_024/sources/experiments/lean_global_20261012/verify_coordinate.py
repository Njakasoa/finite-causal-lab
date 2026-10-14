#!/usr/bin/env python3
"""Frozen-source Hessian replay in three bounded batches, with local registration."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
ROOT=REPO/'formal/degree_six'
STATUS='PASS_LEAN_EXPLICIT_COORDINATE_GRADIENT_AND_HESSIAN'
ALLOWED={'propext','Classical.choice','Quot.sound'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text())
write=lambda p,v:p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
spec=importlib.util.spec_from_file_location('coordinate_audit_generator',SESSION/'generate_coordinate_audit.py')
generator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
NEW=['DegreeSix.'+m for m in generator.MODULES]+['DegreeSix.CoordinateCalculusAudit']
PRIOR_PATH=SESSION/'validation_023/verification.json'
PRIOR=read(PRIOR_PATH)
BASELINE=read(SESSION/'coordinate_baseline.json')
BEFORE=read(SESSION/'coordinate_registry_before.json')
MODULES=list(PRIOR['builds'])+NEW
assert len(MODULES)==len(set(MODULES))==250
NAMES=generator.names()
assert len(NAMES)==36
STOPS=[100,190,250]
SCOPE=('Actual probability Frechet coordinate gradient and Hessian for three independent Fin16 modes. '
       'Coordinate basis expansion and the first derivative margin formula hold for every real tensor and every strictly positive amplitude point, without a simplex assumption. '
       'Central reference gradients require explicit central support, total margins q+highIndicator, t>=1 and scalarStationarity(q,t)=0; no tensor nonnegativity is required. '
       'The residual is (1-t)*t^(1-3*sigma)*delta/3 with an integer exponent, and the constant component cancels for each mode-centered direction. '
       'Cell derivatives through order three vanish when any differentiated coordinate is absent; complete first and second coordinate formulas and same-mode zero entries are proved on the positive orthant. '
       'The uniform true Hessian has diagonal -32/9 times the total vertex margin, zero distinct same-mode entries and 16/9 times each two-vertex margin across modes, for arbitrary real two-layer weights. '
       'Feasibility gives diagonal -32/9. All coordinate limits hold at the constructed reference along arbitrary divergent natural nets and normalized cellwise tensor convergence, including singular limits. '
       'Under eventual central support, total margins and convergent first-layer errors, the actual residual coordinate gradient scaled by q converges to -15*delta/128. '
       'No derivative at a zero probability coordinate, actual admissible-segment Taylor remainder or general non-D6 historical claim closure is asserted.')
REMAINING=['Taylor remainder on constructed admissible compact-interior segments, with actual reference and maximizer/trial endpoints',
           'general-round/state/weighted spectral and operational claims beyond D6, including historical norm-normalization correspondence',
           'arithmetic and rigidity consequences and complete historical-claim formalization, including counterexamples']

def preserve():
    assert sha(PRIOR_PATH)==BASELINE['previous_validation_sha256']
    assert sha(SESSION/'coordinate_registry_before.json')==BASELINE['registry_sha256']
    assert all(sha(REPO/p)==h for p,h in PRIOR['source_sha256'].items())
    historical=read(SESSION/'baseline_sha256.json')
    exceptions={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
                'manuscripts/degree_six/README.md','reports/claims.json'}
    protected={p:h for p,h in historical['files'].items() if p not in exceptions}
    assert len(protected)==4976 and all(sha(REPO/p)==h for p,h in protected.items())
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==BASELINE['base_commit']
    return protected

def axiom_entries(log):
    entries=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",log)
    entries += [(n,'') for n in re.findall(r"'([^']+)' does not depend on any axioms",log)]
    return {n:sorted(a.strip() for a in axioms.split(',') if a.strip()) for n,axioms in entries}

def development():
    latest={}
    for p in sorted(SESSION.glob('attempt_*.json')):
        a=read(p)
        if a['module'] in NEW:
            latest[a['module']]=(p,a)
    assert set(latest)==set(NEW)
    for module,(p,a) in latest.items():
        assert a['returncode']==0 and sha(ROOT/(module.replace('.','/')+'.lean'))==a['source_sha256']
        log=p.with_suffix('.log')
        assert sha(log)==a['log_sha256']
        assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    audit=axiom_entries(latest['DegreeSix.CoordinateCalculusAudit'][0].with_suffix('.log').read_text())
    assert set(audit)==set(NAMES) and all(set(a)<=ALLOWED for a in audit.values())
    return latest

def frozen_inputs():
    paths={REPO/p for p in PRIOR['source_sha256']}
    paths.update((ROOT/'DegreeSix').glob('*.lean'))
    paths.update(SESSION.glob('*.py'))
    paths.update([SESSION/'coordinate_baseline.json',SESSION/'coordinate_registry_before.json',PRIOR_PATH])
    assert len(paths)==383
    sources=list((ROOT/'DegreeSix').glob('*.lean'))+[ROOT/'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources}=={m.replace('.','/')+'.lean' for m in MODULES}
    for p in sources:
        s=p.read_text()
        assert 'set_option autoImplicit false' in s
        clean=re.sub(r'/-.*?-/|--[^\n]*','',s,flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b',clean),p
    return {str(p.relative_to(REPO)):sha(p) for p in sorted(paths)}

def verify_artifacts(folder,meta):
    assert all(sha(REPO/p)==h and sha(folder/'sources'/p)==h for p,h in meta['source_sha256'].items())
    for module,a in meta['builds'].items():
        assert a['returncode']==0
        assert sha(ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean'))==a['olean_sha256']
        log=folder/(module.replace('.','_')+'.log')
        assert sha(log)==a['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    for name,a in meta['generation'].items():
        assert a['returncode']==0 and sha(folder/(name+'.log'))==a['log_sha256']
    for checkpoint in meta.get('checkpoints',[]):
        assert sha(folder/checkpoint['file'])==checkpoint['sha256']

def replay(args):
    preserve()
    assert read(REPO/'reports/claims.json')==BEFORE
    assert len(BEFORE['claims'])==262 and len(BEFORE['formal_verifications'])==26
    start=time.monotonic()
    inputs=frozen_inputs()
    env=os.environ.copy()
    env['PATH']=str(ROOT/'.tools/lean-4.34.1-linux/bin')+':'+env['PATH']
    env['LEAN_NUM_THREADS']='2'
    lean=subprocess.check_output(['lean','--version'],cwd=ROOT,env=env,text=True).strip()
    assert 'version 4.34.1,' in lean
    deps={}
    for package in read(ROOT/'lake-manifest.json')['packages']:
        commit=subprocess.check_output(['git','-C',str(ROOT/'.lake/packages'/package['name']),'rev-parse','HEAD'],text=True).strip()
        assert commit==package['rev']
        deps[package['name']]=commit
    assert deps==PRIOR['dependencies'] and len(deps)==9
    spec=importlib.util.spec_from_file_location('coordinate_bounded_runner',ROOT/'verify.py')
    runner=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)
    if not args:
        ids=[int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
        folder=SESSION/f'validation_{max(ids)+1:03d}'
        folder.mkdir()
        for p,h in inputs.items():
            dest=folder/'sources'/p
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes((REPO/p).read_bytes())
            assert sha(dest)==h
        generation={}
        commands={name:a['command'] for name,a in PRIOR['generation'].items()}
        commands['lean_global_20261012_generate_coordinate_audit']=['python3','-B',str(SESSION/'generate_coordinate_audit.py'),'--check']
        assert len(commands)==32
        for name,cmd in commands.items():
            generation[name]=runner.run(cmd,env,folder,name)
        meta={'lean':lean,'dependencies':deps,'source_sha256':inputs,'generation':generation,'builds':{},'replay_batches':[],'checkpoints':[]}
        stage=0
        begin=0
    else:
        assert len(args)==3 and args[0]=='--resume' and re.fullmatch(r'validation_[0-9]{3}',args[1])
        folder=SESSION/args[1]
        checkpoints=sorted(folder.glob('replay_phase[12].json'))
        checkpoint=checkpoints[-1]
        assert sha(checkpoint)==args[2]
        meta=read(checkpoint)
        assert meta['status']=='PASS_COORDINATE_FROZEN_BATCH'
        assert meta['source_sha256']==inputs and meta['lean']==lean and meta['dependencies']==deps
        begin=meta['next_index']
        stage=STOPS.index(begin)+1
        assert list(meta['builds'])==MODULES[:begin]
        verify_artifacts(folder,meta)
        meta['checkpoints'].append({'file':checkpoint.name,'sha256':sha(checkpoint)})
    end=STOPS[stage]
    for module in MODULES[begin:end]:
        source=ROOT/(module.replace('.','/')+'.lean')
        output=ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean')
        output.parent.mkdir(parents=True,exist_ok=True)
        name=module.replace('.','_')
        a=runner.run(['lake','env','lean','-j2','-T4000000','-o',str(output),str(source)],env,folder,name)
        a['olean_sha256']=sha(output)
        log=(folder/(name+'.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log,module
        meta['builds'][module]=a
        print(f'PASS {module}: {a["elapsed_seconds"]:.3f}s',flush=True)
    verify_artifacts(folder,meta)
    preserve()
    elapsed=time.monotonic()-start
    assert elapsed<590
    meta['replay_batches'].append({'modules':end-begin,'elapsed_seconds':elapsed})
    if stage<2:
        meta.update(status='PASS_COORDINATE_FROZEN_BATCH',next_index=end)
        checkpoint=folder/f'replay_phase{stage+1}.json'
        write(checkpoint,meta)
        print(json.dumps({'status':meta['status'],'folder':folder.name,'compiled_modules':end,
                          'batch_seconds':elapsed,'checkpoint_sha256':sha(checkpoint)}))
        return
    audits={}
    for module in MODULES:
        for name,axioms in axiom_entries((folder/(module.replace('.','_')+'.log')).read_text()).items():
            assert set(axioms)<=ALLOWED
            if name in audits:
                assert audits[name]==axioms
            audits[name]=axioms
    assert set(audits)==set(PRIOR['axiom_audit'])|set(NAMES) and len(audits)==1371
    result=dict(PRIOR)
    result.update(status=STATUS,base_commit=BASELINE['base_commit'],lean=lean,dependencies=deps,
                  source_sha256=inputs,source_preservation=True,historical_files_preserved=4976,
                  previous_milestone_inputs_preserved=372,registry_before_sha256=BASELINE['registry_sha256'],
                  generation=meta['generation'],builds=meta['builds'],audited_declarations=1371,new_audited_declarations=36,
                  axiom_audit=audits,allowed_logical_axioms=sorted(ALLOWED),coordinate_scope=SCOPE,
                  remaining_obligations=REMAINING,replay_batches=meta['replay_batches'],checkpoints=meta['checkpoints'],
                  phase1_sha256=meta['checkpoints'][0]['sha256'],elapsed_seconds=sum(b['elapsed_seconds'] for b in meta['replay_batches']),
                  coordinate_residual_gradient_formalized=True,
                  detailed_coordinate_hessian_matrix_formalized=True,
                  absent_cell_coordinates_orders_one_to_three_formalized=True,
                  general_positive_coordinate_hessian_formula_formalized=True,
                  reference_coordinate_hessian_limits_formalized=True,
                  reference_actual_residual_gradient_limit_formalized=True,
                  actual_segment_taylor_remainder_formalized=False,goal_complete=False)
    result['hessian_scope']=PRIOR['hessian_scope'].split('The explicit residual coordinate gradient')[0]+('Explicit coordinate gradient and Hessian coefficients are now covered by coordinate_scope; actual-segment Taylor remains open.')
    write(folder/'verification.json',result)
    print(json.dumps({'status':STATUS,'modules':250,'audited_declarations':1371,'new_theorems':36,
                      'elapsed_seconds':result['elapsed_seconds']}))

def finalize(folder):
    preserve()
    report=folder/'verification.json'
    r=read(report)
    assert r['status']==STATUS
    assert len(r['builds'])==250 and r['audited_declarations']==1371 and r['new_audited_declarations']==36
    assert len(r['source_sha256'])==383 and len(r['replay_batches'])==3
    assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
    verify_artifacts(folder,r)
    registry_path=REPO/'reports/claims.json'
    assert read(registry_path)==BEFORE and sha(registry_path)==r['registry_before_sha256']
    rel=str(report.relative_to(REPO))
    title='Lean : gradient résiduel et matrice hessienne en coordonnées — 13 octobre 2026'
    brief=f'''**Le gradient résiduel et la matrice de la vraie hessienne sont compilés dans les 48 coordonnées probabilistes.** La base, son expansion et le raccord du vrai gradient aux marges pondérées sont démontrés pour tout tenseur réel et toute amplitude strictement positive. Sous support central, marges totales q+highIndicator, t≥1 et stationnarité scalaire explicites, le gradient est la somme de la constante λ/3 et du résidu (1−t)t^(1−3σ)δ/3 ; l’exposant est entier et peut valoir −2. La constante s’annule sur toute direction centrée séparément dans chaque mode.

Les dérivées d’une cellule jusqu’à l’ordre trois s’annulent dès qu’une coordonnée différentiée en est absente. Les formules premières et secondes sont explicites ; deux coordonnées distinctes d’un même mode donnent un coefficient hessien nul sur tout l’ouvert positif. Au point uniforme, la diagonale vaut −32/9 fois la marge totale, les coefficients entre modes valent 16/9 fois la marge des deux sommets, et la diagonale d’un couplage faisable vaut −32/9. Les identités acceptent des poids réels signés.

Les coefficients hessiens normalisés convergent au point de référence construit le long de tout paramètre naturel divergent sous convergence cellulaire normalisée, limites singulières comprises. Sous support central et marges éventuellement exacts et convergence des erreurs de première couche vers δ, le vrai gradient résiduel multiplié par q converge vers **−15δ/128**. Ces hypothèses sont distinctes de celles des seules limites hessiennes.

Le [rejeu intégral]({rel}) valide **250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-deux générateurs, neuf dépendances épinglées et 383 entrées gelées ; les 372 entrées du jalon023 et 4976 fichiers historiques sont conservés. Vingt-sept jalons formels ; toujours 262 affirmations scientifiques.

**Taylor sur les segments réellement admissibles reste ouvert**, ainsi que les conséquences arithmétiques/de rigidité et le rattrapage historique intégral hors D6. Les dérivées sont prises dans l’ouvert positif ; la courbure globale au bord conserve sa preuve AM–GM. Objectif intégral actif, nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.
'''
    updates={}
    def prepend(path,text):
        old=path.read_text()
        assert title not in old
        first,rest=old.split('\n',1)
        updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
    for name in ['README.md','STATE.md','RESEARCH_QUESTION.md']:
        prepend(REPO/name,brief)
    prepend(ROOT/'README.md',brief.replace('(experiments/','(../../experiments/'))
    prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
    prepend(REPO/'manuscripts/degree_six/README.md',brief.replace('(experiments/','(../../experiments/'))
    prepend(SESSION/'tensor_limit_obligations.md',brief.replace('(experiments/','(../../experiments/'))
    plan=ROOT/'FORMALIZATION_PLAN.md'
    updates[plan]=plan.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/','(../../experiments/')
    attempts=[read(p) for p in SESSION.glob('attempt_*.json')]
    attempts=[a for a in attempts if a['module'] in NEW]
    stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
           'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
    session=SESSION/'session.md'
    updates[session]=session.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/','(../../experiments/')
    updates[session]+=f'\nTentatives archivées :{stats["attempts"]}, dont{stats["failed_attempts"]}échecs, maximum{stats["maximum_seconds"]:.3f}s. Sources, commandes et journaux conservés, notamment types de projections, profondeur des espaces de dérivées, sommes d’opérateurs, fusion de couches et évaluation des limites. Revue de l’auteur uniquement. Aucun réseau, sous-agent, commit ou publication.\n'
    tracked=list(updates)+[SESSION/'coordinate_construction_review.md',SESSION/'coordinate_next_steps.md']
    assert all(p.exists() for p in tracked)
    registry=read(registry_path)
    entry={'id':'LEAN-COORDINATE-CALCULUS-20261013','status':STATUS,'date':'2026-10-13',
           'base_commit':r['base_commit'],'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
           'scope':SCOPE,'coordinate_scope':SCOPE,'modules':list(r['builds']),'audited_declarations':1371,
           'new_audited_declarations':36,'allowed_logical_axioms':sorted(ALLOWED),'new_axioms':False,'sorry':False,
           'native_decide':False,'remaining_obligations':REMAINING,'novelty_established':False,'external_publication':False,
           'verification':rel,'verification_sha256':sha(report),'source_manifest':r['source_sha256'],
           'elapsed_seconds':r['elapsed_seconds'],'replay_batches':r['replay_batches']}
    entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
    registry['formal_verifications'].append(entry)
    write(registry_path,registry)
    for p,text in updates.items():
        p.write_text(text)
    preserve()
    verify_artifacts(folder,r)
    integrity={'status':STATUS,'verification':rel,'verification_sha256':sha(report),
               'registry_sha256':sha(registry_path),'development_attempts':stats,'goal_complete':False,'no_commit':True,
               'historical_files_preserved':4976,'previous_milestone_inputs_preserved':372,
               'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in tracked}}
    write(SESSION/'coordinate_final_integrity.json',integrity)
    print(json.dumps({'status':STATUS,'formal_entries':27,'modules':250,'new_theorems':36}))

def check(folder=None):
    preserve()
    development()
    frozen_inputs()
    registry=read(REPO/'reports/claims.json')
    out={'status':'PASS_COORDINATE_PREFLIGHT','modules':250,'new_theorems':36,'historical_files_preserved':4976,
         'previous_milestone_inputs_preserved':372,'goal_complete':False,'no_commit':True}
    if folder is None:
        assert registry==BEFORE
        target=SESSION/'coordinate_preflight.json'
    else:
        r=read(folder/'verification.json')
        assert r['status']==STATUS and len(r['builds'])==250 and r['audited_declarations']==1371
        assert r['new_audited_declarations']==36 and len(r['generation'])==32 and len(r['dependencies'])==9
        assert len(r['source_sha256'])==383 and len(r['replay_batches'])==3
        assert [b['modules'] for b in r['replay_batches']]==[100,90,60]
        assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
        verify_artifacts(folder,r)
        assert len(registry['formal_verifications'])==27 and registry['formal_verifications'][:-1]==BEFORE['formal_verifications']
        assert all(registry[k]==v for k,v in BEFORE.items() if k!='formal_verifications')
        assert registry['formal_verifications'][-1]['verification_sha256']==sha(folder/'verification.json')
        integrity=read(SESSION/'coordinate_final_integrity.json')
        assert integrity['registry_sha256']==sha(REPO/'reports/claims.json')
        assert all(sha(REPO/p)==h for p,h in integrity['source_sha256'].items())
        out.update(status='PASS_COORDINATE_COMPLETION',audited_declarations=1371,formal_entries=27,
                   verification_sha256=sha(folder/'verification.json'),frozen_inputs=383,replay_batches=r['replay_batches'])
        target=SESSION/'coordinate_completion_checks.json'
    write(target,out)
    print(json.dumps(out))

if __name__=='__main__':
    args=sys.argv[1:]
    if args==['--preflight']:
        check()
    elif len(args)==2 and args[0] in {'--finalize','--complete'}:
        assert re.fullmatch(r'validation_[0-9]{3}',args[1])
        if args[0]=='--finalize':
            finalize(SESSION/args[1])
        else:
            check(SESSION/args[1])
    else:
        replay(args)
