"""Append reviewed75 claims and local tracking; no publication or discovery."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXCLUDED = [126, 127, 128, 129, 216, 217]


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')


def main():
    for family in ('216_217', '126_129'):
        result = json.loads((ROOT / f'experiments/round75_review/final_{family}/verification.json').read_text())
        assert result['status'] == 'PASS_INDEPENDENT_RATIONAL_REVIEW'
    auxiliary = ROOT / 'experiments/round75_review/final_auxiliary'
    exposure = json.loads((auxiliary / 'exposure_verification.json').read_text())
    mutations = json.loads((auxiliary / 'mutation_verification.json').read_text())
    assert exposure['checked_domains'] == 28 and exposure['checked_missing_columns'] == 196
    assert mutations['status'].startswith('PASS') and mutations['count'] == 36
    pb = json.loads((ROOT / 'experiments/round75_pb/pb_swap_verification.json').read_text())
    assert pb['signed_contexts'] == 47 and pb['status'].startswith('PASS')
    prior = json.loads((ROOT / 'experiments/round74/remaining_after.json').read_text())
    rows = [r for r in prior['remaining'] if r['index'] not in EXCLUDED]
    removed = [r for r in prior['remaining'] if r['index'] in EXCLUDED]
    assert len(removed) == 6 and all(r['open_signs'] == [-1, 1] for r in removed)
    remaining = dict(status='CATALOGUE_AFTER_REVIEWED_MM75_OBSTRUCTIONS_NOT_EXISTENCE',
        remaining_mixed_labels=len(rows),
        remaining_outside_alignment_labels=sum(not r['aligned_compatible'] for r in rows),
        remaining_signed_obligations=sum(len(r['open_signs']) for r in rows),
        remaining_outside_alignment_signed_obligations=sum(len(r['open_signs']) for r in rows if not r['aligned_compatible']),
        newly_excluded_labels=EXCLUDED,
        newly_excluded_signed_obligations=[[i,s] for i in EXCLUDED for s in (-1,1)],
        remaining=rows, not_existence_or_optimality_claim=True)
    assert [remaining[k] for k in ('remaining_mixed_labels', 'remaining_outside_alignment_labels',
        'remaining_signed_obligations', 'remaining_outside_alignment_signed_obligations')] == [22,18,35,28]
    dump(HERE / 'remaining_after.json', remaining)
    path = ROOT / 'reports/claims.json'
    prior_text = path.read_text()
    registry = json.loads(prior_text)
    assert len(registry['claims']) == 249 and len(registry['external_source_audits']) == 2
    registry['claims'].extend([
      {'id':'FCL-250',
       'statement':'Les cartes mixtes126,127,128,129,216,217 sont exclues pour les deux signes. Restent22étiquettes mixtes,18horsH0∪H1 et35obligations signées,28horsH0∪H1.',
       'hypotheses':'IG/CP/PB, T=3, huit populations entières strictement positives, c,h>0, hard1000 strict, exactement une paire dure utilisable et sept colonnes douces tendues pour un même dual. Angles indépendants ; masses nulles et matrices singulières admises. Couplage effectif et raccord diagonal DL65 explicites ; aucun transfert automatique aux sous-supports.',
       'dependencies':['MX72 pour masses, gradients et contenu du support','DL65 pour unions116/117 sur la diagonale126..129','FCL-249 pour le catalogue antérieur'],
       'status':['Preuve analytique par contradiction de numérateur de masse avec deux gradients nécessaires','228simplexes,1059960positions Bernstein,935023positives,371faces nulles non physiques','Reconstruction indépendante catégorielle, listes rationnelles intégrales et conversions inverses exactes','28domaines duaux,196colonnes vérifiées, quatre colonnes diagonales traitées séparément','36corruptions ciblées rejetées ; trois agents Sol6.1Max ; aucune formalisation compilée'],
       'evidence':['proofs/mixed_mass_obstructions_75.md','experiments/round75_construct/certificate_216_217.json','experiments/round75_construct/certificate_126_129.json','experiments/round75_review/audit.md','experiments/round75/remaining_after.json','reports/round75_validation.json'],
       'novelty':'Exclusions locales certifiées ; aucune priorité externe nouvelle ou percée majeure établie.'},
      {'id':'FCL-251',
       'statement':'À charges catégorielles fixes, stationnarité complète, masses non négatives et tous les coûts réduits physiques valides, PB découle dune identité de permutation en sommes non négatives. Une borne coercive la rend stricte pour huit populations positives et b<1.',
       'hypotheses':'Même couplage stationnaire et même dual inférieur physique, toutes les marges et égalités de complémentarité ; échange de modes conservant charges et types. La reconstruction locale conserve singularités et masses nulles ; aucun signe PB ne vient de seuls contrastes numériques.',
       'dependencies':['PB.3 dans proofs/population_balancing_global.md','Reconstruction MX72 et jauges physiques explicites'],
       'status':['Preuve analytique contre-relue par la racine avec défaut de stationnarité explicite','47contextes signés vérifiés symboliquement en six variables indépendantes','1316représentations de prix orbitaux en huit prix catégoriels vérifiées','Aucune exclusion nouvelle, rationalité des158supports ou formalisation compilée déduite'],
       'evidence':['experiments/round75_pb/pb_swap_decomposition.md','experiments/round75_pb/pb_swap_verification.json','experiments/round75_pb/primary_subgradient_verification.json','reports/round75_validation.json'],
       'novelty':'Conséquence structurelle du problème variationnel local ; priorité historique non auditée et non revendiquée.'},
      {'id':'FCL-252',
       'statement':'Le polynôme classique de Sloth conserve un coefficient Bernstein négatif à chaque degré sur une cellule de tout recouvrement triangulaire fini fermé contenu dans le domaine. Une factorisation avec résidu strictement positif sur le fermé donne, elle, une condition suffisante de terminaison.',
       'hypotheses':'Polynôme public explicite ; triangles non dégénérés, degrés finis arbitraires. La condition suffisante exige un résidu strict sur le fermé, pas seulement positif à lintérieur. Critère de faces appliqué à un certificat existant à coefficients non négatifs.',
       'dependencies':['Sloth2017, arXiv:1710.05735, théorème1, section3, appendiceA lus','Calcul local du coefficient -24*u*h²/[n(n-1)(n-2)]','Compacité et convergence uniforme des coefficients après élévation du degré'],
       'status':['Source primaire et inférences locales distinguées','Identités Gram, coefficient symbolique et décalages de facteurs vérifiés rationnellement','Revue publique Claude Opus5.5High terminée, timeout3600s, audit sélectionné favorable','Aucune donnée interne74 transmise, référence secondaire non lue non importée','Aucune exclusion de carte ni formalisation compilée'],
       'evidence':['proofs/bernstein_boundary_limits.md','experiments/round75/bernstein_boundary_verification.json','experiments/round75/public_source_audit.json','experiments/round75_claude/audit.md','experiments/round75/public_review_verification.json'],
       'novelty':'Obstruction classique ; extensions locales sans revendication de priorité ni percée majeure.'}
    ])
    registry['external_source_audits'].append({
        'source':'https://arxiv.org/html/1710.05735', 'date':'2026-10-12',
        'status':'Source primaire Sloth2017 lue : théorème1, section3, appendiceA ; vérification rationnelle locale et revue publique Claude sélectionnée.',
        'report':'experiments/round75/public_source_audit.json',
        'effect_on_scientific_claims':'FCL-252 borne la méthode Bernstein ; aucune exclusion de carte, nouveauté historique ou percée majeure.'})
    marker = '\n  ],\n  "external_source_audits"'
    pos = prior_text.index(marker)
    added = json.dumps(registry['claims'][-3:], indent=2, ensure_ascii=False).splitlines()[1:-1]
    claim_block = '\n'.join('  ' + line for line in added)
    text = prior_text[:pos] + ',\n' + claim_block + prior_text[pos:]
    pos = text.rindex('\n  ]')
    audit_block = '\n'.join('    ' + line for line in json.dumps(
        registry['external_source_audits'][-1], indent=2, ensure_ascii=False).splitlines())
    text = text[:pos] + ',\n' + audit_block + text[pos:]
    assert json.loads(text) == registry
    assert text.startswith(prior_text[:prior_text.index(marker)] + ',')
    path.write_text(text)
    section = '''
## Jalon 75 — six cartes exclues et identité structurelle PB

MM75/FCL-250 exclut126,127,128,129,216,217 pour les deux signes sous
IG/CP/PB, T=3, huit populations entières positives, c,h>0, hard1000 strict,
une paire dure utilisable et sept colonnes douces tendues pour un même dual.
Les masses nulles, singularités et deux contrastes indépendants sont conservés.
Deux reconstructions exactes concordent sur228simplexes et1059960positions
Bernstein, dont935023positives ;371faces nulles sont non physiques.
Les diagonales126..129 utilisent DL65 sur les unions116/117 ; aucune masse
supplémentaire n'est retirée sans ce raccord.196coûts réduits sont audités,
36corruptions rejetées. Voir proofs/mixed_mass_obstructions_75.md.

FCL-251 décompose PB en sommes non négatives, avec défaut de stationnarité
explicite et borne coercive. Sous stationnarité complète, masses admissibles
et tous les coûts réduits valides, PB est déjà une conséquence des autres
conditions.47contextes et1316représentations de prix sont vérifiés exactement ;
aucune exclusion supplémentaire n'en est déduite.

FCL-252 documente une limite classique des certificats Bernstein, source
primaire Sloth2017 lue et inférences locales distinguées. Claude Opus5.5High
a terminé normalement la revue publique en482,392s avec timeout3600s.
Les identités retenues sont vérifiées exactement ; aucun contenu interne74
transmis. Son prompt privé reste en attente de l'accord précis déjà demandé
après rejet automatique. Trois agents Sol6.1Max pour la recherche locale.

Restent22étiquettes mixtes,18horsH0∪H1 et35obligations signées,28horsH0∪H1.
Les quatre compatibles113,161,164,165 n'ont pas de réalisation ou optimalité
démontrée.158supports sans circuit, populations absentes et raccord global
restent ouverts. Borne32 et degré maximal certifié6 inchangés ; aucune
formalisation compilée, priorité historique ou percée majeure établie.
Objectif majeur actif. Rejeu borné en trois parties et conservation historique
consignés dans reports/round75_validation.json ; bilan scientifique dans
reports/round75_review.md.

'''
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        path = ROOT / name
        content = path.read_text()
        pos = content.index('\n') + 1
        assert '## Jalon 75' not in content
        path.write_text(content[:pos] + section + content[pos:])
    path = ROOT / 'reproduce.py'
    text = path.read_text()
    line = '    round_seventy_four = json.loads(command(["-B", "-m", "experiments.round74.reproduce"], echo_output=False))\n'
    assert text.count(line) == 1
    text = text.replace(line, line +
        '    round_seventy_five_mass = json.loads(command(["-B", "-m", "experiments.round75.reproduce_mass"], echo_output=False))\n'
        '    round_seventy_five_pb_first = json.loads(command(["-B", "-m", "experiments.round75.reproduce_aux", "--part", "first"], echo_output=False))\n'
        '    round_seventy_five_pb_second = json.loads(command(["-B", "-m", "experiments.round75.reproduce_aux", "--part", "second"], echo_output=False))\n')
    line = '                      "mixed_mass_obstructions": {k:v for k,v in round_seventy_four.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(line) == 1
    text = text.replace(line, line +
        '                      "mixed_mass_obstructions_75": {k:v for k,v in round_seventy_five_mass.items() if k not in ("sha256", "elapsed_seconds")},\n'
        '                      "pb_swap_first": {k:v for k,v in round_seventy_five_pb_first.items() if k not in ("sha256", "elapsed_seconds", "records")},\n'
        '                      "pb_swap_second_and_public_method": {k:v for k,v in round_seventy_five_pb_second.items() if k not in ("sha256", "elapsed_seconds", "records")},\n')
    path.write_text(text)
    path = ROOT / 'experiments/round4/entropy_provenance.json'
    provenance = json.loads(path.read_text())
    provenance['sha256']['reproduce.py'] = sha256((ROOT/'reproduce.py').read_bytes()).hexdigest()
    dump(path, provenance)
    print(json.dumps({'status':'INTEGRATED_FOR_GLOBAL_VALIDATION', 'claims':252, 'remaining_labels':22}))


if __name__ == '__main__':
    main()
