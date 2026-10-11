# P01H49 : p01/A<B haut, deux signes

Preuve : proofs/p01_high_obstruction.md.

- `python3 -B experiments/round49_p01_high/check.py` : contrôle indépendant
  des17cartes,742140coefficients,527faces,36identités,17évaluations et dixmutations.
- `python3 -B experiments/round49_p01_high/check_domains.py` : géométrie des
  domaines s±, contraintes, sommets, chaînes orientées et quatremutations.
- `python3 -B experiments/round49_p01_high/audit_margins.py` :24identités
  supplémentaires des masses douces et directions dures, depuis les comptes.

Le certificat a été écrit lors du premier contrôle indépendant complet avec
`--write-certificate`, après comparaison de chaque carte aux constructeurs
root distincts dansround49_p01. La vérification normale reconstruit et compare
le certificat sauvegardé. Le premier essai a rejeté une assertion de degré
incorrecte pour Q001 ; source et explication conservées dansfailures/.

Choix exacts : Cν seul surs−[0,3,4,5,10], plus3/2Q11 surs−[1,2,6,11,12],
plus4Q001 surs−[7,8,9], plus10Q001 surs+[0,1,2,3]. Aucune division parD
ouNX, aucun signe deNX supposé. Chaque expériencePython est bornée sous600s.
