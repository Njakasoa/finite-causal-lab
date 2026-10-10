from pathlib import Path
import subprocess,time,json,hashlib
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round27_claude';folder.mkdir(exist_ok=False)
task='''Tâche mathématique : à partir uniquement des deux documents ci-dessous, attaquer la question globale centrale encore ouverte : le minimum IG sur tous les profils CP est-il toujours réalisé par un profil de norme minimale N0, donc par les deux arrondis voisins de chaque degré relaxé ? Priorité à un théorème pour T=3 ou à un vrai contre-exemple GLOBAL. Les résultats UR/BR/EF résumés dans RESEARCH_QUESTION peuvent être utilisés avec leurs hypothèses ; convexité et permutations seules ne permettent pas de comparer des profils minimaux distincts. Une énergie irrationnelle à profil fixé, ou une obstruction sur un seul profil, ne tranche pas le problème global. Chercher une opération de réduction de norme qui conserve les marges de couche et contrôle l’énergie, une borne renforcée excluant N>N0, ou un contre-exemple avec comparaison de TOUS les concurrents. La rationalité globale à T3 serait une autre percée pertinente si tu trouves une structure complète. Énonce précisément ce qui est prouvé et ce qui manque. Aucun outil, aucun autre fichier, calculs manuels identifiés comme tels. Plafond30minutes, modèle Opus5.5High. Aucun audit de nouveauté implicite.'''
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
