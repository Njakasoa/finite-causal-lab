from pathlib import Path
import subprocess,time,json,hashlib
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round28_claude';folder.mkdir(exist_ok=False)
task="Tâche mathématique : poursuivre la question centrale IG après les progrès résumés à la fin de RESEARCH_QUESTION. Priorité à une percée structurelle : prouver (ou réfuter avec comparaison globale) que le minimum sur les profils CP a toujours la norme N0 ; à défaut, décider si à T=3 les comptes hauts d'un profil optimal peuvent toujours être répartis aussi également que possible entre les modes. La convexité seule ne compare pas les profils binaires distincts : aucun mélange non trivial de vecteurs 0/1 ne produit un autre vecteur 0/1. EP couvre les profils identiques de moyenne nulle par type, mais pas les profils asymétriques. Chercher une opération conjointe sur profil et couplage qui conserve les deux marges de couche, une formulation en flot ou en transport permettant un échange discret exact, ou un obstacle prouvé à toute rationalité globale. Une comparaison à B0 ou une énergie irrationnelle à profil non compétitif ne suffit pas. Tu peux viser un contre-exemple à la symétrie équilibrée avec une minoration exacte du meilleur profil équilibré et un concurrent asymétrique strictement meilleur. Une réponse courte avec un seul argument solide et ses limites vaut mieux qu'un inventaire de pistes connues. Aucun outil, aucun autre fichier transmis, calculs manuels marqués comme tels. Modèle Opus5.5High, délai30minutes ; pas d'audit de nouveauté implicite."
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
