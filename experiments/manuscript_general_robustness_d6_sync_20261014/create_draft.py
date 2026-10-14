#!/usr/bin/env python3
"""Assemble a versioned manuscript from preserved 0.18 and reviewed components."""
from pathlib import Path
import json
import re
import hashlib
S = Path(__file__).resolve().parent
R = S.parents[1]
old = R / 'manuscripts/degree_six/main_v0_18.tex'
text = old.read_text()

def replace(a,b):
    global text
    assert text.count(a) == 1, a[:100]
    text = text.replace(a,b)

replace('Version de travail locale 0.18-local','Version de travail locale 0.19-local')
start=text.index('Cette version 0.18-local')
end=text.index('\n\n',start)
text=text[:start]+r'''Cette version 0.19-local est synchronisée avec G044: $489$ modules et
$3144$ déclarations auditées. Les quatorze énoncés, treize preuves,
quinze références et $196$ identifiants Lean de la version 0.18 sont
conservés littéralement. Quatre propositions supplémentaires reformulent
les résultats compilés G042--G044 sur le budget d'états, les machines
rationnelles, les graines privées mesurables et le raccord D6 par classes
compatibles; leur index ajoute $23$ identifiants. Les frontières
historiques sont actualisées. La consultation Claude est une contribution
éditoriale distincte des preuves compilées. Aucun nouvel audit primaire,
aucune priorité établie ni publication ne sont affirmés.''' +text[end:]
replace("L'antériorité de leur réalisation dans cette famille précise reste à établir au-delà de l'audit ciblé joint.",r'''L'antériorité de leur réalisation dans cette famille précise reste à établir au-delà de l'audit ciblé joint. Sous le contrat causal à action neutre, la valeur minimax est inchangée pour un budget d'au plus $m$ états, des machines rationnelles approchantes et des graines privées mesurables cachées; le raccord D6 s'étend aux classes compatibles de la période générale construite.''')
replace("Le résultat porte sur cette instance et cette classe arithmétique.",r'''Le résultat d'ouverture porte sur cette instance et cette classe arithmétique; la section~\ref{sec:d6-class-constant} donne son raccord aux classes compatibles de la période générale construite.''')
replace("L'encodeur et les noyaux peuvent dépendre de $q$, mais ne sont pas choisis après $i$ ou $\\pi$.",r'''L'encodeur et les noyaux peuvent dépendre de $q$, mais ne sont pas choisis après $i$ ou $\pi$. La section~\ref{sec:measurable-seed} étend le supremum aux préparations et graines privées mesurables cachées en conservant cet ordre et la TV des lois intégrées.''')
a=text.index('Le certificat accepté le plus récent est G041:')
b=text.index('\n\nLes identifiants du tableau',a)
text=text[:a]+r'''Le certificat accepté le plus récent est G044: il couvre $489$ modules
et $3144$ déclarations auditées, dont sept nouvelles depuis G043. Les
$487$ modules de G043 sont conservés avec leurs objets et journaux; deux
modules ont été fraîchement recompilés. L'audit porte sur $2150$ fichiers
sources et $51$ journaux de génération. Ces compteurs ne prétendent pas
que tous les anciens modules ont été recompilés. Les anciennes lignes du
tableau gardent leur provenance. Lean 4.34.1 et les dépendances sont
épinglés; les seuls axiomes logiques admis sont \texttt{Classical.choice},
\texttt{Quot.sound} et \texttt{propext}. L'audit exclut les avertissements,
\texttt{sorry}, \texttt{admit}, \texttt{native\_decide} et tout nouvel
axiome mathématique; signatures, empreintes et axiomes de chaque
déclaration figurent dans le certificat.''' +text[b:]
replace('FCL-062 reste partiel pour le succès causal général.',r'''Au jalon G032, le succès causal FCL-062 restait ouvert; G041 le traite ensuite sous le contrat neutre.''')
replace('Ces limites sont tensorielles: identifier $M_q^{-T}$ à un succès\nrobuste général reste l\'obligation causale FCL-073. L\'ensemble de ces\nextensions est couvert par le certificat G040.',r'''Ces limites tensoriellement établies dans G040 sont raccordées au vrai succès robuste $M_q^{-T}$ par G041 ci-dessous, sous le contrat neutre.''')
replace('G040 accepté renvoie à \\path{validation_040}. Les clés historiques',r'''G040 accepté renvoie à \path{validation_040}; G041, G042, G043 et G044 acceptés renvoient à \path{validation_041}, \path{validation_042}, \path{validation_043} et \path{validation_044}. Les clés historiques''')
replace('Les variantes formelles couvrent aussi les graines privées indépendantes de testeurs avec fibres de tables mesurables.',r'''G043 couvre les graines privées indépendantes à décisions contingentes mesurables par intégration des vraies lois conditionnelles, avec une politique unique avant toutes machines et préparations. L'observable est la TV des lois intégrées; la mesure complète graine--trajectoires et les mémoires privées mises à jour restent hors portée.''')
component=(S/'new_sections_draft.tex').read_text().replace("l'état final conservé", "l'état courant conservé")
(S/'new_sections_draft.tex').write_text(component)
inv=json.loads((S/'delta_scope_inventory.json').read_text())
items=inv['selected_new_lean_identifiers']
items['DegreeSix.GeneralCausal.rational_optimal_constant_success_eq_real']={
 'module':'formal/degree_six/DegreeSix/GeneralCausalRationalMinimax.lean',
 'hypotheses_and_scope':r'Budget exact $m$: égalité des supremums de succès constant rationnel et réel, sans atteinte rationnelle.'}
items['DegreeSix.GeneralTensor.d6_general_scaled_gap_identification']={
 'module':'formal/degree_six/DegreeSix/GeneralD6ClassConstant.lean',
 'hypotheses_and_scope':r'Identité du vrai gap général et D6 au même $q$, sans changement de norme, paramètre ou échelle.'}
assert len(items)==23
# All prior identifiers are before this one-column supplementary map.
table=r'''
\subsection{Index des compléments compilés G042--G044}\label{sec:lean-robust-map}
Les $23$ identifiants ci-dessous complètent les $196$ identifiants
antérieurs, soit $219$ au total. Chaque déclaration appartient à l'audit
G044 et au jalon de sa source. Les signatures complètes et leurs
empreintes restent dans les instantanés gelés du certificat.
{\footnotesize
\begin{longtable}{@{}p{.96\linewidth}@{}}
\toprule
Déclarations et portée\\
\midrule
\endfirsthead
\toprule
Déclarations et portée (suite)\\
\midrule
\endhead
'''
def latex_description(value):
    substitutions={'≤':r'$\le$', '≥':r'$\ge$', 'α':r'$\alpha$', 'β':r'$\beta$',
      'ε':r'$\varepsilon$', 'Ω':r'$\Omega$', 'ρ':r'$\rho$', 'θ':r'$\theta$',
      '→':r'$\to$', '∞':r'$\infty$', '≡':r'$\equiv$'}
    value=value.replace('_',r'\_').replace('’',"'").replace('œ',r'\oe{}')
    for a,b in substitutions.items(): value=value.replace(a,b)
    return value
for name,item in items.items():
    table+=r'\path{'+name+'}'+ '\n'+latex_description(item['hypotheses_and_scope'])+r'\\[1ex]'+'\n'
table+=r'''\bottomrule
\end{longtable}
}
'''
a=text.index('\\paragraph{Portée et provenance.}')
b=text.index('\\appendix',a)
text=text[:a]+component+table+'\n'+(S/'frontier_draft.tex').read_text()+text[b:]
# Version every draft; preserve failed or superseded candidates.
versions=list(S.glob('draft[0-9][0-9][0-9].tex'))
n=max([int(p.stem[-3:]) for p in versions],default=0)+1
out=S/f'draft{n:03d}.tex'
assert not out.exists()
out.write_text(text)
(S/f'draft{n:03d}_selected_declarations.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'draft':str(out.relative_to(R)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'new_ids':len(items),'total_ids':len(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}',text))}))
