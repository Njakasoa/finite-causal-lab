from pathlib import Path
import subprocess,time,json,hashlib
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round26_claude';folder.mkdir(exist_ok=False)
task='''Tâche mathématique : à partir uniquement des deux documents ci-dessous, traiter la question ouverte SE formulée à la fin de RESEARCH_QUESTION.md. Cherche une preuve ou un contre-exemple GLOBAL à la suffisance de fL=fH=f et Tf entier pour atteindre la borne de norme Lambda dans le régime h>0. Le cas où lf et rf sont entiers est déjà résolu par une construction produit : viser le cas rf non entier. Il faut respecter toutes les marges séparées des couches, et comparer tous les profils d'arrondi admissibles si tu proposes une impossibilité. Une simple condition de moyennes pour deux cardinalités n'est pas une preuve de couplage. Livrer un énoncé général, construction vérifiable, ou obstruction précise. Ne pas confondre condition nécessaire et suffisante, profil fixé et optimum global, preuve et calcul manuel. Aucun outil ni autre fichier. Délai maximal trente minutes ; aucune nouveauté historique annoncée.'''
names=('RESEARCH_QUESTION.md','proofs/integer_gap_limit.md')
texts=[(root/name).read_text() for name in names]
prompt=task+'\n\n'+''.join('\nDOCUMENT '+name+'\n'+text for name,text in zip(names,texts));(folder/'prompt.txt').write_text(prompt)
argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5','--effort','high','--tools','','--strict-mcp-config','--no-session-persistence','--permission-mode','dontAsk','--output-format','json']
(folder/'command.json').write_text(json.dumps(dict(argv=argv,timeout_seconds=1800,authorized_documents=[dict(path=name,sha256=hashlib.sha256(text.encode()).hexdigest()) for name,text in zip(names,texts)]),indent=2)+'\n')
start=time.monotonic()
with (folder/'result.json').open('w') as out,(folder/'stderr.log').open('w') as err:
 try:r=subprocess.run(argv,input=prompt,text=True,stdout=out,stderr=err,cwd=root,timeout=1800);code=r.returncode;timed=False
 except subprocess.TimeoutExpired:code=None;timed=True
result=dict(returncode=code,timed_out=timed,elapsed_seconds=time.monotonic()-start)
(folder/'run.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
