# Revue indépendante : bibliographie et antériorité

Date : 14 octobre 2026. Relecteur : sous-agent Claude Opus 5.5, en lecture seule.

Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire. Il est enregistré ici à l'identique par la session principale.

Documents relus :
- `manuscripts/lab_review/main_v0_1.tex` et sa bibliographie de 21 entrées ;
- `manuscripts/lab_review/supplement_v0_1.tex` : section « Prior art » (l. 676–695) et bibliographie.

Audits comparés : `experiments/lab_scientific_review_20261014/literature/primary_audit_{sol,root}.json`, `primary_audit_sol.md`, `literature/sources.md`, `literature/round8.md`.

## Méthode

- **Métadonnées.** API arXiv pour les 12 identifiants, API Crossref pour tous les titres, test HTTP des 21 URL (toutes `200`).
- **Textes lus.** PDF téléchargés hors dépôt dans le scratchpad de session, texte extrait avec `pypdf`. Passages lus :
  - BEH : pp. 1–4, §5 et §6 ;
  - Lu–Man : déf. 1–4 et lemmes 3–4 ;
  - Aaronson et al. : éq. (12)–(13) et §3.1, éq. (17)–(19) ;
  - Kubjas–Rosen : th. 2.2 et 4.1 ;
  - Zhang–Li–Guo : th. 2 ; Cao et al. : éq. (1)–(2) ;
  - Ginsburg–Spanier : th. 1.3 ; Gale : §3 ; Courtois–Denuit : prop. 3.1 et 4.2 ;
  - Draisma et al. : ex. 7.2 ; OSS : table 1 ; NRS : ex. 1 ;
  - Sagnol : th. 4.3 (repéré seulement) ;
  - Vaudenay : manuel HTML, §§6–7 et date de mise à jour.
- **Antériorité.** Environ 20 recherches ciblées, puis lecture des PDF les plus proches : BFK, Vieira–Budroni, Hoffmann, Spee, Mao, Brierley, Friedland–Gaubert–Han.
- **Limites.** Aucune preuve n'a été vérifiée intégralement. L'extraction PDF peut altérer les formules.

## Tableau des 21 références

| Réf. | Existe | Métadonnées | Soutient l'usage | Notes |
|---|---|---|---|---|
| gale | OK | OK (PJM 7(2) 1957, 1073–1082) | OK | Le §3 traite des matrices 0/1 à marges prescrites ; l'usage en est une instance Gale–Ryser. |
| courtois | OK | OK (JMI 2(2) 2008, 197–214) | OK | Prop. 4.2 : l'extrémum se concentre sur les deux points adjacents à la moyenne. |
| lu | OK | ≈ | ≈ | Manque la version publiée : LAA 509 (2016) 206–227. Hypergraphes simples, normalisation globale ; adaptation faite seulement pour `T=3`. |
| bsh | OK | OK | ≈ | Préprint du 20 juillet 2026 [math.CO], non publié. La réalisation y concerne des graphes simples. |
| cao | OK | **✗** | OK | Lire « Z. Wang » (Zhen Wang), non « S. Wang ». Manque SIMAX 44(2) (2023) 919–944. |
| sagnol | OK | OK | OK (repéré) | Th. 4.3 localisé. |
| gpw | OK | OK | non relu | — |
| nrs | OK | OK | OK | Ex. 1 : degré six. |
| nr | OK | OK | non relu | — |
| ed | OK | OK | OK | Ex. 7.2 : ED-degré 6. |
| oss | OK | OK | OK | Table 1 présente. |
| zheng | OK | OK | non relu | La non-vérification de Kunert–Martin est signalée honnêtement. |
| rounding | OK | OK | non relu | — |
| harman | OK | OK (34(6), art. 211) | non relu | — |
| ginsburg | OK | OK | OK | Th. 1.3 confirmé. |
| maurer | OK | OK | OK (comparaison) | Envisager Jetchev–Özen–Stam (ASIACRYPT 2012). |
| vaudenay | OK | OK (mise à jour du 15 juillet 2002) | OK | Norme `‖·‖_a` au §6 ; avantage adaptatif au §7, th. 2. |
| kubjas | OK | ≈ | **sous-attribué** | Manque J. Algebraic Stat. 8(1) (2017). Le th. 4.1 donne la prop. « Uniform bit » pour tout `T`. |
| glasser | OK | ≈ | OK | Manque NeurIPS 32 (2019). |
| aaronson | OK | ≈ | OK pour `T=2` seulement | Manque NJP 15 (2013) 093022. |
| zhang | OK | ≈ | OK | Manque LAA 594 (2020) 71–80 ; URL sans numéro de version. |

Le supplément ne cite pas six entrées de sa bibliographie : maurer, vaudenay, kubjas, glasser, aaronson, zhang.

## 1. Citations porteuses

### 1.1 Lu–Man

- **Confirmé.** La construction `b(v,e)` du supplément reprend la preuve du lemme 3 de Lu–Man, et la conversion `ρ = 2!Λ` est cohérente.
- **Portée en `T`.** Le texte principal invoque Lu–Man pour tout `T`, mais la normalisation n'est détaillée que pour `T=3`.
- **Référence plus directe.** Friedland–Gaubert–Han, LAA 438 (2013) 738–749, th. 1.1 (arXiv:0905.1626) : forme multilinéaire non négative sur des sphères `ℓ_{p_j}` avec `p_j ≥ d`, et maximiseur positif unique sous connexité. Avec `p_j = T`, c'est exactement `‖A‖_T`. À citer.

### 1.2 Ben-Shimon–Eisner–Hoory

L'existence est confirmée (soumis le 20 juillet 2026, auteurs exacts, th. 1.4–1.7 et 5.1). Trois réserves sur la phrase « relaxation and its integer realization are covered » :

1. **Objets réalisés.** Leur th. 1.6 porte sur des matrices 0/1 sans boucles, c'est-à-dire des graphes simples. Les conditions de capacité (iii) et (iv) n'ont pas lieu d'être pour des matrices `A ∈ ℕ^{m×m}`.
2. **Cas biparti.** La borne inférieure se transfère via `B=[[0,A],[Aᵀ,0]]`. L'égalité demande de choisir un minimiseur biparti, ce qui est facile mais non énoncé par BEH.
3. **Critères.** Un contrôle ponctuel (`m=3, r=1, q=2, T=2`) concorde : les deux critères refusent l'atteinte.

Le renvoi à la « symmetric block representation described in the supplement » ne pointe vers rien : la construction n'existe que dans `literature/round8.md`.

### 1.3 Aaronson et al.

`C_TD = √(1+R_max) − 1`, ce qui donne `√2−1` pour l'état classique parfaitement corrélé. Cela couvre seulement `T=2`. Citer aussi G22 (thèse de Ganardi), repérée par l'audit local.

### 1.4 Kubjas–Rosen

Le th. 4.1 dit que la région diagonale des lois produits est `{Σ a_i^{1/T} ≤ 1}`. On en tire `a_1 = 1/2` et `a_2 = (1−2^{−1/T})^T`, d'où une erreur `½ − (1−2^{−1/T})^T` : c'est exactement la prop. `prop:bit`, pour tout `T`.

### 1.5 Maurer et Vaudenay

L'usage comparatif est correct. Aucun des deux textes ne fixe un budget d'états pour le simulateur.

## 2. Audits locaux

- **Honnêteté.** Les points d'accès difficiles sont tous consignés :
  - 1808.08590v1 : « Cache miss », avec repli sur la version non versionnée ;
  - rapport ENS de Vaudenay : inaccessible ;
  - Kiefer, Giovagnoli–Wynn, Kunert–Martin : marqués inaccessibles ;
  - Hellman, Cover, Witsenhausen, Kuhn : marqués non audités.

  `priority_established` vaut `false`, et aucun contenu n'est attribué à une source inaccessible.
- **Lacune.** Aucune mention, dans les audits, de la littérature des corrélations temporelles à mémoire bornée.

## Antériorité possiblement manquante

Aucun texte trouvé n'anticipe les résultats centraux : `1−M^{−T}`, `λ_q` et le critère pour `T≥3`, la limite en `q^{-3}` vers une énergie laplacienne, le degré six. Les travaux suivants sont proches et absents de la bibliographie.

**A. Corrélations temporelles et coût mémoire (à citer)**

1. **Budroni–Fagundes–Kleinmann**, NJP 21 (2019) 093018, arXiv:1902.06517. La fig. 1 et le §II distinguent :
   - (a) l'absence d'horloge (coût mémoire) ;
   - (b) une horloge externe, équivalente au coût de communication ;
   - (c) l'aléa initial autorisé, face à l'aléa en cours de séquence interdit.

   Ce sont les distinctions de contrat de l'article. Le texte ne donne en revanche ni minimax en VT ni label adversarial.
2. **Kleinmann et al.**, NJP 13 (2011) 113011, arXiv:1007.3650.
3. **Vieira–Budroni**, Quantum 6 (2022) 623, arXiv:2104.02467. Recouvrement : probabilité maximale d'une séquence avec `d < DC` états, borne `1/e` conjecturée. Différence : automate indépendant du temps, sans label.
4. **Corrélations à dimension bornée**, sans VT minimax :
   - Hoffmann et al., NJP 20 (2018) 102001 ;
   - Spee et al., NJP 22 (2020) 103037 ;
   - Mao et al., PRA 105 (2022) L020201.
5. **Brierley et al.**, PRL 115 (2015) 120404, arXiv:1501.03505 : régime avec horloge, système de dimension `d` passé entre parties ordonnées.
6. **Voisins plus éloignés** :
   - Bergou–Feldman–Hillery, PRL 111 (2013) 100501 (discrimination séquentielle) ;
   - Mohan–Tavakoli–Brunner, NJP 21 (2019) 083034 (QRAC séquentiels).

**B. Norme multilinéaire `ℓ_T`**

7. **Friedland–Gaubert–Han**, LAA 438 (2013) 738–749 : à citer (voir §1.1).
8. **Compléments** : Nikiforov, LAA 457 (2014) 455–535 ; Gautier–Tudisco–Hein, arXiv:1801.05034 (référence de revue non vérifiée).
9. **Contexte du cas `T=2`** : Cioabă–Gupta–Marques, Spec. Matrices 12 (2024).

**C. Voisins lointains**

10. Hellman–Cover, Ann. Math. Statist. 41 (1970) 765–782, et « On memory saved by randomization » (1971). Seul le résumé a été lu.
11. Jetchev–Özen–Stam, ASIACRYPT 2012.
12. Domaines tangents, sans recouvrement : Kiefer (ICALP 2018) sur la VT entre HMM, Bacci et al. (ICALP 2017) sur la minimisation approchée de chaînes de Markov, et les memory-tight reductions (CRYPTO 2017).

## Recommandations, par ordre de priorité

1. Ajouter le groupe A dans « Methods, scope, and prior art » et dans le §« Prior art » du supplément. Y dire que le cadre (machine à `m` états, horloge externe, aléa initial) est déjà formulé par BFK 2019, et restreindre la nouveauté candidate au contrat VT minimax à label adversarial, à la réduction tensorielle et aux résultats entiers et asymptotiques.
2. Attribuer `prop:bit` à Kubjas–Rosen th. 4.1, et citer G22 pour `√2−1`.
3. Nuancer la phrase sur BEH et ajouter réellement au supplément la construction en blocs.
4. Ajouter Friedland–Gaubert–Han, et écrire la normalisation pour `T` quelconque.
5. Corriger « Z. Wang », ajouter les six versions publiées, versionner l'URL de zhang.

Fichiers de travail (PDF et textes extraits) : dans le scratchpad de session, hors dépôt.
