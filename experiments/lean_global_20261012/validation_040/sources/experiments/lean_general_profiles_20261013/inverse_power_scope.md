# Déficits tensoriels : portée compilée

`GeneralTensorInversePowerBounds.lean` démontre algébriquement, pour un entier T quelconque, q>0, q≤λ≤M, C≥0 et M−λ≤C/q³ :

```text
0 ≤ 1−(λ/M)^T ≤ T C/q^4,
0 ≤ λ^(−T)−M^(−T) ≤ T C/q^(T+4).
```

La preuve utilise une récurrence exacte de Bernoulli sur [0,1] et des comparaisons de quotients positifs. Aucun reste asymptotique, Taylor ou solveur n’est utilisé.

Le wrapper `finite_gh_eventual_tensor_inverse_power_deficits` construit K≥0 et Q≥1 depuis le majorant entier G033 ; les deux bornes valent pour les vrais minima λ et M, pour tous q≥Q à format m,T≥2 et 0<r<m fixé. La positivité et l’ordre des minima sont dérivés des résultats compilés, pas ajoutés comme prémisses du wrapper.

Ces objets sont les inverse-puissances des minima tensoriels. **Leur identification au succès minimax du transducteur causal général reste à formaliser.** Aucun encodeur, testeur, graine persistante, protocole rationnel ni atteinte opérationnelle ne sont construits par ce module. Le coefficient principal IG par classe et l’expansion au second ordre de M restent également ouverts.

Compilation finale : `inverse_power_attempt_1791906053542710175_DegreeSix_GeneralTensorInversePowerBounds`, retour0,3.422s,timeout540s,threads2, source inchangée. SHA source/snapshot `a9a0906bb68d03e700534be883b594f48b8ad737f169d46251647ad6984abe05` ; journal vide SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Les erreurs de développement et les avertissements corrigés restent archivés.
