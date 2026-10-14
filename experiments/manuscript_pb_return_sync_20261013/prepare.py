#!/usr/bin/env python3
"""Create only the new v0.4-local manuscript from the preserved v0.3 source."""
from pathlib import Path
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_3.tex'
TARGET = OLD.with_name('main_v0_4.tex')


def main():
    assert len(sys.argv) == 2 and re.fullmatch(r'validation_\d{3}', sys.argv[1])
    report_path = REPO / 'experiments/lean_global_20261012' / sys.argv[1] / 'verification.json'
    r = json.loads(report_path.read_text())
    assert r['status'] == 'PASS_LEAN_GENERAL_PB_CANONICAL_RETURN_AND_CP'
    assert r['general_pb_claim_fcl140_closed']
    key = 'G' + sys.argv[1].split('_')[1]
    source = OLD.read_text()
    source = source.replace('Version de travail locale 0.3-local', 'Version de travail locale 0.4-local')
    start = source.index('Cette version 0.3-local conserve')
    end = source.index('\n', start)
    source = source[:start] + (
        'Cette version 0.4-local conserve les preuves analytiques de la version 0.2 et synchronise leur statut avec le compagnon Lean accepté au 13 octobre 2026. '
        'Le noyau D6, sa limite sur toute la classe arithmétique et son interprétation causale sont formalisés. '
        'Le minimum PB général sur chaque classe CP admissible non vide, le retour au même canonique et sa réalisabilité CP éventuelle sont maintenant compilés sous leurs hypothèses explicites. '
        'Les conséquences complètes sur les corps des optima, la séparation en dénominateur et les descriptions semilinéaires restent analytiques. '
        'La section~\\ref{sec:repro} donne la correspondance avec les théorèmes et validations locales. Aucun dépôt public n\'est effectué. '
        'La compilation TeX reste distincte de la compilation des preuves Lean, et aucune n\'établit l\'antériorité historique.') + source[end:]
    old = 'Le certificat accepté le plus récent est G026, au 13 octobre 2026:'
    assert source.count(old) == 1
    source = source.replace(old, 'Le certificat G026, accepté au 13 octobre 2026,')
    source = source.replace('Le certificat G026, accepté au 13 octobre 2026, il couvre',
                            'Le certificat G026, accepté au 13 octobre 2026, couvre')
    marker = 'Le certificat G026, accepté au 13 octobre 2026,'
    paragraph = (
        f'Le certificat accepté le plus récent est {key}: il couvre ${len(r["builds"])}$ modules et '
        f'${r["audited_declarations"]}$ déclarations auditées, dont ${r["new_audited_declarations"]}$ nouveaux théorèmes. '
        f'Les $289$ modules et $433$ entrées de G026 sont conservés; les ${r["freshly_recompiled_modules"]}$ nouveaux modules sont fraîchement recompilés. '
        f'Le rejeu hors ligne dure ${r["elapsed_seconds"]:.3f}$ secondes. '
        'Le retour utilise le même témoin de population, clone équilibré et quotient, puis de véritables bijections de modes et labels. '
        'La réalisabilité CP canonique et la comparaison avec tous les profils éventuellement CP de la classe sont des conclusions. '
        'Les valeurs sont des infima de suprema dans les réels étendus, y compris les valeurs infinies.\n\n')
    source = source.replace(marker, paragraph + marker)
    source = source.replace('La comparaison canonique générale complète reste ouverte.',
                            'Le raccord général est complété dans ' + key + ' ci-dessous.')
    row = r'''\\[1ex]
PB général: retour entier au même canonique sur une classe CP admissible non vide, réalisation CP éventuelle, somme quadratique historique $N_0$ et minimum des vrais infima centrés; couplage minimisant sous marges IG explicites.
&
\path{DegreeSix.GeneralPopulation.PBGeneral.canonical_isLeast_eventual_centered_class}\par
\path{DegreeSix.GeneralPopulation.PBCanonical.ig_balanced_quotient_cp_eventually}\par
\path{DegreeSix.GeneralPopulation.PBCanonical.canonical_energy_residue}\par
\path{DegreeSix.GeneralPopulation.Labeled.Centering.exists_centered_minimizing_coupling}
&
''' + key + '.\n'
    table_start = source.index(r'\begin{longtable}', source.index(marker))
    table_end = source.index(r'\end{longtable}', table_start)
    source = source[:table_end] + row + source[table_end:]
    source = source.replace('G025 et G026 renvoient', 'G025, G026 et ' + key + ' renvoient')
    source = source.replace(r'\path{validation_025} et \path{validation_026}, sous',
                            r'\path{validation_025}, \path{validation_026} et \path{' + sys.argv[1] + '}, sous')
    start = source.index('Le théorème PB complet de cette version concerne D6.')
    end = source.index('\n', start)
    frontier = (
        f'{key} complète le théorème PB général de minimum sur les profils éventuellement CP d\'une classe admissible non vide. '
        'Les hypothèses sont $m,T\\ge2$, $0<r<m$, une période $P>0$ dont les produits avec les pentes sont entiers, un résidu $0\\le s<P$ et une vraie graine CP à $q_0\\ge2mT$, $q_0\\equiv s\\pmod P$. '
        'Le support IG impose exactement $k$ ou $k+1$ labels hauts selon la couche; ses marges et son invariance par permutation sont démontrées. '
        'Les charges des profils source et canonique sont centrées par mode; avec les marges totales unitaires et l\'horizon $T$, les vrais infima centré et libre coïncident. '
        'Dans cet énoncé général, $\\ell=m-r$ et $f_L,f_H$ désignent les parties fractionnaires des vrais degrés relaxés bas et haut à $q_0$, constantes sur la classe de résidus. '
        'Le même canonique, de somme quadratique $N_0=T[\\ell f_L(1-f_L)+rf_H(1-f_H)]$, est CP éventuellement et minimise ces valeurs sur tous les concurrents éventuellement CP de la classe. '
        'Un vrai couplage minimisant est obtenu. Aucune unicité, finitude générale du minimum ni classification des optima à petit $q$ n\'est ajoutée. '
        'Les résultats spectraux et opérationnels généraux hors D6, les exigences pondérées et le rattrapage historique restent ouverts. '
        'Le clone est uniquement un outil de comparaison mathématique et ne fournit aucune mémoire persistante supplémentaire.')
    source = source[:start] + frontier + source[end:]
    TARGET.write_text(source)
    (SESSION / 'lean_report_path.txt').write_text(str(report_path.relative_to(REPO)) + '\n')
    print('Prepared ' + str(TARGET.relative_to(REPO)))


if __name__ == '__main__':
    main()
