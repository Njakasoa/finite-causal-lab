#!/usr/bin/env python3
"""Reproduce the local 0.18 draft from the immutable accepted 0.17 source."""
import json
from prepare import (DRAFT, FROZEN, FROZEN_SHA256, OLD, RELEASE, SESSION,
                     audit_render, protected_parts, read, replace_once, sha)

CAUSAL_SECTION = r"""
\subsection{Pont causal à horizon fini : compilation locale}\label{sec:causal-general}
Les signatures nouvelles ci-dessous ont une compilation locale réussie; leur audit global G041 et l'acceptation root restent en attente.
Cette extension porte sur un horizon $T\ge2$, un nombre d'états $m>0$ et
une taille $n=mq+r>0$, avec $m,T,q,r\in\N$. Le type fini non vide $L$
des labels a exactement $n$ éléments; le type fini $\mathcal A$ des actions
est fixé. La réponse idéale est une application arbitraire
$R:L\times\mathcal A\to L$ munie d'une action neutre $a_0$ telle que
$R(i,a_0)=i$ pour tout $i$. Les autres actions n'ont aucune hypothèse
d'injectivité ou de loi de groupe.

\paragraph{Interface et ordre des quantificateurs.}
Une machine est un encodeur $E:L\to\PP(\operatorname{Fin}m)$ et des noyaux
$Q_t:\operatorname{Fin}m\times\mathcal A\to
\PP(L\times\operatorname{Fin}m)$, pour $t\in\operatorname{Fin}T$.
Le label est lu seulement par l'encodeur initial. À chaque tour, la
politique choisit une action à partir du transcript déjà observé, puis
le noyau tire conjointement l'observation et l'état suivant.
L'état dans $\operatorname{Fin}m$ est toute la mémoire persistante de
la machine; l'horloge est extérieure. Les tirages conditionnels sont
frais. Aucune graine partagée persistante, copie du label ou copie du
transcript n'est ajoutée à la machine. La politique peut garder le
transcript et effectuer ses propres tirages comportementaux.

La préparation est une loi $\rho\in\PP(L)$ et la politique adaptative
randomisée est une famille
$\pi_t:\mathcal H_t\to\PP(\mathcal A)$, où
$\mathcal H_t=(\mathcal A\times L)^t$. Pour la loi complète des $T$
paires action-observation, définir le véritable problème opérationnel
\[
 \varepsilon_{m,T,n}(R)=
 \inf_M\ \sup_{\rho,\pi}
 d_{\rm TV}(\mathsf P_M^{\rho,\pi},
            \mathsf P_{\rm ideal}^{\rho,\pi}).
\]
Une même machine $M$ est fixée avant toutes les préparations et toutes
les politiques. Lean définit les deux supremums réels, l'un sur les
labels ponctuels et les politiques, l'autre sur toutes les lois $\rho$
et les politiques. La borne de mélange et l'inclusion des masses de
Dirac prouvent leur égalité pour chaque machine, puis l'égalité des
infimums sur toutes les machines. La formule et l'atteinte pour les
préparations mixtes ont ainsi leurs propres signatures compilées.
La norme tensorielle ne figure pas dans
la définition de ce minimax réel.

\paragraph{Identification spectrale et atteinte.}
Avec les $T$ vecteurs indépendants non négatifs de norme $\ell_T$
unitaire, poser
\[
 \nu_T(B)=\max_x\sum_{e\in(\operatorname{Fin}m)^T}
        B_e\prod_{t=0}^{T-1}x_{t,e_t},
 \qquad \sum_{j=0}^{m-1}x_{t,j}^{\,T}=1,
\]
et
\[
 M_{m,T,q,r}=\min\left\{\nu_T(B):
 B\in\N^{(\operatorname{Fin}m)^T},\ \sum_e B_e=mq+r\right\}.
\]
Ce minimum est pris sur tous les tenseurs naturels de la masse prescrite,
avant toute conclusion de balance ou de support GH. Il est strictement
positif pour $n>0$. Les preuves locales établissent
\begin{equation}\label{eq:general-causal-minimax}
 \varepsilon_{m,T,n}(R)=1-M_{m,T,q,r}^{-T}.
\end{equation}
L'infimum est atteint. Plus précisément, une seule machine vérifie
la borne $d_{\rm TV}\le1-M_{m,T,q,r}^{-T}$ simultanément pour toutes
les lois $\rho$ et toutes les politiques $\pi$ ci-dessus, et possède
cette erreur maximale exacte. Il n'y a ni hypothèse $0<r<m$, ni seuil
asymptotique dans cette identification finie.

Pour la minoration, l'action neutre donne un transcript idéal constant.
La purification et la redirection produisent un calendrier dont chaque
succès est le produit des poids d'incidence. L'AM--GM à $T$ modes borne
tout succès commun par $\nu_T(B)^{-T}$; un label minimise ce succès
puisque $L$ est fini. Pour la majoration, chaque tenseur naturel de masse
$n$ est réalisé exactement par un calendrier sur les mêmes $n$ labels,
en conservant toutes les multiplicités. La borne spectrale d'un calendrier
est atteinte: une perturbation positive du tenseur fournit de vrais
maximiseurs strictement positifs pour $T\ge2$; leur stationnarité construit
des sous-probabilités dans les blocs. La complétion dans ces blocs et
une sous-suite commune compacte des émissions permettent de faire
tendre la perturbation vers zéro. Les cellules nulles, supports
déconnectés, calendriers répétés et états vides sont ainsi admis.
La construction contrôlée domine ensuite la loi idéale complète,
transcript par transcript, pour toute politique adaptative randomisée.
La distance de variation et le mélange commun en $\rho$ transmettent
la même borne à toutes les préparations.

\paragraph{Interface modulaire, classes et raccord D6.}
Pour $L=\operatorname{Fin}n$ et $R(i,a)=i+a\pmod n$, l'action $0$
est neutre; la même machine atteint donc le vrai minimax modulaire.
Lorsque $r>0$, écrire $s_q$ le supremum réel, sur les machines communes,
du plus petit succès de mot constant pour l'action neutre. Les terminaux
locaux donnent, pour tout $q\in\N$,
\[
 s_q=M_{m,T,q,r}^{-T},\qquad
 \varepsilon_{m,T,mq+r}=1-s_q.
\]
La domination ci-dessus donne simultanément la garantie opérationnelle
$1-\varepsilon_{m,T,mq+r}=s_q$ sous toutes les politiques, y compris
randomisées; le succès de mot constant ne remplace pas la définition
de l'erreur en variation des transcripts.

Pour le format fixé $m,T\ge2$ et $0<r<m$, le raccord conserve les
mêmes $D$, période suffisante $P>0$ et constantes atteintes $C_s$ de
G040, choisis avant toutes les classes $s<P$. Avec
$\lambda_q$ le vrai minimum relaxé et $M_q=M_{m,T,q,r}$, toute suite
$q_k\to\infty$ finalement dans la classe $s\pmod P$ vérifie
\begin{align*}
 q_k^3(M_{q_k}-\lambda_{q_k})&\longrightarrow C_s,\\
 q_k^4\left(1-\frac{s_{q_k}}{\lambda_{q_k}^{-T}}\right)
      &\longrightarrow TC_s,\\
 q_k^{T+4}(\lambda_{q_k}^{-T}-s_{q_k})&\longrightarrow TC_s.
\end{align*}
Les classifications zéro/positif de $C_s$ et l'égalité entière-relaxée
exacte éventuelle sont celles du même terminal G040, reprises sans
changer de famille ni de période. Une autre conséquence locale fournit,
pour toutes les tailles assez grandes et sans restriction de classe,
des bornes non négatives $O(q^{-4})$ et $O(q^{-(T+4)})$ pour ces deux
déficits avant leur multiplication par les puissances de $q$.
Leurs coefficients et seuils dépendent du format. La période n'est
pas annoncée minimale; aucune égalité entre constantes de classes
distinctes ni limite générale sans restriction de classe n'est affirmée.

Enfin, les machines générales à $T=3$ et les machines historiques à
trois tours sont en bijection explicite, avec les mêmes lois de transcript,
préparations et infimums opérationnels. Le changement de représentation
des cellules $(\operatorname{Fin}16)^3$ vers les triplets historiques
identifie les vrais domaines, normes et minima entiers et relaxés, pour
tout $q\in\N$. Le raccord à la référence scalaire historique garde son
seuil explicite $q\ge6$. Ces égalités de modèles et de minima ne
transforment pas une branche arithmétique historique ouverte en théorème.

{\small
\begin{longtable}{@{}p{0.91\textwidth}@{}}
\toprule
Sélection de signatures nouvelles réellement compilées\\
\midrule
\endhead
\path{DegreeSix.GeneralCausal.exists_calendar_normal_form}\par
\path{DegreeSix.GeneralCausal.tensor_mass_n_iff_calendar}\par
\path{DegreeSix.GeneralCausal.calendar_spectral_bound}\par
\path{DegreeSix.GeneralCausal.positive_tensor_maximizer_positive}\par
\path{DegreeSix.GeneralCausal.calendar_spectral_attainment}\par
\path{DegreeSix.GeneralCausal.integer_minimum_calendar_attainment}\par
\path{DegreeSix.GeneralCausal.controlled_transcript_domination}\par
\path{DegreeSix.GeneralCausal.controlled_calendar_error_le}\par
\path{DegreeSix.GeneralCausal.preparation_error_le_worst}\par
\path{DegreeSix.GeneralCausal.exists_machine_spectral_worst}\par
\path{DegreeSix.GeneralCausal.minimax_spectral_formula}\par
\path{DegreeSix.GeneralCausal.minimax_attained}\par
\path{DegreeSix.GeneralCausal.preparation_worst_case_eq_point}\par
\path{DegreeSix.GeneralCausal.preparation_minimax_spectral_formula}\par
\path{DegreeSix.GeneralCausal.preparation_minimax_attained}\par
\path{DegreeSix.GeneralCausal.modular_minimax_spectral_formula}\par
\path{DegreeSix.GeneralCausal.modular_success_spectral_formula}\par
\path{DegreeSix.GeneralCausal.modular_minimax_uniform_attainment}\par
\path{DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics}\par
\path{DegreeSix.GeneralCausal.modular_eventual_inverse_power_deficit_bounds}\par
\path{DegreeSix.GeneralCausal.d6_minimax_identification}\par
\path{DegreeSix.GeneralTensor.d6_integer_minimum_identification}\par
\path{DegreeSix.GeneralTensor.d6_relaxed_minimum_identification}\par
\path{DegreeSix.GeneralTensor.d6_relaxed_minimum_eq_scalar_reference}\\[1ex]
Compilation locale; G041 en attente.\\
\bottomrule
\end{longtable}
}

\paragraph{Portée et provenance.}
La revue analytique et les compilations locales ne remplacent pas le certificat global G041; le présent brouillon n'annonce ni son acceptation, ni un PDF final certifié.
Une consultation Claude, lorsqu'elle est retenue dans les notes du lot,
sert à la revue du problème abstrait; aucune de ses conclusions n'est
une prémisse des théorèmes Lean. L'identification ci-dessus porte sur
le contrat exact d'action neutre; les spécialisations modulaires, les
trois limites et les identifications D6 ont les signatures locales
explicitement sélectionnées dans ce tableau.
Les anciennes indications de frontière ci-après décrivent G040 et les
jalons antérieurs; le seul raccord causal nouveau affirmé localement
est celui de cette section. Les claims intégraux FCL-073 et FCL-075,
les variantes à au plus $m$ états, la rationalisation des machines,
les graines générales, les problèmes historiques et l'antériorité exigent leurs propres
contrôles. Aucun nouvel audit primaire extérieur ni revendication de
nouveauté n'est ajouté aux quinze références conservées.

"""


def build_draft():
    assert sha(FROZEN) == FROZEN_SHA256
    assert sha(OLD) == read(FROZEN)["source_sha256"]
    source = OLD.read_text()
    source = replace_once(source, "Version de travail locale 0.17-local",
        "Version de travail locale 0.18-draft --- G041 en préparation")
    old_intro = next(line for line in source.splitlines() if line.startswith("Cette version 0.17-local"))
    source = replace_once(source, old_intro,
        "Cette source 0.18-draft part de la version 0.17-local immuable, synchronisée avec G040 accepté. "
        "Les quatorze énoncés, treize preuves, quinze références et 172 identifiants Lean antérieurs sont "
        "conservés littéralement. Une nouvelle section précise le contrat causal à horizon fini et la "
        "valeur minimax réelle démontrée dans les compilations locales, avec une même machine avant "
        "toutes les préparations et politiques adaptatives randomisées. G041 reste en préparation: "
        "sa revue, son inventaire final et son acceptation root précèdent toute source finale ou tout PDF "
        "certifié. Les réserves antérieures sont datées de leurs certificats. La revue analytique Claude, "
        "la compilation Lean indépendante, l'audit global et la vérification typographique sont distincts. "
        "Aucun nouvel audit d'antériorité, nouveauté ou publication n'est affirmé.")
    source = replace_once(source, r"\subsection{Frontière de la formalisation et antériorité}",
        CAUSAL_SECTION + r"\subsection{Frontière de la formalisation et antériorité}")
    assert protected_parts(source) == protected_parts(OLD.read_text())
    audit_render(source, OLD.read_text())
    return source


def main():
    assert read(RELEASE)["allow_final_preparation"] is False, "A released draft is frozen"
    assert not (SESSION / "verification.json").exists()
    source = build_draft()
    if DRAFT.exists():
        assert DRAFT.read_text() == source, "Preserve an edited review draft; do not overwrite it"
    else:
        DRAFT.write_text(source)
    print(json.dumps({"status": "LOCAL_DRAFT_PREPARED", "draft_sha256": sha(DRAFT),
                      "final_source_prepared": False, "rendered": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
