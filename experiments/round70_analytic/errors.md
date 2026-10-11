# Échecs, corrections et garde-fous70

1. Une exclusion de114+/115+ par CP et marges seules est fausse : les deux
   familles symboliques infinies de arithmetic_families.md ont toutes leurs
   populations et leurs quatorze masses positives. Leur absence dans un
   petit balayage ne pouvait pas établir une impossibilité générale.
2. La borne2r≤(2k+1)l implique r≤3l/2 seulement pour k=1. Pour k≥2,
   elle est redondante avec r<2l. Cette distinction a été clarifiée avec
   root avant rédaction finale ; aucune borne3l/2 commune n'est utilisée.
3. La positivité brute de Q114− sur la relaxation est réfutée par deux
   rationnels avec a<1, conservés dans quotient_reduction.json. Aucun
   coefficient Bernstein négatif seul n'est présenté comme contre-exemple ;
   les valeurs exactes du polynôme sont négatives.
4. Les filtres gcd ne remplacent pas les deux congruences CP complètes.
   Le checker vérifie celles-ci pour chaque famille et chaque témoin.
5. Les développements q→0 de asymptotic.json réutilisent le modèle68 gelé.
   Leurs limites ne sont pas des équations à q>0. En particulier t−T0=O(q)
   ne prouve pas t=T0 ni une contradiction avec la paire dure unique.
6. NR70 prouve le signe de ∂tN_h sans aucune hypothèse d'inversibilité deM.
   Cela autorise uniquement la division par ce scalaire de signe prouvé ;
   ni R ni un autre polynôme de signe indécidé n'est divisé arbitrairement.

Les diagnostics et recherches de root et du constructeur sont séparés de
ce dossier. Aucun nouveau scan CP ou flottant n'a été lancé par cet agent.
La régression25414triples du checker est explicitement une validation
finie d'implémentation, distincte de la preuve analytique des intervalles.
