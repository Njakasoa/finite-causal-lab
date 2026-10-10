from pathlib import Path
import subprocess,time,json
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round24_claude';folder.mkdir(exist_ok=False)
task='''Tâche mathématique : à partir uniquement des deux documents ci-dessous, cherche un résultat décisif sur la rationalité des énergies limites IG : un exemple irrationnel exact avec preuve d'optimalité, ou une réduction structurelle démontrée qui résout cette question pour une classe substantielle. Privilégie les profils différents selon les modes. Les contraintes de marges par couche doivent être conservées. Aucun programme semi-défini abstrait sans réalisation dans le problème défini. Distingue hypothèses, preuve, tentative et échec. N'annonce aucune nouveauté historique. Tu disposes de trente minutes ; livre une preuve concise mais vérifiable, pas un plan général. Aucun outil, aucun autre fichier.'''
prompt=task+'\n\n'+''.join('\nDOCUMENT '+name+'\n'+(root/name).read_text() for name in ('RESEARCH_QUESTION.md','proofs/integer_gap_limit.md'))
(folder/'prompt.txt').write_text(prompt)
(folder/'approval_scope.md').write_text('Le contrôle automatique a refusé un prompt contenant des résumés détaillés provenant d’autres preuves. Cet appel limité ne contient que la tâche mathématique ci-dessus et les deux documents explicitement autorisés. Aucun extrait ou résumé supplémentaire n’est transmis.\n')
argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5','--effort','high','--tools','','--strict-mcp-config','--no-session-persistence','--permission-mode','dontAsk','--output-format','json']
(folder/'command.json').write_text(json.dumps(dict(argv=argv,timeout_seconds=1800,authorized_documents=['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']),indent=2)+'\n')
start=time.monotonic()
with (folder/'result.json').open('w') as out,(folder/'stderr.log').open('w') as err:
 try:r=subprocess.run(argv,input=prompt,text=True,stdout=out,stderr=err,cwd=root,timeout=1800);code=r.returncode;timed=False
 except subprocess.TimeoutExpired:code=None;timed=True
result=dict(returncode=code,timed_out=timed,elapsed_seconds=time.monotonic()-start)
(folder/'run.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
