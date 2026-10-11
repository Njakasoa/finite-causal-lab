# Diagnostic63 — échecs conservés

Les premières constantes de séparation sur les simplexes de profils ne
ferment que5/6simplexes pour78,s+ et0/8pour78,s−. Le seul simplexe
positif non séparé reste ouvert après test des dix bissections d'arête
simples. Les bornes incompatibles de chaque tentative sont archivées.
L'échec d'une base de Bernstein ou d'une combinaison constante ne prouve
aucun zéro commun des gradients, ni existence d'un optimum admissible.

Les comptes `positive`/`zero` du premier probe.py portent sur les
coefficients stockés, avec zéros implicites omis ; `zero:0` ne veut donc
pas dire que le polynôme soit strict à toutes les frontières. Le second
programme audite explicitement les31faces de chaque simplexe. Pour les
cinq régions séparées, les seules faces nulles ont p=q=0 et sont exclues
du problème physique. Aucune couverture complète n'est annoncée.

Le premier appel de subdivide.py a écrit subdivision.json puis a échoué
uniquement à l'affichage du résumé console : TypeError, Object of type
Fraction is not JSON serializable. L'option default=str a été ajoutée
à cet affichage. La sortie scientifique précédemment sauvegardée est
conservée ; son résultat reste incomplet, sans exclusion générale.

La première formulation orale de la nouvelle borne ST écrivait le signe
incorrect 1=2u+fΔR en définissant ΔR=R1−R0. La confrontation avec CO.1
a corrigé cette ligne avant gel : 2u=1+fΔR, soit 1=2u−fΔR. La borne
u≥1/2−cX/(3l), puis b≥(p+q)/(3q), reste correcte et identique.

La combinaison Ga−b²Gb, après la borne ST renforcée, ne possède pas de
certificat coefficientiel positif sur8/8simplexes du signe négatif et
1/6du signe positif. Ce diagnostic ne réfute pas la positivité ponctuelle.

Les vingt bissections d'arêtes de profil de subdivide_strong.py laissent
deux cellules non séparées. Le découpage du seul contraste t laisse cinq
intervalles non résolus ; son ancien contrôle de faces ne traite pas les
extrémités supérieures intérieures du découpage et ne certifie donc pas
ses feuilles séparées sur leurs frontières. Aucun théorème ne l'utilise.
rectangles.py corrige cette distinction en contrôlant explicitement tous
les bouts admissibles en a et t ; il conserve cinq rectangles non résolus.

Ces échecs sont dépassés par une réduction arithmétique : r=3 est impossible
pour78− dans une classe CP. Sur q≤1/4, Ga−(3b/5)Gb possède un certificat
strict sur les17simplexes complets, sans aucun découpage des contrastes.
