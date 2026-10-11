"""Append PL71 without rewriting previous claims or external source audits."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = '''## Jalon 71 — les neuf cartes pures ligne sont exclues sous contrat

PL71/FCL-245 exclut uniformément la dernière carte 114−. Avec PL66–PL70,
les neuf étiquettes 54, 55, 56, 57, 114, 115, 166, 194 et 195 sont fermées.
Le contrat requiert IG/CP/PB, T=3, huit populations entières positives,
c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure utilisable
et les sept colonnes douces tendues pour le même dual. Les masses nulles
et matrices singulières restent admises. Aucun transfert automatique
aux sous-supports dont les colonnes cessent d'être tendues.

La réduction entière k≤4A et 26 cellules donnent 130 130 positions de
coefficients, 67 680 positifs et 126 faces physiquement exclues. Les deux
branches A=1, k=2/3 sont fermées par trois séparateurs de masse et
d'exposition : 2 340 coefficients strictement positifs, listes rationnelles
et empreintes comparées directement au certificat canonique. L'audit
indépendant contrôle couverture, transformations et inverses de base.
NR71 vérifie aussi 46 identités de reconstruction, outil auxiliaire.

Les contre-exemples CP70 à Q<0 et les essais infructueux restent conservés.
Les trois revues Sol 6.1 Max sont favorables. Voir
proofs/pure_line_last_card_obstruction.md,
proofs/pure_line_integer_profile_reduction.md et reports/round71_review.md.

H0∪H1 reste ouvert : 42 cartes mixtes, 158 sans circuit, populations
absentes et raccord global demandent encore leurs propres arguments.
Borne universelle 32 et degré maximal certifié 6 inchangés. Aucune
formalisation compilée, nouvelle priorité historique ou percée majeure
externe établie. L'objectif majeur reste actif.

Claude Opus 5.5 High est prévu avec un timeout de 3 600 s. Le seul prompt68
préparé attend l'accord précis déjà demandé après rejet automatique ;
aucun appel Claude71. Aucun push ou publication.

'''


def main():
    records = json.loads((ROOT / 'experiments/round71/leaf_freezes.json').read_text())
    assert len(records['leaves']) == 3
    for row in records['leaves']:
        path = ROOT / row['manifest_path']
        assert sha256(path.read_bytes()).hexdigest() == row['manifest_sha256']
        manifest = json.loads(path.read_text())
        assert 'FAVORABLE' in manifest['status']
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        path = ROOT / name
        text = path.read_text()
        assert '## Jalon 71' not in text
        first, rest = text.split('\n', 1)
        path.write_text(first + '\n\n' + SUMMARY + rest.lstrip('\n'))
    claim = {
        'id': 'FCL-245',
        'statement': 'PL71 : exclusion uniforme de 114− comme point-selle énergétique global ; avec PL66–PL70, les neuf étiquettes pures ligne 54, 55, 56, 57, 114, 115, 166, 194, 195 sont exclues sous le contrat des sept colonnes douces tendues.',
        'hypotheses': 'IG/CP/PB, T=3, huit populations entières strictement positives, c=2l−r>0, h=2r−l>0, hard1000 strict, exactement une paire dure utilisable ; les sept colonnes douces sont tendues pour le même dual. Masses nulles et matrices singulières admises. Aucun transfert automatique aux sous-supports. Interface, quantificateurs et mémoires hérités du contrat formel : encodeur/transducteur commun, toutes préparations et politiques adaptatives, action avant observation, label initial seul, m états persistants, horloge externe, aucune graine persistante gratuite ; m, T, r et classe CP fixés avant la limite IG.',
        'dependencies': [
            'FCL-244 : réduction à 114−, hard10, t>1, l≠r et identité E=36*C*(p+q)*Q',
            'FCL-243 et FCL-242 : cartes et stationnarité restantes sous le même dual',
            'FCL-240 : exposition et CO',
            'PL71.1 dans proofs/pure_line_integer_profile_reduction.md : disjonction entière k≤4A',
            'E=R1*angular−A1*radial ; Fexp=angular+A1*(T−t) ; Fθ=A1*Nh−N1*angular'
        ],
        'status': [
            'Preuve analytique contre-relue favorablement par trois agents Sol 6.1 Max',
            '26 cellules : 130130 positions Bernstein, 67680 positifs, 126 faces exclues seulement par p/q/h/c nuls ; 26 inverses et 680 ancrages physiques indépendants',
            'A=1, k=2/3 : trois boîtes rationnelles, A1_hat et E_hat−μFexp_hat−νFθ_hat strictement positifs ; 2340 coefficients stricts et six listes/empreintes canoniques indépendamment vérifiés',
            'Pas de division par pente ou déterminant ; masses nulles et matrices singulières conservées',
            'NR71 auxiliaire : 46 identités exactes de multiplication retour ; deux profils CP70 à Q<0 et échecs conservés',
            'H0∪H1, 42 cartes mixtes, 158 sans circuit, populations absentes et raccord global ouverts ; borne32 et degré maximal certifié6 inchangés ; aucune formalisation compilée'
        ],
        'evidence': [
            'proofs/pure_line_integer_profile_reduction.md',
            'proofs/pure_line_last_card_obstruction.md',
            'experiments/round71/certificate.json',
            'experiments/round71/verification.json',
            'experiments/round71/normal_model_verification.json',
            'experiments/round71_analytic/signs_verification.json',
            'experiments/round71_construct/certificate.json',
            'experiments/round71_construct/verification.json',
            'experiments/round71_review/verification.json',
            'experiments/round71_review/separator_verification.json',
            'reports/round71_review.md',
            'reports/round71_validation.json'
        ],
        'novelty': 'Progrès interne uniforme : famille pure ligne fermée sous contrat. Aucun nouvel audit primaire de priorité71 ; nouveauté historique et percée majeure externe non établies. Aucun résultat Claude71 importé ; accord précis pour le seul prompt68 toujours en attente.'
    }
    path = ROOT / 'reports/claims.json'
    text = path.read_text()
    assert len(json.loads(text)['claims']) == 244
    marker = '\n  ],\n  "external_source_audits"'
    assert text.count(marker) == 1
    position = text.index(marker)
    formatted = '\n'.join('    ' + line for line in json.dumps(claim, indent=2, ensure_ascii=False).splitlines())
    path.write_text(text[:position] + ',\n' + formatted + text[position:])
    path = ROOT / 'reproduce.py'
    text = path.read_text()
    old = '    round_seventy = json.loads(command(["-B", "-m", "experiments.round70_final.reproduce"], echo_output=False))\n'
    new = '    round_seventy_one = json.loads(command(["-B", "-m", "experiments.round71.reproduce"], echo_output=False))\n'
    assert text.count(old) == 1 and 'round_seventy_one' not in text
    text = text.replace(old, old + new)
    old = '                      "pure_line_positive_resultant_obstruction": {k:v for k,v in round_seventy.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new = '                      "pure_line_last_card_obstruction": {k:v for k,v in round_seventy_one.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(old) == 1
    path.write_text(text.replace(old, old + new))
    provenance = ROOT / 'experiments/round4/entropy_provenance.json'
    text = provenance.read_text()
    old_hash = json.loads(text)['sha256']['reproduce.py']
    assert text.count(old_hash) == 1
    provenance.write_text(text.replace(old_hash, sha256(path.read_bytes()).hexdigest()))
    print('Tracking updated: FCL-245; six historical files only.')


if __name__ == '__main__':
    main()
