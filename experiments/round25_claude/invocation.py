from pathlib import Path
import subprocess,time,json,hashlib
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round25_claude';folder.mkdir(exist_ok=False)
task='''Tâche mathématique : à partir uniquement des deux documents ci-dessous, faire avancer la question du MINIMUM GLOBAL IG sur les profils entiers réalisables. Cherche un théorème structurel démontré qui calcule ou restreint fortement les constantes globales pour une classe infinie substantielle, ou un exemple irrationnel avec preuve de minimalité globale. Ne te contente pas d'un profil non minimal ni d'une variante d'une classe déjà résolue. Exploite les contraintes de profils équilibrés et les marges par couche. Choisis une seule piste et cherche activement ses contre-exemples. Les résultats doivent distinguer preuve, hypothèse et calcul manuel ; aucune nouveauté historique annoncée. Tu disposes d'au plus trente minutes ; livre un énoncé concret et une preuve vérifiable, ou une obstruction précise. Aucun outil, aucun autre fichier.'''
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
