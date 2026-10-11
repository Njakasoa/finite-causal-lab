"""Record the completed milestone after explicit favorable review freezes."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[2]

SUMMARY = '''## Jalon68 — cartes54/55 exclues, deux cartes pures ligne restent ouvertes

PL68/FCL-242 exclut54 et55 pour les deux signes sous IG/CP/PB, T3,
huit populations entières positives et hard strict1000. Les sept colonnes
douces sont tendues ; masses nulles et matrices singulières restent admises.
Les66cellules sont vérifiées par deux constructions exactes indépendantes :
217800positions de coefficients,174063positifs,268faces physiquement
exclues, aucune exception arithmétique. Seuls les14signes de masses
interviennent dans les témoins, après réduction de l'intervalle par CO.

Le lot reconstruit aussi uniformément les deux masses sur22contextes signés
54/55/114/115 : covecteur d'échelle à charge positive, deux compatibilités,
308formules de masses et moyennes conditionnelles exactes Shigh/Alow.
Contre-revue Sol6.1Max favorable ; aucune formalisation compilée.

Restent114/115 pures ligne,42mixtes et158sans circuit. Les nouveaux
diagnostics ne clôturent pas114/115. H0∪H1 reste ouvert, borne32 et degré
maximal certifié6 inchangés ; priorité historique et percée majeure non
établies. Objectif majeur actif. Voir proofs/pure_line_54_55_obstruction.md,
reports/round68_review.md, reports/round68_next_steps.md et
reports/round68_validation.json.

Claude Opus5.5High reste préparé avec timeout3600s. L'envoi du seul prompt68
attend l'accord précis demandé après rejet du contrôle automatique ; aucun
processus ni résultat Claude68. Aucun Astra. Pas de push ou publication.

'''

def main():
    for folder in ('round68_review', 'round68_certificate_review'):
        doc = json.loads((ROOT / 'experiments' / folder / 'manifest.json').read_text())
        expected = 'FROZEN_FAVORABLE_EXACT_CERTIFICATE_REVIEW' if folder == 'round68_certificate_review' else 'FROZEN_FAVORABLE_EXACT_REVIEW'
        assert doc['status'] == expected
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        path = ROOT / name
        text = path.read_text()
        assert '## Jalon68' not in text
        first, rest = text.split('\n', 1)
        path.write_text(first + '\n\n' + SUMMARY + rest.lstrip('\n'))
    claim = dict(id='FCL-242',
        statement='PL68 : les cartes pures ligne SC51 54 et55 sont exclues pour les deux signes comme points-selles énergétiques globaux de la branche strictement dure1000 à une paire utilisable.',
        hypotheses='IG/CP/PB ; T=3 ; huit populations entières positives, c=2l−r>0 et h=2r−l>0 ; mêmes encodeur/transducteur, préparations et politiques ; sept colonnes douces tendues, u=z=aX. CO exclut hard00 ; hard01 reste avec 1/2≤a<1 et 1/2≤t≤1−a+a². Masses nulles et matrices singulières admises.',
        dependencies=['FCL-215', 'FCL-216', 'FCL-217', 'FCL-240 : exposition et bornes CO',
            'Reconstruction uniforme22contextes : C=cw+Lh*cy>0, R>0, deux masses et deux compatibilités',
            'Quatorze signes de masses ; aucune exception CP ou intégralité dans les faces de ce certificat'],
        status=['Preuve analytique contre-relue favorablement Sol6.1Max',
            'Deux contrôles exacts ; matrice catégorielle locale, couverture complète et bases Bernstein indépendantes',
            '66cellules :217800positions,174063positifs et268faces physiquement exclues ;66inversions de base exactes',
            '22contextes/308formules de masses ; moyennes conditionnelles Shigh/Alow vérifiées ; quatre mutations rejetées',
            'Pas de formalisation compilée ; H0∪H1 ouvert, borne32 inchangée,114/115 restent ouvertes'],
        evidence=['proofs/pure_line_54_55_obstruction.md', 'experiments/round68/certificate.json',
            'experiments/round68/verification.json', 'experiments/round68_review/elimination.md',
            'experiments/round68_review/co_bounds.md', 'experiments/round68_review/verification.json',
            'experiments/round68_certificate_review/verification.json',
            'experiments/round68_certificate_review/audit.md', 'reports/round68_review.md',
            'reports/round68_validation.json'],
        novelty='Exclusion interne uniforme de deux supports et réduction algébrique commune ; aucun nouvel audit primaire de priorité68, aucune nouveauté historique ou percée majeure extérieure établie. Aucun résultat mathématique Claude68 : lancement rejeté, accord précis demandé.')
    path = ROOT / 'reports/claims.json'
    text = path.read_text()
    assert len(json.loads(text)['claims']) == 241
    marker = '\n  ],\n  "external_source_audits"'
    assert text.count(marker) == 1
    position = text.index(marker)
    formatted = '\n'.join('    ' + line for line in json.dumps(claim, indent=2, ensure_ascii=False).splitlines())
    path.write_text(text[:position] + ',\n' + formatted + text[position:])
    path = ROOT / 'reproduce.py'
    text = path.read_text()
    old = '    round_sixty_seven = json.loads(command(["-B", "-m", "experiments.round67.reproduce"], echo_output=False))\n'
    new = '    round_sixty_eight = json.loads(command(["-B", "-m", "experiments.round68.reproduce"], echo_output=False))\n'
    assert text.count(old) == 1 and 'round_sixty_eight' not in text
    text = text.replace(old, old + new)
    old = '                      "pure_line_full_mass_exclusion": {k:v for k,v in round_sixty_seven.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new = '                      "pure_line_54_55_exclusion": {k:v for k,v in round_sixty_eight.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(old) == 1
    path.write_text(text.replace(old, old + new))
    provenance = ROOT / 'experiments/round4/entropy_provenance.json'
    text = provenance.read_text()
    old_hash = json.loads(text)['sha256']['reproduce.py']
    assert text.count(old_hash) == 1
    provenance.write_text(text.replace(old_hash, sha256(path.read_bytes()).hexdigest()))
    print('Tracking updated: FCL-242; six historical files only.')

if __name__ == '__main__':
    main()
