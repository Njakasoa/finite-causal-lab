# Corrections et limites conservées

- Un message initial annonçait7K≥6L+4s sans préciser l'arrondi entier.
  L'identité linéaire exacte est7K≥6L+2s. En arrondissant U auparavant,
  on obtient7K≥6L+4 pour s+ et7K≥6L−1 pour s− ; la borne4s est donc
  une minoration valable mais n'est pas l'identité. Les notes finales
  utilisent2s. La classification diagonale reste identique.
- La famille diagonale114− n'est pas exclue par ses marges. Le témoin
  symbolique à quatorze masses strictement positives est conservé.
  L'autre agent examine séparément sa stationnarité ; aucun résultat de
  cette recherche n'est importé dans le checker marginal.
- Une lecture exploratoire de experiments/round68/domain.py a échoué :
  ce fichier n'existe pas. La géométrie historique pertinente se trouve
  dans experiments/round66_line/domain.py. Aucun fichier historique modifié.
  Une recherche d'importations a aussi mentionné un ancien chemin supposé
  experiments/round63_gradient/domain.py, inexistant ; elle n'a produit
  aucun résultat scientifique et n'a pas été utilisée.
- Une première inspection des polynômes radial/angular sur q=p etρ=1−α
  n'a fourni aucune conclusion ni aucun certificat ; elle est abandonnée
  pour éviter de dupliquer le travail symbolique de l'agent constructeur.
- La comparaison ΔAH,soft≥ΔSH,soft est une piste, pas une conséquence
  annoncée. Le diagnostic borné compagnon trouve un adversaire exact114−,
  conservé intégralement. Aucun adversaire sur114+ ou115+ n'est trouvé
  dans ce petit diagnostic ; cette absence ne prouve rien d'universel.
- Le premier témoin simplifié utilisait a=1/2,t=101/100. Il viole la borne
  CO t≤[2aS+2q−p]/(3q), qui vaut1 pour ce profil et a=1/2. Il n'est
  pas utilisé comme témoin respectant cette borne. Le certificat final
  remplace a par3/5 : la borne devient143/120 et la comparaison échoue
  encore. Les équations CO restent incompatibles : aucun candidat
  énergétique ou contre-exemple H0∪H1 n'est annoncé.
