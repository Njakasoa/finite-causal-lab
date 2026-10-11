"""Append the targeted public audit and preserve the previous claims and source record."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]

def main():
    review=json.loads((ROOT/'experiments/round73_claude/final_review.json').read_text())
    assert review['terminal'] is True
    summary='''## Jalon 73 — complément d’audit public OpenAI math

Deux agents Luna Max ont examiné la mémoire finie (famille 140), le transport
Monge/Coulomb 373, Brenier 374 et des certificats 087, au commit public
fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb. Ce complément préserve l’audit
antérieur. Sources primaires et passages de preuve ciblés lus ; aucun
théorème externe global certifié ni compilation Lean.

FCL-247 conserve trois contre-exemples rationnels classiques : marginales
identiques sans lois signal-message identiques ; succès uniforme après
moyenne sur les graines sans graine fixe universelle ; impossibilité de partage
par carte déterministe malgré un noyau stochastique réalisable. La borne
sur l’état terminal de la famille 140 ne borne pas notre transcript complet. Un test
de capacité de branches demanderait un support local certifié ; les coupes
ordinaires sont déjà des conséquences de nos marges.

'''+review['outcome_fr']+'''
Le seul prompt envoyé à Claude contient des extraits publics ; outils
désactivés, timeout de 3 600 s. L’échec initial par plafond de sortie est archivé et
une unique relance du même payload a augmenté le plafond de sortie.
Aucun envoi du prompt interne 68. Aucun code tiers exécuté ni installation.
Pour les prochaines tâches approfondies, préférence utilisateur : Claude
Opus 5.5 High avec timeout de 3 600 s ; agents Codex de recherche Sol 6.1
Max. Luna Max reste réservé ici à l’audit documentaire demandé.

Les résultats72 restent inchangés : 30 mixtes ouvertes, 26 hors H0∪H1,
158 sans circuit, populations absentes et raccord global ouverts ; borne 32
et degré maximal certifié 6 inchangés. Aucune priorité historique nouvelle
ou percée majeure établie. Objectif majeur actif. Voir
reports/round73_openai_math_audit.md et experiments/round73/session.md.

'''
    for name in ('README.md','STATE.md','RESEARCH_QUESTION.md'):
        p=ROOT/name;s=p.read_text();assert '## Jalon 73' not in s
        first,rest=s.split('\n',1);p.write_text(first+'\n\n'+summary+rest.lstrip('\n'))
    claim={'id':'FCL-247','statement':'Trois contre-exemples finis rationnels réfutent des transpositions affaiblies : seules marginales dans le lemme des répliques, fixation uniforme de graine depuis une garantie moyennée, et exclusion des noyaux stochastiques depuis la non-réalisabilité par cartes déterministes.',
           'hypotheses':'Exemples finis explicitement définis, probabilités rationnelles exactes ; entropies dyadiques en bits. Aucun des lemmes publics correctement énoncés n’est réfuté. Aucun théorème gaussien, Coulomb ou de stabilité global importé.',
           'dependencies':['Identités élémentaires d’entropie finie','Comparaison explicite des quantificateurs et des classes carte/noyau','Lectures primaires ciblées openai/math au commit fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb'],
           'status':['Trois contre-exemples exacts calculés par Python standard et Fraction','Deux audits documentaires distincts Luna Max ; sources et plages lues empreintées','Revue Claude Opus5.5High publique ciblée : '+review['status'],'Aucune compilation Lean, exécution de code tiers ou validation indépendante des théorèmes externes globaux','Aucune carte mixte supplémentaire exclue ; classification générale, priorité historique et percée majeure ouvertes'],
           'evidence':['experiments/round73/transfer_guards.json','experiments/round73_memory/audit.md','experiments/round73_transport/audit.md','experiments/round73_claude/final_review.json','reports/round73_openai_math_audit.md','reports/round73_validation.json'],
           'novelty':'Contre-exemples classiques et contrôle de transposition ; aucune nouveauté mathématique revendiquée, aucun changement aux résultats72.'}
    p=ROOT/'reports/claims.json';s=p.read_text();before=json.loads(s);assert len(before['claims'])==246
    marker='\n  ],\n  "external_source_audits"';assert s.count(marker)==1;pos=s.index(marker)
    rendered='\n'.join('    '+line for line in json.dumps(claim,indent=2,ensure_ascii=False).splitlines())
    s=s[:pos]+',\n'+rendered+s[pos:]
    audit={'source':'https://github.com/openai/math.git','commit':'fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb','date':'2026-10-12',
           'status':'Complément ciblé Luna Max mémoire/transport et revue Claude publique ; trois contre-exemples locaux exacts ; aucun théorème externe global ni build Lean certifié',
           'report':'reports/round73_openai_math_audit.md','claude_outcome':review['status'],
           'effect_on_scientific_claims':'Garde-fous de transposition ; aucune exclusion mixte, borne, priorité historique ou percée majeure nouvelle.'}
    start=s.index('[',s.index('"external_source_audits"'));old,end=json.JSONDecoder().raw_decode(s[start:]);close=start+end-1
    rendered='\n'.join('    '+line for line in json.dumps(audit,indent=2,ensure_ascii=False).splitlines())
    s=s[:close].rstrip()+',\n'+rendered+'\n  ]'+s[close+1:];after=json.loads(s)
    assert after['claims'][:-1]==before['claims'] and after['external_source_audits'][:-1]==before['external_source_audits']
    p.write_text(s)
    p=ROOT/'reproduce.py';s=p.read_text()
    old='    round_seventy_two = json.loads(command(["-B", "-m", "experiments.round72.reproduce"], echo_output=False))\n'
    new='    round_seventy_three = json.loads(command(["-B", "-m", "experiments.round73.reproduce"], echo_output=False))\n'
    assert s.count(old)==1 and 'round_seventy_three' not in s;s=s.replace(old,old+new)
    old='                      "mixed_co_obstructions": {k:v for k,v in round_seventy_two.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new='                      "public_openai_math_transfer_audit": {k:v for k,v in round_seventy_three.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert s.count(old)==1;p.write_text(s.replace(old,old+new))
    p=ROOT/'experiments/round4/entropy_provenance.json';s=p.read_text();old=json.loads(s)['sha256']['reproduce.py']
    assert s.count(old)==1;p.write_text(s.replace(old,sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()))
    print('Tracking updated: FCL-247 and second external audit; six historical files only.')
if __name__=='__main__':main()
