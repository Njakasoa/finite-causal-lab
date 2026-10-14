#!/usr/bin/env python3
"""Preserve the certified compiled baseline and replay the entire Taylor extension."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
ROOT=REPO/'formal/degree_six'
PRIOR_PATH=SESSION/'validation_024/verification.json'
PRIOR=json.loads(PRIOR_PATH.read_text())
BASELINE=json.loads((SESSION/'taylor_baseline.json').read_text())
BEFORE=json.loads((SESSION/'taylor_registry_before.json').read_text())
STATUS='PASS_LEAN_ADMISSIBLE_SEGMENT_TAYLOR'
KIND='PRESERVED_CERTIFIED_BASELINE_AND_FRESH_EXTENSION_REPLAY'
ALLOWED={'propext','Classical.choice','Quot.sound'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text())
write=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
spec=importlib.util.spec_from_file_location('taylor_generator',SESSION/'generate_taylor_audit.py')
generator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)
NEW=['DegreeSix.'+m for m in generator.MODULES]+['DegreeSix.ProbabilityTaylorAudit']
MODULES=list(PRIOR['builds'])+NEW
NAMES=generator.names()
assert len(MODULES)==len(set(MODULES))==261 and len(NEW)==11 and len(NAMES)==46
SCOPE=('True Taylor expansion on affine probability segments for three independent Fin16 modes. '
       'Regularity of every order and the three scalar derivatives are compiled from actual ambient Frechet derivatives on the strictly positive orthant, including the scalar interval endpoints. '
       'The Lagrange identity has the exact factor 1/6. For A>=0, a>0 and both endpoints coordinatewise in [a,1], the actual second-order remainder has absolute value at most 5*mass(A)*norm(d)^3/(3*a^3). '
       'Closed simplex membership and coordinate bounds are preserved along the chord. '
       'Centered fixed trials referenceProbability(q)+q^-2*h are eventually in [1/64,1], have exact simplex sums and distance q^-2*norm(h); no positivity of limiting tensor cells is required. '
       'Actual unit maximizers of central nonnegative layers with total margins q+highIndicator, first-layer errors bounded by R>=0 and every central cell at least kappa*q for fixed kappa>0 are eventually in a common probability interior and have distance at most sqrt(localizationConstant(kappa,R))/q^2. '
       'For arbitrary divergent natural nets, mass 16*q+10, a common compact probability interior and norm(d)<=H/q^2, q^3 times the true Taylor remainder tends to zero; both constructed trials and actual maximizers are specialized without assuming their interiority. '
       'Under eventually nonnegative central layers, exact total margins, convergent first-layer errors delta, normalized merged-cell convergence to mergedTensor(C) and fixed mode-centered h, the true trial objective gain times q^3 tends to -15*dot(delta,h)/128-8*quadratic(C,h)/9. '
       'For h=-135*u/2048 this is gamma*objective(C,delta,u), gamma=2025/524288. Singular or disconnected limiting weights are admitted; the strict central lower bound belongs only to the maximizer localization result. '
       'No derivative at a zero probability coordinate and no closure of general historical non-D6 claims is asserted.')
REMAINING=['Arithmetic, field and rigidity consequences in their complete historical signatures',
           'General IG/state/round/weighted spectral and operational results beyond D6, including historical norm-normalization conversion',
           'Exhaustive formal correspondence of all 262 scientific claims, including formal counterexamples to refuted claims']

def axioms(log):
    entries=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",log)
    entries += [(n,'') for n in re.findall(r"'([^']+)' does not depend on any axioms",log)]
    return {n:sorted(a.strip() for a in aa.split(',') if a.strip()) for n,aa in entries}

def preserve():
    assert sha(PRIOR_PATH)==BASELINE['previous_validation_sha256']
    assert sha(SESSION/'taylor_registry_before.json')==BASELINE['registry_sha256']
    assert len(PRIOR['source_sha256'])==383
    for p,h in PRIOR['source_sha256'].items():
        assert sha(REPO/p)==h and sha(PRIOR_PATH.parent/'sources'/p)==h,p
    historical=read(SESSION/'baseline_sha256.json')['files']
    exceptions={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md',
                'manuscripts/degree_six/README.md','reports/claims.json'}
    protected={p:h for p,h in historical.items() if p not in exceptions}
    assert len(protected)==4976 and all(sha(REPO/p)==h for p,h in protected.items())
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==BASELINE['base_commit']

def frozen_inputs():
    paths={REPO/p for p in PRIOR['source_sha256']}
    paths.update((ROOT/'DegreeSix').glob('*.lean'))
    paths.update(SESSION.glob('*.py'))
    paths.update([SESSION/'taylor_baseline.json',SESSION/'taylor_registry_before.json',PRIOR_PATH])
    assert len(paths)==399
    sources=list((ROOT/'DegreeSix').glob('*.lean'))+[ROOT/'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources}=={m.replace('.','/')+'.lean' for m in MODULES}
    for p in sources:
        source=p.read_text()
        assert 'set_option autoImplicit false' in source
        clean=re.sub(r'/-.*?-/|--[^\n]*','',source,flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b',clean),p
    return {str(p.relative_to(REPO)):sha(p) for p in sorted(paths)}

def development():
    latest={}
    for p in sorted(SESSION.glob('attempt_*.json')):
        d=read(p)
        if d['module'] in NEW:
            latest[d['module']]=(p,d)
    assert set(latest)==set(NEW)
    for module,(p,d) in latest.items():
        assert d['returncode']==0 and sha(ROOT/(module.replace('.','/')+'.lean'))==d['source_sha256']
        log=p.with_suffix('.log')
        assert sha(log)==d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    audit=axioms(latest[NEW[-1]][0].with_suffix('.log').read_text())
    assert set(audit)==set(NAMES) and all(set(a)<=ALLOWED for a in audit.values())

def baseline_artifacts():
    found={}
    assert len(PRIOR['builds'])==250 and PRIOR['audited_declarations']==1371
    for module,d in PRIOR['builds'].items():
        log=PRIOR_PATH.parent/(module.replace('.','_')+'.log')
        assert d['returncode']==0 and sha(log)==d['log_sha256']
        assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
        assert sha(ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean'))==d['olean_sha256']
        found.update(axioms(log.read_text()))
    assert found==PRIOR['axiom_audit'] and all(set(a)<=ALLOWED for a in found.values())

def verify_artifacts(folder,r):
    assert all(sha(REPO/p)==h and sha(folder/'sources'/p)==h for p,h in r['source_sha256'].items())
    for module,d in r['builds'].items():
        rel=module.replace('.','/')+'.olean'
        assert d['returncode']==0 and sha(ROOT/'.lake/build/lib/lean'/rel)==d['olean_sha256']
        assert sha(folder/'compiled'/rel)==d['olean_sha256']
        log=folder/(module.replace('.','_')+'.log')
        assert sha(log)==d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    for name,d in r['generation'].items():
        assert d['returncode']==0 and sha(folder/(name+'.log'))==d['log_sha256']

def replay():
    preserve(); development(); baseline_artifacts()
    assert read(REPO/'reports/claims.json')==BEFORE
    assert len(BEFORE['claims'])==262 and len(BEFORE['formal_verifications'])==27
    start=time.monotonic()
    inputs=frozen_inputs()
    env=os.environ.copy(); env['PATH']=str(ROOT/'.tools/lean-4.34.1-linux/bin')+':'+env['PATH']
    env['LEAN_NUM_THREADS']='2'
    lean=subprocess.check_output(['lean','--version'],cwd=ROOT,env=env,text=True).strip()
    assert lean==PRIOR['lean']
    deps={}
    for package in read(ROOT/'lake-manifest.json')['packages']:
        commit=subprocess.check_output(['git','-C',str(ROOT/'.lake/packages'/package['name']),'rev-parse','HEAD'],text=True).strip()
        assert commit==package['rev']; deps[package['name']]=commit
    assert deps==PRIOR['dependencies'] and len(deps)==9
    ids=[int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
    folder=SESSION/f'validation_{max(ids)+1:03d}'; folder.mkdir()
    for p,h in inputs.items():
        dest=folder/'sources'/p; dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(REPO/p,dest); assert sha(dest)==h
    spec=importlib.util.spec_from_file_location('taylor_runner',ROOT/'verify.py')
    runner=importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
    commands={name:d['command'] for name,d in PRIOR['generation'].items()}
    commands['lean_global_20261012_generate_taylor_audit']=['python3','-B',str(SESSION/'generate_taylor_audit.py'),'--check']
    assert len(commands)==33
    generation={name:runner.run(cmd,env,folder,name) for name,cmd in commands.items()}
    builds={}
    for module,d in PRIOR['builds'].items():
        name=module.replace('.','_')
        shutil.copyfile(PRIOR_PATH.parent/(name+'.log'),folder/(name+'.log'))
        old=dict(d); old.update(preserved_from=str(PRIOR_PATH.relative_to(REPO)),
                                preserved_report_sha256=sha(PRIOR_PATH))
        builds[module]=old
    print('PASS: 250 certified baseline modules and 383 prior inputs preserved byte for byte',flush=True)
    fresh_start=time.monotonic()
    for module in NEW:
        source=ROOT/(module.replace('.','/')+'.lean')
        output=ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean')
        d=runner.run(['lake','env','lean','-j2','-T4000000','-o',str(output),str(source)],env,folder,module.replace('.','_'))
        d['olean_sha256']=sha(output)
        log=(folder/(module.replace('.','_')+'.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log,module
        builds[module]=d
        print(f'PASS FRESH {module}: {d["elapsed_seconds"]:.3f}s',flush=True)
    fresh_seconds=time.monotonic()-fresh_start
    found={}
    for module,d in builds.items():
        rel=module.replace('.','/')+'.olean'; target=folder/'compiled'/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/'.lake/build/lib/lean'/rel,target)
        found.update(axioms((folder/(module.replace('.','_')+'.log')).read_text()))
    assert set(found)==set(PRIOR['axiom_audit'])|set(NAMES) and len(found)==1417
    assert all(set(a)<=ALLOWED for a in found.values())
    preserve(); baseline_artifacts()
    elapsed=time.monotonic()-start; assert elapsed<590
    result=dict(PRIOR)
    result.update(status=STATUS,verification_kind=KIND,base_commit=BASELINE['base_commit'],
        lean=lean,dependencies=deps,source_sha256=inputs,source_preservation=True,
        historical_files_preserved=4976,previous_milestone_inputs_preserved=383,
        registry_before_sha256=BASELINE['registry_sha256'],generation=generation,builds=builds,
        audited_declarations=1417,new_audited_declarations=46,axiom_audit=found,
        allowed_logical_axioms=sorted(ALLOWED),taylor_scope=SCOPE,remaining_obligations=REMAINING,
        prior_validation=str(PRIOR_PATH.relative_to(REPO)),prior_validation_sha256=sha(PRIOR_PATH),
        preserved_compiled_modules=250,freshly_recompiled_modules=11,
        replay_batches=[{'modules':11,'elapsed_seconds':fresh_seconds}],
        preserved_baseline_replay_batches=PRIOR['replay_batches'],elapsed_seconds=elapsed,
        actual_segment_taylor_remainder_formalized=True,actual_trial_admissibility_formalized=True,
        actual_maximizer_interior_formalized=True,scaled_trial_and_maximizer_remainders_formalized=True,
        true_trial_variational_energy_limit_formalized=True,goal_complete=False)
    result.pop('checkpoints',None); result.pop('phase1_sha256',None)
    result['hessian_scope']=PRIOR['hessian_scope'].replace('actual-segment Taylor remains open.',
        'actual admissible-segment Taylor is covered by taylor_scope.')
    result['coordinate_scope']=PRIOR['coordinate_scope'].replace(
        'No derivative at a zero probability coordinate, actual admissible-segment Taylor remainder or general non-D6 historical claim closure is asserted.',
        'Actual admissible-segment Taylor is covered by taylor_scope. No derivative at a zero probability coordinate or general non-D6 historical claim closure is asserted.')
    verify_artifacts(folder,result)
    write(folder/'verification.json',result)
    print(json.dumps({'status':STATUS,'folder':folder.name,'modules':261,'freshly_recompiled':11,
        'preserved_compiled':250,'audited_declarations':1417,'new_theorems':46,'elapsed_seconds':elapsed,
        'verification_sha256':sha(folder/'verification.json')}))

def finalize(folder):
    preserve(); baseline_artifacts()
    report=folder/'verification.json'; r=read(report)
    assert r['status']==STATUS and r['verification_kind']==KIND
    verify_artifacts(folder,r)
    registry_path=REPO/'reports/claims.json'
    assert read(registry_path)==BEFORE and sha(registry_path)==r['registry_before_sha256']
    rel=str(report.relative_to(REPO))
    title='Lean : Taylor sur les segments admissibles et raccord énergétique réel — 13 octobre 2026'
    brief=f'''**Taylor est compilé pour le vrai fonctionnel probabiliste sur les segments réellement admissibles.** La régularité de tout ordre sur l’ouvert positif, les trois dérivées scalaires et le reste de Lagrange avec facteur 1/6 sont démontrés. Pour A≥0, a>0 et deux extrémités dans [a,1], le vrai reste d’ordre deux satisfait |R|≤5·masse(A)·‖d‖³/(3a³). Les trois normalisations et les bornes coordonnées sont conservées sur tout le segment.

Les essais p*+q⁻²h, h fixe centré par mode, appartiennent finalement aux simplexes avec coordonnées dans [1/64,1] ; leur distance exacte est q⁻²‖h‖. Sous couches non négatives centrales, marges totales exactes q+highIndicator, erreurs de première couche bornées par R≥0 et minorant κq sur chaque cellule centrale, κ>0 fixé, les vrais maximiseurs entrent finalement dans le même intérieur et leur distance à p* est majorée par √K/q². Le seuil est déduit de la localisation globale ; aucune intériorité du maximiseur n’est supposée.

Sous masse16q+10, intérieur commun et déplacement O(q⁻²), **q³R→0** le long de tout paramètre naturel divergent. Les vrais maximiseurs et les essais ont chacun leur corollaire. Pour les essais, sous couches éventuellement non négatives et centrales, marges exactes, convergence des erreurs vers δ et des cellules normalisées vers C, le gain du vrai fonctionnel multiplié par q³ tend vers **−15·dot(δ,h)/128−8·quadratic(C,h)/9**. Pour h=−135u/2048, u centré par mode, cette limite est **γ·objective(C,δ,u)**, γ=2025/524288. Les limites singulières ou non connexes sont admises ; le minorant strict des cellules centrales appartient uniquement au résultat de localisation des maximiseurs.

La [validation gelée]({rel}) couvre **261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes**. Les250modules du certificat024 sont conservés avec leurs sources, journaux et empreintes d’artefacts ; les11nouveaux modules sont recompilés dans le rejeu de cette extension. Les artefacts compilés des261modules sont archivés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-trois générateurs, neuf dépendances épinglées,399entrées gelées ;383entrées antérieures et4976fichiers historiques conservés. Vingt-huit jalons formels ;262affirmations scientifiques inchangées.

**Les douze obligations D6 de calcul différentiel de la liste sont désormais compilées.** L’objectif intégral reste actif : les formats IG généraux, autres nombres de tours/états, exigences pondérées, conversion des anciennes normalisations, conséquences arithmétiques/de rigidité et contre-exemples historiques restent à formaliser dans leurs signatures complètes. Aucune dérivée aux coordonnées probabilistes nulles n’est affirmée ; la courbure globale au bord conserve sa preuve AM–GM. Nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.
'''
    for a,b in [('masse16q','masse 16q'),('Les250','Les 250'),('certificat024','certificat 024'),
                ('les11nouveaux','les 11 nouveaux'),('des261modules','des 261 modules'),
                ('399entrées','399 entrées'),('383entrées','383 entrées'),('et4976fichiers','et 4976 fichiers'),
                (';262affirmations','; 262 affirmations')]:brief=brief.replace(a,b)
    updates={}
    def prepend(path,text):
        old=path.read_text(); assert title not in old
        first,rest=old.split('\n',1)
        updates[path]=first+'\n\n## '+title+'\n\n'+text+'\n'+rest.lstrip('\n')
    for name in ('README.md','STATE.md','RESEARCH_QUESTION.md'):prepend(REPO/name,brief)
    for path in (ROOT/'README.md',REPO/'manuscripts/degree_six/README.md',SESSION/'tensor_limit_obligations.md'):
        prepend(path,brief.replace('(experiments/','(../../experiments/'))
    prepend(REPO/'reports/lab_status_20261012.md',brief.replace('(experiments/','(../experiments/'))
    for path in (ROOT/'FORMALIZATION_PLAN.md',SESSION/'session.md'):
        updates[path]=path.read_text()+'\n## '+title+'\n\n'+brief.replace('(experiments/','(../../experiments/')
    attempts=[read(p) for p in SESSION.glob('attempt_*.json')]
    attempts=[a for a in attempts if a['module'] in NEW]
    stats={'attempts':len(attempts),'failed_attempts':sum(a['returncode']!=0 for a in attempts),
           'maximum_seconds':max(a['elapsed_seconds'] for a in attempts)}
    updates[SESSION/'session.md']+=f'\nTentatives archivées : {stats["attempts"]}, dont {stats["failed_attempts"]} échecs ; maximum {stats["maximum_seconds"]:.3f} s. Les essais avec avertissement sont aussi conservés. Revue de l’auteur uniquement. Aucun réseau, sous-agent, commit ou publication.\n'
    tracked=list(updates)+[SESSION/'taylor_construction_review.md',SESSION/'taylor_next_steps.md',
                         SESSION/'taylor_requirements_correspondence_20261013.json',
                         SESSION/'taylor_historical_correspondence_20261013.json']
    assert all(p.exists() for p in tracked)
    registry=read(registry_path)
    entry={'id':'LEAN-ADMISSIBLE-TAYLOR-20261013','status':STATUS,'date':'2026-10-13',
           'base_commit':r['base_commit'],'language':'Lean 4','lean':r['lean'],'mathlib_commit':r['dependencies']['mathlib'],
           'scope':SCOPE,'taylor_scope':SCOPE,'modules':list(r['builds']),'audited_declarations':1417,
           'new_audited_declarations':46,'verification_kind':KIND,'preserved_compiled_modules':250,
           'freshly_recompiled_modules':11,'prior_validation':r['prior_validation'],
           'prior_validation_sha256':r['prior_validation_sha256'],'allowed_logical_axioms':sorted(ALLOWED),
           'new_axioms':False,'sorry':False,'native_decide':False,'remaining_obligations':REMAINING,
           'novelty_established':False,'external_publication':False,'verification':rel,
           'verification_sha256':sha(report),'source_manifest':r['source_sha256'],
           'elapsed_seconds':r['elapsed_seconds'],'replay_batches':r['replay_batches']}
    entry.update({k:v for k,v in r.items() if k.endswith('_formalized')})
    registry['formal_verifications'].append(entry); write(registry_path,registry)
    for p,text in updates.items():p.write_text(text)
    preserve(); verify_artifacts(folder,r)
    write(SESSION/'taylor_final_integrity.json',{'status':STATUS,'verification':rel,
        'verification_sha256':sha(report),'registry_sha256':sha(registry_path),'development_attempts':stats,
        'goal_complete':False,'no_commit':True,'source_sha256':{str(p.relative_to(REPO)):sha(p) for p in tracked}})
    print(json.dumps({'status':STATUS,'formal_entries':28,'modules':261,'new_theorems':46}))

def check(folder=None):
    preserve(); development(); baseline_artifacts(); frozen_inputs()
    registry=read(REPO/'reports/claims.json')
    out={'status':'PASS_TAYLOR_PREFLIGHT','modules':261,'new_theorems':46,'frozen_inputs':399,
         'preserved_compiled_modules':250,'freshly_recompiled_modules':11,'goal_complete':False,'no_commit':True}
    if folder is None:
        assert registry==BEFORE; target=SESSION/'taylor_preflight.json'
    else:
        r=read(folder/'verification.json'); assert r['status']==STATUS and r['verification_kind']==KIND
        assert len(r['builds'])==261 and r['audited_declarations']==1417 and r['new_audited_declarations']==46
        assert len(r['generation'])==33 and len(r['dependencies'])==9 and len(r['source_sha256'])==399
        assert r['preserved_compiled_modules']==250 and r['freshly_recompiled_modules']==11
        assert list(r['builds'])==MODULES and r['elapsed_seconds']<590
        assert all(r['builds'][m]['preserved_report_sha256']==sha(PRIOR_PATH) for m in PRIOR['builds'])
        verify_artifacts(folder,r)
        assert len(registry['formal_verifications'])==28 and registry['formal_verifications'][:-1]==BEFORE['formal_verifications']
        assert all(registry[k]==v for k,v in BEFORE.items() if k!='formal_verifications')
        assert registry['formal_verifications'][-1]['verification_sha256']==sha(folder/'verification.json')
        integrity=read(SESSION/'taylor_final_integrity.json')
        assert integrity['registry_sha256']==sha(REPO/'reports/claims.json')
        assert all(sha(REPO/p)==h for p,h in integrity['source_sha256'].items())
        out.update(status='PASS_TAYLOR_COMPLETION',audited_declarations=1417,formal_entries=28,
                   verification_sha256=sha(folder/'verification.json'),elapsed_seconds=r['elapsed_seconds'])
        target=SESSION/'taylor_completion_checks.json'
    write(target,out); print(json.dumps(out))

if __name__=='__main__':
    args=sys.argv[1:]
    if args==['--replay']:replay()
    elif len(args)==2 and args[0] in ('--finalize','--complete'):
        assert re.fullmatch(r'validation_[0-9]{3}',args[1])
        (finalize if args[0]=='--finalize' else check)(SESSION/args[1])
    else:
        assert not args; check()
