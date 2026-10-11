# Échecs et corrections conservés

- `probe_closed.py --label Ga --ST` emploie la borne plus faible
  b≥1−[(2q−p)/(3q)](1+a). Les coefficients sont non négatifs pour218±
  et219−, mais six des29simplexes de219+ ont au total278coefficients
  négatifs. `Ga_ST_diagnostic.json` conserve ce diagnostic de56,001s.
  Un coefficient Bernstein négatif n'est pas un contre-exemple au signe du
  polynôme. Aucun théorème n'a été déduit de ce diagnostic.
- La borne améliorée utilise l'étendue exacte X des compagnons durs, au lieu
  de la majoration X+z. Un échange avec root avait repris le mauvais signe
  `1=2u+fΔR`. CO.1 donne `2u=1+fΔR`, avec ΔR=R1−R0 ; le signe a été
  corrigé avant tout gel. Une première rédaction locale de ST63 avait aussi
  écrit f=c/(3l) au lieu de2c/(3l), corrigé immédiatement par les marges
  normalisées2 et1. Les polynômes et diagnostics employaient déjà la borne
  correcte b≥(p+q)/(3q), et n'ont pas changé.
- Une commande exploratoire destinée à afficher les masses avait une
  parenthèse surnuméraire : `SyntaxError`. Réexécutée correctement en
  heredoc ; aucun fichier scientifique n'en dépendait.
- La première exécution du vérificateur final avait passé les83simplexes,
  leurs reconstructions inverses et les2573faces, puis échoué au test de
  mutation `missing simplex` : `.pop()` appliqué à un tuple. La mutation est
  maintenant construite par tranche de tuple ; le rejeu complet passe avec
  les quatre mutations rejetées. La première exécution n'avait pas écrit de
  `verification.json` et n'a pas été présentée comme un PASS final.

Les fichiers de découverte ne sont pas réécrits comme certificats finaux.
Aucun balayage fini nouveau ou calcul flottant n'est utilisé au round63.
