# Synchronisation de la version 0.19 : audit, texte LaTeX, frontière et contrôles

Cadre de cette réponse : je n'ai lu aucune source et je n'ai rien compilé. Tout ce qui suit repose sur le résumé mathématique fourni. Les renvois `\ref{...}` vers des labels existants de la 0.18 sont des emplacements à aligner, listés en tête du bloc LaTeX.

---

## A. Audit éditorial et scientifique

### A.1 Organisation

**Recommandation : une organisation légèrement plus compacte que le plan actuel.** Le défaut principal de la 0.18 tient à la structure de la §8. Elle mêle une longue carte de couverture et des énoncés mathématiques (IG, pont causal), ce qui place un journal d'audit au milieu de la chaîne logique. Je propose trois déplacements, tous littéraux (aucune réécriture des 14 énoncés et 13 preuves) :

1. **Déplacer la carte de couverture longue** dans l'annexe « carte des artefacts », qui existe déjà.
2. **§7 « Extension générale et contrat opérationnel »** :
   - 7.1 IG (texte existant) ;
   - 7.2 Pont causal (texte existant) ;
   - 7.3 Robustesse du contrat causal (nouveau) ;
   - 7.4 Raccord D6 sur les classes compatibles (nouveau).
3. **§8 « Antériorité, périmètre et frontière »**. Elle reprend l'ancienne §7 littéralement, puis le paragraphe de frontière réécrit. On supprime ainsi le doublon entre « périmètre » (§7) et « frontière et antériorité » (fin de §8), qui est la source la plus probable de contradictions.
4. **§9 « Reproduction et provenance »** : section courte qui renvoie à l'annexe.

**Solution de repli acceptable :** le plan actuel, avec insertion après le pont causal. Il faut alors au minimum que la carte longue passe *après* les nouvelles sous-sections, et que la frontière de §8 remplace explicitement les phrases de périmètre de §7.

### A.2 Ambiguïtés et quantificateurs à verrouiller

1. **Ordre des quantificateurs.**
   - Partie asymptotique : $(m,T,r)$, puis $(D,\mathcal F,P)$, puis la classe $s$, puis les suites $q_n$.
   - Partie opérationnelle : machine, puis $(\text{graine},\rho,\pi)$.
   - La machine paddée et l'approximant rationnel se construisent **à partir de la seule machine**, avant toute préparation, politique ou graine. Cet ordre doit apparaître dans chaque énoncé, pas seulement dans le texte d'introduction.

2. **Trois régimes d'hypothèses à ne pas uniformiser.**
   - Transport (padding, stabilité, tables, graines) : $T\in\mathbb N$ quelconque, $O$ fini quelconque, éventuellement vide pour les tables.
   - Formule spectrale : $m>0$, $T\ge2$, $L\neq\varnothing$, $|L|=mq+r$, $O=L$, action neutre ; ni $0<r<m$ ni injectivité des autres actions.
   - Asymptotique : $0<r<m$ en plus.

   Écrire partout « $m,T\ge2,0<r<m$ » serait plus restrictif que nécessaire, mais pas faux. Étendre la formule spectrale à $T<2$ ou à $O\neq L$ serait faux.

3. **Budget d'états.** La valeur $1-M^{-T}$ est celle du budget d'au plus $m$ états. Rien n'est dit pour un budget supérieur. La lettre $m$ joue deux rôles (module de la masse et budget d'états) : il faut le dire une fois explicitement.

4. **Rationalité.** Sont acquises l'égalité des valeurs (infimum d'erreur, supremum de succès) et l'existence d'une machine rationnelle $\eta$-optimale commune à toutes les $\rho,\pi$. L'atteinte rationnelle n'est **pas** affirmée. L'approximation conserve les zéros de chaque ligne.

5. **Stabilité.** $\beta$ borne la distance TV des lignes **jointes** sur $O\times S$. Deux bornes marginales séparées ne suffisent pas ; le texte en donne un exemple en une ligne.

6. **Graines.**
   - L'observable est la TV entre **lois intégrées**, pas l'espérance des TV conditionnelles. La graine est cachée.
   - Seules les lois observables et préfixe/état intégrées sont construites, sans loi jointe sur $\Omega\times$trajectoires.
   - La quantification sur un univers est une convention de taille.
   - Hypothèse requise : $A$ fini à singletons mesurables. Aucune tribu sur $O$ n'est requise.
   - Exclus : graine révélée, graine partagée, graine corrélée au label, mémoire privée mise à jour par des noyaux arbitraires.

7. **Action de repli.** Le sens table → comportemental utilise une action de repli explicite. L'identité $W\pi=V$ vaut aussi lorsque $W=0$, sans conditionnement sur un événement nul.

8. **Raccord D6.**
   - $P$ est construit. Il n'est ni minimal ni identifié à la période de IG.1 ; la famille de profils n'est pas identifiée à la liste de IG.2.
   - L'égalité $C_s=C$ s'obtient par unicité de la limite le long de $q_0+45Pn$, et non par un calcul direct de la constante IG.
   - Le vrai gain est le point (ii) : il couvre toute suite de la classe $s$ modulo $P$, y compris d'éventuels termes $q_n\not\equiv7\pmod{45}$. Il faut le dire sans l'amplifier.
   - Deux conséquences sont élémentaires mais ne figurent pas dans le paquet formel :
     - la reformulation par le lemme chinois : compatibilité $\iff s\equiv7\pmod{\gcd(P,45)}$ ;
     - $C_s>0$ sur les classes compatibles, puisque le degré 6 force $C\neq0$.

     Il faut soit les omettre, soit les marquer « remarque non formalisée ». Je ne les ai pas mises dans le texte B.

9. **Collisions de notation, à régler avant intégration.** Dans B, j'utilise les substitutions suivantes ; harmonisez avec la 0.18.

   | Lettre | Rôle 1 | Rôle 2 | Choix dans B |
   |---|---|---|---|
   | $E$ | encodeur | énergie | encodeur $\mathcal E$ |
   | $M$ | machine | minimum $M_q$ | machine $\mathfrak M$ |
   | $s$ | indice de classe | succès $s_q$ | succès $\sigma_q$ |
   | $P$ | période | lois | lois $\mathbb P$ |
   | $D$ | majorant de degrés | tables | tables $\mathsf{Tab}$ |
   | $a_0$ | action neutre | première action d'un historique | historiques en $(b_u,o_u)$ |

10. **Faits classiques.**
    - L'équivalence tables/comportemental est la forme, dans ce contrat, de l'équivalence classique entre stratégies mixtes et comportementales sous rappel parfait (Kuhn).
    - La borne $\alpha+T\beta$ est un argument hybride standard.
    - Le padding et la rationalité sont élémentaires.

    Le texte doit le signaler pour ne pas laisser croire à une nouveauté. Citer ou non Kuhn est une décision qui vous appartient : elle entre en conflit avec la règle « 15 références inchangées ». B dit « classique » sans ajouter de référence.

11. **Identification $M_q=M_{16,3,q,10}$ et $\lambda_q=\lambda_{16,3,q,10}$.** La définition D6 prend le supremum sur des vecteurs **non négatifs**. Si la norme générale porte sur tous les vecteurs réels, les deux coïncident sur les tenseurs non négatifs, mais il faut que le texte renvoie à l'endroit où cette identification est établie.

### A.3 Formulations à proscrire

| À proscrire | Remplacer par |
|---|---|
| « la constante $C$ gouverne tout $q$ » / « constante universelle » | « $C_s=C$ pour toute classe compatible modulo $P$ » |
| « la période $P$ », « $P$ minimal », « $P=$ période IG.1 » | « une période $P$ construite » |
| « une machine rationnelle optimale » | « $\eta$-optimale pour tout $\eta>0$ ; atteinte non affirmée » |
| « $m$ états suffisent / sont optimaux » sans précision | « parmi les machines à au plus $m$ états » |
| « les testeurs randomisés sont couverts » sans précision | « graines privées mesurables, indépendantes, cachées » |
| « en moyenne sur la graine, la TV vaut… » | « TV des lois intégrées » |
| « loi jointe graine/trajectoires » (cas mesurable) | réserver au cas d'une graine finie |
| « erreur sur les observations et sur l'état » | « erreur sur la ligne jointe » |
| formule spectrale « pour tout $T$ » ou « toute interface » | « sous (HS) » |
| « vérifié numériquement » pour ces identités | « démontré (formalisé, voir la carte) » |
| « le PDF compilé valide les preuves » | rien de tel |
| « nouveau », « premier », « à notre connaissance inédit » | rien |
| « les questions Presburger / de corps restent ouvertes » sans restriction | « au-delà de ce qui est établi en §§4–6 » |

### A.4 Répartition entre résumé, corps et carte

- **Résumé et résultat d'ouverture :** une phrase chacun (voir B, fin). Pas de statut nouveau, pas d'identifiant Lean.
- **Corps :** quatre propositions, un lemme, deux théorèmes, preuves courtes, une remarque de portée. C'est le bloc B.
- **Carte de couverture :**
  - correspondance énoncé ↔ identifiants G042–G044 ;
  - détail du traitement de $W=0$ ;
  - récursion jointe pour une graine finie ;
  - convention d'univers ;
  - hypothèse « singletons mesurables » ;
  - bornes uniformes $O(q^{-4})$ et $O(q^{-(T+4)})$ hors classe ;
  - nouveau décompte d'identifiants (il remplace 196).

### A.5 Corrections prioritaires de frontières obsolètes

Je n'ai pas le texte de la 0.18 : voici des motifs à rechercher dans le résumé, la §1, la §7, la fin de la §8 et la conclusion.

1. **P1.** Toute phrase disant que le budget d'états, la rationalité des machines ou l'aléa du testeur ne sont « pas traités » ou « non formalisés ». C'est désormais faux dans les limites décrites en A.2 (4 à 7).
2. **P1.** Toute phrase disant que la constante n'est connue que sur $q\equiv7\pmod{45}$, ou que le lien IG ↔ D6 reste à établir. C'est faux pour les classes compatibles.
3. **P1.** Toute mention, comme « à faire » ou « conjectural », de la borne uniforme des degrés de tous les minimiseurs, de la finitude de la famille de profils, de la récupération pour des cibles irrationnelles ou des supports singuliers, ou de l'existence et l'atteinte de $C_s$. Tout cela est acquis dans le contrat fixe.
4. **P2.** Les doublons « périmètre » (§7) et « frontière » (§8) : n'en garder qu'un, celui de C.
5. **P2.** La §1 « quantificateurs » : vérifier qu'elle écrit $\inf_{\mathfrak M}\sup_{\rho,\pi}$ et qu'elle mentionne l'extension aux graines sans changer l'observable.
6. **P3.** Les nombres : 196 identifiants, 43 pages, numéro de version, renvois de numérotation après déplacement.
7. **P3.** Ne pas rétracter les résultats arithmétiques D6 du corps (degré exact, corps des optima, conséquences déjà démontrées) en généralisant une phrase « questions de corps ouvertes ».

---

## B. Texte LaTeX à intégrer

```latex
% ======================================================================
% Version 0.19 -- à insérer après « Pont causal à horizon fini ».
% Labels existants à aligner (placeholders) :
%   ssec:pont-causal, thm:pont-causal, def:loi-ideale, def:succes,
%   thm:IG, def:Mq-lambdaq, thm:D6-limite, thm:degre6,
%   sec:degre, sec:semilineaire, sec:anteriorite
% Notations : encodeur \mathcal E (E reste l'énergie), machine \mathfrak M
% (M reste le minimum), succès \sigma_q (= s_q de la 0.18), lois \mathbb P.
% ======================================================================

\subsection{Robustesse du contrat causal}\label{ssec:robustesse}

\paragraph{Cadre.}
On reprend le contrat causal fini de la
sous-section~\ref{ssec:pont-causal}. Horizon $T\in\mathbb N$ ; types finis
$L$ (labels), $S$ (états), $A$ (actions), $O$ (observations). Une
\emph{machine} $\mathfrak M=(\mathcal E,(Q_t)_{t<T})$ est la donnée d'un
encodeur $\mathcal E:L\to\operatorname{Prob}(S)$ et de noyaux joints
$Q_t:S\times A\to\operatorname{Prob}(O\times S)$ : le label est lu une
seule fois, l'action $b_t$ précède le tirage joint
$(o_t,s_{t+1})\sim Q_t(s_t,b_t)$, l'horloge est extérieure et $S$ porte
toute la mémoire persistante du simulateur. Le testeur, à rappel parfait,
joue une politique comportementale $\pi=(\pi_t)_{t<T}$,
$\pi_t:H_t\to\operatorname{Prob}(A)$, $H_t=(A\times O)^t$ ; la préparation
est $\rho\in\operatorname{Prob}(L)$. On note
$\mathbb P^{\rho,\pi}_{\mathfrak M}$ la loi du transcript,
$\mathbb P^{\rho,\pi}_{\mathrm{id}}$ la loi idéale de la
définition~\ref{def:loi-ideale}, et
\[
  \operatorname{err}(\mathfrak M)=\sup_{\rho,\pi}
  \mathrm{TV}\bigl(\mathbb P^{\rho,\pi}_{\mathfrak M},
  \mathbb P^{\rho,\pi}_{\mathrm{id}}\bigr).
\]
Pour $k\in\mathbb N$, $\mathbf{Mach}_k$ est l'ensemble des machines
d'espace d'états $[k]=\{0,\dots,k-1\}$, et
$\mathbf{Mach}_{\le m}=\bigcup_{k\le m}\mathbf{Mach}_k$ (réunion effective
sur les tailles, non une convention).

On dit que les \emph{hypothèses spectrales} \textup{(HS)} sont satisfaites
si $m>0$, $T\ge2$, $L$ est non vide de cardinal $mq+r$, $O=L$, et
$R:L\times A\to L$ est une réponse idéale munie d'une action neutre $a_0$,
$R(i,a_0)=i$ ; on ne suppose ni l'injectivité des autres actions ni
$0<r<m$. Sous \textup{(HS)}, le théorème~\ref{thm:pont-causal} s'écrit
\begin{equation}\label{eq:valeur-spectrale}
  \min_{\mathfrak M\in\mathbf{Mach}_m}\operatorname{err}(\mathfrak M)
  =1-M_{m,T,q,r}^{-T},
\end{equation}
et le succès optimisé de la définition~\ref{def:succes} vaut
$\sigma_q=M_{m,T,q,r}^{-T}$. Ici $m$ est à la fois le module de la masse
et le budget d'états.

\begin{proposition}[Budget d'au plus $m$ états]\label{prop:budget}
Soient $T\in\mathbb N$, $L,A,O$ finis et $1\le k\le m$. À toute
$\mathfrak M\in\mathbf{Mach}_k$ on associe, à partir de $\mathfrak M$
seule, une machine $\mathfrak M^{\uparrow}\in\mathbf{Mach}_m$ telle que,
pour toutes $\rho,\pi$, les lois jointes (label, préfixe, état) de
$\mathfrak M^{\uparrow}$ soient les images de celles de $\mathfrak M$ par
une injection $[k]\hookrightarrow[m]$ ; en particulier
$\mathbb P^{\rho,\pi}_{\mathfrak M^\uparrow}=\mathbb P^{\rho,\pi}_{\mathfrak M}$.
Si $L\neq\varnothing$, alors $\mathbf{Mach}_0=\varnothing$. Par conséquent
$\inf_{\mathbf{Mach}_{\le m}}\operatorname{err}
=\inf_{\mathbf{Mach}_m}\operatorname{err}$, et sous \textup{(HS)} cette
valeur vaut $1-M_{m,T,q,r}^{-T}$ et est atteinte dans $\mathbf{Mach}_m$.
\end{proposition}

\begin{proof}
Soient $\iota:[k]\to[m]$ l'inclusion et $\kappa:[m]\to[k]$ une
rétraction, $\kappa\circ\iota=\mathrm{id}$ (elle existe car $k\ge1$). On
pose $\mathcal E^\uparrow(\ell)=\iota_\#\mathcal E(\ell)$ et
$Q^\uparrow_t(s,b)=(\mathrm{id}_O\times\iota)_\#Q_t(\kappa(s),b)$. Par
récurrence sur $t$, la loi de $(\ell,h_t,s_t)$ sous $\mathfrak M^\uparrow$
est l'image de celle sous $\mathfrak M$ par
$\mathrm{id}\times\mathrm{id}\times\iota$ : l'étape d'action utilise le
même noyau $\pi_t$, et l'étape de transition n'évalue $Q^\uparrow_t$
qu'en des états de $\iota([k])$, où $\kappa\circ\iota=\mathrm{id}$. La
marginalisation de l'état donne l'égalité des transcripts. Si
$L\neq\varnothing$, aucun encodeur vers $\operatorname{Prob}(\varnothing)$
n'existe. L'égalité des infimums découle de
$\mathbf{Mach}_m\subset\mathbf{Mach}_{\le m}$ et de
$\operatorname{err}(\mathfrak M^\uparrow)=\operatorname{err}(\mathfrak M)$ ;
l'atteinte, de~\eqref{eq:valeur-spectrale}.
\end{proof}

\begin{definition}\label{def:machine-rationnelle}
Une machine est \emph{rationnelle} si toutes les lois $\mathcal E(\ell)$
et toutes les lois jointes $Q_t(s,b)$ sur $O\times S$ ont des poids
rationnels positifs ou nuls, de somme exactement $1$. On note
$\mathbf{Mach}^{\mathbb Q}_k$ et
$\mathbf{Mach}^{\mathbb Q}_{\le m}=\bigcup_{k\le m}\mathbf{Mach}^{\mathbb Q}_k$.
\end{definition}

\begin{lemma}[Stabilité]\label{lem:stabilite}
Soient $\mathfrak M=(\mathcal E,Q)$ et $\mathfrak M'=(\mathcal E',Q')$ deux
machines sur les mêmes $L,S,A,O$ et le même horizon $T$. Si
$\mathrm{TV}(\mathcal E(\ell),\mathcal E'(\ell))\le\alpha$ pour tout $\ell$
et $\mathrm{TV}(Q_t(s,b),Q'_t(s,b))\le\beta$ pour tous $t,s,b$, distance
prise entre lois \emph{jointes} sur $O\times S$, alors pour toute
préparation $\rho$ et toute politique comportementale adaptative $\pi$,
\[
  \mathrm{TV}\bigl(\mathbb P^{\rho,\pi}_{\mathfrak M},
  \mathbb P^{\rho,\pi}_{\mathfrak M'}\bigr)\le\alpha+T\beta .
\]
\end{lemma}

\begin{proof}
Soient $\nu_t,\nu'_t$ les lois de $(\ell,h_t,s_t)$. On a
$\nu_0=\rho\otimes\mathcal E$, donc $\mathrm{TV}(\nu_0,\nu'_0)\le\alpha$.
Le passage de $\nu_t$ à $\nu_{t+1}$ compose le noyau d'action $\pi_t$,
commun aux deux machines et donc contractant, puis le noyau de transition ;
or $\mathrm{TV}(\nu K,\nu'K')\le\mathrm{TV}(\nu,\nu')
+\sup_x\mathrm{TV}(K(x),K'(x))$. Ainsi
$\mathrm{TV}(\nu_T,\nu'_T)\le\alpha+T\beta$, et la projection sur les
transcripts n'augmente pas la distance.
\end{proof}

\begin{remark}
L'hypothèse porte sur la ligne jointe : pour $O=S=\{0,1\}$ et $X$
uniforme, les lois de $(X,X)$ et de $(X,1-X)$ ont mêmes marginales et
sont à distance~$1$.
\end{remark}

\begin{proposition}[Machines rationnelles]\label{prop:rationnel}
Soient $T\in\mathbb N$, $L,A,O$ finis, $k\ge1$ et
$\mathfrak M\in\mathbf{Mach}_k$. Pour tout $\eta>0$, il existe
$\mathfrak M_\eta\in\mathbf{Mach}^{\mathbb Q}_k$, construite avant le
choix de $\rho$ et $\pi$, nulle partout où la ligne correspondante de
$\mathfrak M$ l'est, telle que
$\mathrm{TV}(\mathbb P^{\rho,\pi}_{\mathfrak M_\eta},
\mathbb P^{\rho,\pi}_{\mathfrak M})\le\eta$ pour toutes $\rho,\pi$. Sous
\textup{(HS)},
\[
  \inf_{\mathbf{Mach}^{\mathbb Q}_{\le m}}\operatorname{err}
  =\inf_{\mathbf{Mach}^{\mathbb Q}_{m}}\operatorname{err}
  =1-M_{m,T,q,r}^{-T},
\]
le succès optimisé restreint aux machines rationnelles vaut encore
$\sigma_q=M_{m,T,q,r}^{-T}$, et pour tout $\eta>0$ une même machine
rationnelle à $m$ états est $\eta$-optimale pour toutes $\rho,\pi$.
L'atteinte par une machine rationnelle n'est pas affirmée.
\end{proposition}

\begin{proof}
Une loi sur un ensemble fini s'approche par des lois rationnelles de même
support : on approche par des rationnels positifs toutes les coordonnées
non nulles sauf une, qui reçoit le complément, positif si l'approximation
est assez fine. On traite ainsi chaque ligne de $\mathcal E$ et de chaque
$Q_t$ avec une précision assurant $\alpha+T\beta\le\eta$, et l'on applique
le lemme~\ref{lem:stabilite}. Sous \textup{(HS)}, appliqué à une machine
optimale de~\eqref{eq:valeur-spectrale}, cela donne
$\operatorname{err}(\mathfrak M_\eta)\le1-M^{-T}+\eta$ avec
$\mathfrak M_\eta\in\mathbf{Mach}^{\mathbb Q}_m
\subset\mathbf{Mach}^{\mathbb Q}_{\le m}$ ; l'inégalité inverse découle de
$\mathbf{Mach}^{\mathbb Q}_{\le m}\subset\mathbf{Mach}_{\le m}$ et de la
proposition~\ref{prop:budget}. Le cas du succès se traite de la même
manière.
\end{proof}

\paragraph{Tables et graines privées.}
Une \emph{table} est une famille $d=(d_t)_{t<T}$, $d_t:H_t\to A$ ;
l'ensemble $\mathsf{Tab}$ des tables est fini. Une table est
\emph{compatible} avec
$h=((b_0,o_0),\dots,(b_{t-1},o_{t-1}))$ si $d_u(h_u)=b_u$ pour tout $u<t$,
$h_u$ désignant le préfixe de longueur $u$. La loi préfixe/état d'une
machine se factorise en un poids du testeur et un poids interventionnel
$w^\rho_{\mathfrak M}$ qui ne dépend pas de la politique :
\[
  \mathbb P^{\rho,\pi}_{\mathfrak M}(\ell,h,s_t)
  =\Bigl(\prod_{u<t}\pi_u(b_u\mid h_u)\Bigr)\,w^\rho_{\mathfrak M}(\ell,h,s_t).
\]
Pour une loi normalisée $\mu$ sur $\mathsf{Tab}$ et $h\in H_t$, on pose
$W_\mu(h)=\mu\{d\text{ compatible avec }h\}$,
$V_\mu(h,a)=\mu\{d\text{ compatible avec }h,\ d_t(h)=a\}$, et, pour une
action de repli fixée $\bar a\in A$,
\[
  \pi^\mu_t(a\mid h)=V_\mu(h,a)/W_\mu(h)\ \text{ si } W_\mu(h)>0,
  \qquad \pi^\mu_t(\cdot\mid h)=\delta_{\bar a}\ \text{ sinon.}
\]

\begin{proposition}[Tables et politiques comportementales]\label{prop:tables}
Soient $T\in\mathbb N$, $L,S,A,O$ finis ($O$ éventuellement vide) et
$\bar a\in A$.
\begin{enumerate}
\item[(i)] Pour toute loi normalisée $\mu$ sur $\mathsf{Tab}$, la
politique $\pi^\mu$, définie avant le choix de la machine, du label et de
la préparation, vérifie $W_\mu(h)\,\pi^\mu_t(a\mid h)=V_\mu(h,a)$ pour
tous $h,a$, y compris lorsque $W_\mu(h)=0$, et pour toutes
$\mathfrak M,\rho$,
$\sum_{d}\mu(d)\,\mathbb P^{\rho,d}_{\mathfrak M}
=\mathbb P^{\rho,\pi^\mu}_{\mathfrak M}$, au niveau des lois préfixe/état
et donc des transcripts.
\item[(ii)] Pour toute politique comportementale $\pi$, la loi produit
$\mu_\pi=\bigotimes_{t<T,\,h\in H_t}\pi_t(\cdot\mid h)$ des décisions
indépendantes à tous les nœuds vérifie
$\sum_d\mu_\pi(d)\,\mathbb P^{\rho,d}_{\mathfrak M}
=\mathbb P^{\rho,\pi}_{\mathfrak M}$ pour toutes $\mathfrak M,\rho$.
\end{enumerate}
\end{proposition}

\begin{proof}
Par la factorisation,
$\mathbb P^{\rho,d}_{\mathfrak M}
=\mathbf 1[d\text{ compatible avec }h]\,w^\rho_{\mathfrak M}$, donc
$\sum_d\mu(d)\mathbb P^{\rho,d}_{\mathfrak M}=W_\mu(h)\,w^\rho_{\mathfrak M}$.
Une table compatible avec $h\cdot(b,o)$ est exactement une table
compatible avec $h$ qui prescrit $b$ en $h$, sans contrainte sur $o$ ;
d'où $W_\mu(h\cdot(b,o))=V_\mu(h,b)=W_\mu(h)\,\pi^\mu_t(b\mid h)$, la
seconde égalité étant triviale si $W_\mu(h)=0$ puisque
$0\le V_\mu\le W_\mu$. Par récurrence,
$W_\mu(h)=\prod_{u<t}\pi^\mu_u(b_u\mid h_u)$, ce qui donne (i). Pour (ii),
les nœuds $h_0,\dots,h_{t-1}$ visités par un historique sont deux à deux
distincts, car de longueurs différentes ; sous la loi produit,
$W_{\mu_\pi}(h)=\prod_{u<t}\pi_u(b_u\mid h_u)$.
\end{proof}

\begin{definition}[Testeur à graine privée]\label{def:graine}
Un testeur à graine privée est la donnée d'un espace probabilisé
$(\Omega,\mathcal F,\mu)$ et d'une décision contingente
$d:\Omega\to\mathsf{Tab}$ dont chaque coordonnée
$\omega\mapsto d_t(\omega)(h)$ est mesurable ($A$ étant muni d'une tribu
dont les singletons sont mesurables). La graine est tirée indépendamment
du label et du simulateur, et n'est révélée à aucun des deux. La loi
observable est la loi intégrée
\[
  \mathbb P^{\rho,(\mu,d)}_{\mathfrak M}
  =\int_\Omega\mathbb P^{\rho,d(\omega)}_{\mathfrak M}\,\mu(d\omega),
\]
et de même pour la loi idéale.
\end{definition}

\begin{proposition}[Graines mesurables]\label{prop:graines}
Sous les hypothèses de la proposition~\ref{prop:tables}, soit
$(\Omega,\mathcal F,\mu,d)$ un testeur à graine privée et $\nu=d_\#\mu$.
Pour toutes $\mathfrak M,\rho$, la loi
$\mathbb P^{\rho,(\mu,d)}_{\mathfrak M}$ est une loi de probabilité et
$\mathbb P^{\rho,(\mu,d)}_{\mathfrak M}=\mathbb P^{\rho,\pi^\nu}_{\mathfrak M}$,
avec la même politique $\pi^\nu$ pour toutes $\mathfrak M$ et $\rho$.
Réciproquement, toute politique comportementale $\pi$ est réalisée par
$(\mathsf{Tab},2^{\mathsf{Tab}},\mu_\pi,\mathrm{id})$. En conséquence,
pour toute machine $\mathfrak M$ fixée, les ensembles de valeurs
$\{\mathrm{TV}(\mathbb P^{\rho,(\mu,d)}_{\mathfrak M},
\mathbb P^{\rho,(\mu,d)}_{\mathrm{id}})\}$ et
$\{\mathrm{TV}(\mathbb P^{\rho,\pi}_{\mathfrak M},
\mathbb P^{\rho,\pi}_{\mathrm{id}})\}$ coïncident, et leur borne supérieure
commune est $\operatorname{err}(\mathfrak M)$.
\end{proposition}

\begin{proof}
Chaque fibre $\{d=d^\ast\}$ est une intersection finie d'ensembles
mesurables, donc $\nu$ est bien définie sur l'ensemble fini
$\mathsf{Tab}$. Pour chaque transcript $x$, la fonction
$\omega\mapsto\mathbb P^{\rho,d(\omega)}_{\mathfrak M}(x)$ est étagée à
valeurs dans $[0,1]$, donc intégrable, d'intégrale
$\sum_{d^\ast}\nu(d^\ast)\,\mathbb P^{\rho,d^\ast}_{\mathfrak M}(x)$ ; la
somme sur $x$ vaut $1$. On conclut par la
proposition~\ref{prop:tables}(i), appliquée à $\nu$ pour la machine et
pour la loi idéale, puis par (ii) pour la réciproque.
\end{proof}

\begin{remark}[Portée]\label{rem:portee}
(a) La distance est celle des lois intégrées,
$\mathrm{TV}(\int\cdot\,d\mu,\int\cdot\,d\mu)$, et non
$\int\mathrm{TV}\,d\mu$ ; la graine reste cachée.
(b) Seules les lois observables et préfixe/état intégrées sont
construites ; on ne construit pas de loi jointe sur
$\Omega\times$trajectoires. Pour une graine finie, la récursion jointe
graine/historique/état est construite, et sa marginalisation redonne
exactement le mélange.
(c) Dans la formalisation, la quantification porte sur tous les espaces
probabilisés d'un univers fixé ; c'est une convention de taille, non la
restriction à un espace particulier.
(d) Ne sont pas couverts : une mémoire privée du testeur mise à jour par
des noyaux arbitraires, une graine révélée ou partagée avec le simulateur,
une graine corrélée au label.
(e) La proposition~\ref{prop:tables} est la forme, dans ce contrat, de
l'équivalence classique entre stratégies mixtes et comportementales sous
rappel parfait ; le lemme~\ref{lem:stabilite} est un argument hybride
standard. Aucune nouveauté n'est revendiquée.
\end{remark}

\begin{theorem}[Terminal conjoint]\label{thm:terminal-conjoint}
Sous \textup{(HS)},
\[
  \inf_{\mathfrak M\in\mathbf{Mach}^{\mathbb Q}_{\le m}}\
  \sup_{(\Omega,\mathcal F,\mu,d),\,\rho}\
  \mathrm{TV}\bigl(\mathbb P^{\rho,(\mu,d)}_{\mathfrak M},
  \mathbb P^{\rho,(\mu,d)}_{\mathrm{id}}\bigr)
  =1-M_{m,T,q,r}^{-T}.
\]
Pour tout $\eta>0$, une même machine rationnelle à $m$ états, choisie
avant toute graine et toute préparation, réalise cette valeur à $\eta$
près contre tous les testeurs à graine privée, quel que soit leur espace
probabilisé. La graine n'intervient dans aucun encodeur ni aucun noyau ;
l'atteinte rationnelle n'est pas affirmée.
\end{theorem}

\begin{proof}
D'après la proposition~\ref{prop:graines}, le supremum intérieur vaut
$\operatorname{err}(\mathfrak M)$ pour chaque machine. La minoration
découle de $\mathbf{Mach}^{\mathbb Q}_{\le m}\subset\mathbf{Mach}_{\le m}$
et de la proposition~\ref{prop:budget} ; la majoration, de la
proposition~\ref{prop:rationnel}.
\end{proof}

\subsection{Raccord D6 sur les classes compatibles}\label{ssec:raccord-d6}

On spécialise le théorème~\ref{thm:IG} à $m=16$, $T=3$, $r=10$. Pour tout
$q$, on a $M_q=M_{16,3,q,10}$ et $\lambda_q=\lambda_{16,3,q,10}$ : les deux
problèmes portent sur les mêmes tenseurs naturels de format $16^3$ et de
masse $16q+10$, avec la même norme et la même relaxation à marges
entières (définition~\ref{def:Mq-lambdaq} et théorème~\ref{thm:IG}).
Soient $D$, $\mathcal F$ et $P>0$ le majorant de degrés, la famille finie
de profils centrés et la période construits par ce théorème pour ces
paramètres. On ne les identifie à aucune période ni à aucune liste
particulière des notes antérieures, et l'on n'affirme pas la minimalité
de $P$. Une classe $s\in\{0,\dots,P-1\}$ est dite \emph{compatible} s'il
existe $q_0\in\mathbb N$ tel que $q_0\equiv s\pmod P$ et
$q_0\equiv7\pmod{45}$.

\begin{theorem}[Constante D6 sur les classes compatibles]\label{thm:d6-compatibles}
Soit $s$ une classe compatible.
\begin{enumerate}
\item[(i)] $C_s=\Gamma E=C$ ; en particulier $C_s$ est algébrique de
degré exactement $6$. Le minimum variationnel définissant $C_s$ est
atteint par une paire orientation/profil, une graine et un couplage
admissibles fournis par le théorème~\ref{thm:IG}.
\item[(ii)] Pour toute suite $q_n\to\infty$ telle que $q_n\equiv s\pmod P$
à partir d'un certain rang,
\[
  q_n^3\bigl(M_{q_n}-\lambda_{q_n}\bigr)\to C,\qquad
  q_n^4\bigl[1-\sigma_{q_n}\lambda_{q_n}^{3}\bigr]\to3C,\qquad
  q_n^{7}\bigl[\lambda_{q_n}^{-3}-\sigma_{q_n}\bigr]\to3C.
\]
\item[(iii)] La classe $7\bmod P$ est compatible (témoin $q_0=7$).
\end{enumerate}
\end{theorem}

\begin{proof}
Le point (iii) est immédiat. Pour (i), la progression $q_0+45Pn$ est
contenue à la fois dans la classe $s$ modulo $P$ et dans la classe $7$
modulo $45$. Le long de cette progression, le théorème~\ref{thm:IG} donne
$q^3(M_{16,3,q,10}-\lambda_{16,3,q,10})\to C_s$, et le
théorème~\ref{thm:D6-limite} donne $q^3(M_q-\lambda_q)\to C$. Les deux
suites coïncident terme à terme, d'où $C_s=C$ par unicité de la limite ;
le degré provient du théorème~\ref{thm:degre6}, et l'atteinte du
théorème~\ref{thm:IG}. Le point (ii) résulte alors du
théorème~\ref{thm:IG}, appliqué à une suite quelconque de la classe $s$,
et, pour les déficits, du théorème~\ref{thm:pont-causal} avec $T=3$, dont
les limites valent $T\,C_s=3C$.
\end{proof}

\begin{remark}
Le point (ii) porte sur toutes les suites de la classe $s$ modulo $P$, y
compris d'éventuels termes $q_n\not\equiv7\pmod{45}$. Il ne dit rien des
classes non compatibles, n'identifie pas entre elles des classes
arbitraires et n'utilise aucune minimalité de $P$ ; une période raffinée
ne fournit pas de conclusion pour une période plus grossière.
\end{remark}
```

**Phrase pour le résumé :**

```latex
Dans le contrat causal fini, la valeur minimax $1-M_{m,T,q,r}^{-T}$ est
inchangée lorsqu'on autorise un budget d'au plus $m$ états, lorsqu'on se
restreint aux machines rationnelles (valeur approchée, sans atteinte
affirmée) ou lorsque le testeur dispose d'une graine privée mesurable ;
pour $(m,T,r)=(16,3,10)$, la constante limite vaut $C$ sur toute classe,
modulo la période générale construite, qui rencontre $q\equiv7\pmod{45}$.
```

**Phrase pour le résultat d'ouverture (§1, après l'interprétation opérationnelle) :**

```latex
La valeur minimax garde la même forme $\inf_{\mathfrak M}\sup$, la machine
étant choisie avant la préparation, la politique et l'éventuelle graine
privée du testeur (sous-section~\ref{ssec:robustesse}).
```

---

## C. Paragraphe de frontière actualisé

```latex
\subsection{Frontière}\label{ssec:frontiere}
Dans le contrat fixe, où $m$, $T\ge2$ et $0<r<m$ sont choisis avant $q$,
sont établis et formalisés (voir la carte de couverture) :
\begin{itemize}
\item la borne uniforme des degrés de tous les minimiseurs, la famille
finie de profils et le développement scalaire ;
\item la limite IG par classe modulo une période construite $P$, avec des
constantes $C_s$ finies, positives ou nulles et atteintes, nulles
exactement sur les classes admettant un témoin GH ;
\item le traitement des supports singuliers et la récupération entière, y
compris pour des cibles optimales irrationnelles ;
\item le pont causal fini et ses deux déficits ;
\item l'invariance de la valeur minimax pour un budget d'au plus $m$
états, pour la restriction aux machines rationnelles et pour les graines
privées mesurables ;
\item le raccord D6 sur les classes compatibles.
\end{itemize}
Les résultats arithmétiques D6 des sections~\ref{sec:degre}
à~\ref{sec:semilineaire} restent valables tels qu'énoncés.

Ne sont pas traités ici :
\begin{itemize}
\item les variantes spectrales $T\in\{0,1\}$ et les interfaces autres que
$O=L$ avec action neutre ;
\item un budget d'états supérieur à $m$ ;
\item les mémoires privées du testeur mises à jour par des noyaux
arbitraires, les graines révélées, partagées ou corrélées au label, et
une loi jointe graine$\times$trajectoires ;
\item l'atteinte par une machine rationnelle en général ;
\item la période minimale, une limite sans restriction de classe et les
classes D6 non compatibles ;
\item l'identification de $D$, $P$ et de la famille de profils avec les
témoins des notes antérieures, ainsi que les constantes et seuils
historiques exacts ;
\item les questions de hauteur, de Presburger, de corps minimal et de
pondération au-delà de ce que démontrent les sections~\ref{sec:degre}
à~\ref{sec:semilineaire} ;
\item l'audit des sources primaires.
\end{itemize}
L'antériorité est traitée en section~\ref{sec:anteriorite}, sans
revendication nouvelle. La compilation du présent document ne vaut pas
vérification des énoncés formels.
```

---

## D. Contrôles indispensables avant livraison du PDF

1. **Énoncé par énoncé, contre la carte.** Pour chaque proposition et théorème de B, comparer avec l'énoncé formel correspondant de G042–G044 :
   - ordre des quantificateurs ;
   - hypothèses (HS), en particulier $L\neq\varnothing$ ;
   - $k\ge1$ pour le padding ;
   - réunion effective $k\le m$ ;
   - normalisation exacte des lois rationnelles ;
   - singletons mesurables ;
   - action de repli.

   Supprimer de B tout ce qui n'a pas de contrepartie formelle.
2. **Identification $M_q=M_{16,3,q,10}$ et $\lambda_q=\lambda_{16,3,q,10}$.** Vérifier que la norme générale et la norme D6 (vecteurs non négatifs) sont bien identifiées dans un énoncé formel, et y renvoyer précisément.
3. **Déficits pour $T=3$.** Contrôler les exposants $q^4$ et $q^7$, les facteurs $\lambda^{3}$ et $\lambda^{-3}$, et la limite $3C$ face au théorème du pont causal ; vérifier que $\sigma_q$ est bien le $s_q$ de la 0.18.
4. **Succès rationnel.** Vérifier que l'énoncé formel couvre le supremum de succès, pas seulement l'infimum d'erreur, et que l'argument « même manière » de la preuve est fidèle.
5. **Conservation littérale.** Comparer la 0.19 à la 0.18 :
   - les 14 énoncés, 13 preuves et 15 références sont inchangés ;
   - aucun coefficient ni intervalle du certificat D6 n'a bougé ;
   - aucune entrée bibliographique n'a été ajoutée ;
   - la question de la mention de Kuhn est tranchée.
6. **Recherche des motifs obsolètes de A.5** dans le résumé, la §1, l'ancienne §7, la frontière et la conclusion. Chaque occurrence est corrigée ou supprimée, pas seulement contredite plus loin.
7. **Notations.** Les collisions $E$, $M$, $s$, $P$, $D$, $a_0$ sont résolues de façon cohérente avec la 0.18, et tous les `\ref` placeholders pointent vers des labels existants (aucun « ?? » dans le PDF).
8. **Nombres et méta-données.** Mettre à jour le nombre d'identifiants Lean (196 → nouveau total), le nombre de pages, la version et la date. Rattacher les entrées G042–G044 de la carte à l'état formel qui les contient réellement, attesté par le responsable de la formalisation et non par la compilation du PDF.
9. **Vocabulaire.** Relire le PDF final pour les mots « nouveau », « premier », « vérifié numériquement », « période (minimale) », « optimal » sans budget, et « atteint » appliqué aux machines rationnelles.
