# Notes de travail — boucle22

Basef3a075eaf5d0135828d060a193cc001038b660fa ; état initial propre.
Le tour21 était un progrès vérifié, pas un arrêt scientifique. Objectif actif.
Lecture README,STATE,RESEARCH_QUESTION et demande originale effectuée.

Deux lots délégués : Sol6.1Max (minimal_face), ClaudeOpus5.5High via WSL.
Envoi Claude limité à la tâche et aux deux documents explicitement autorisés.
Root construit BR et explore les profils équilibrés non minimaux.

Première extraction des anciennes bornes : KeyError 'energy', car la clé
archivée est 'value'. Corrigé après lecture de l'interface, sans modifier
les archives. Une exploration exacte des251encadrements donne quatre cas
non exclus par N/T et deux seulement par la borne AC au niveau Nmin+2.
Ces deux cas m5T3r2q3/7 ne concernent qu'un profil minimal particulier ;
un autre profil de même norme peut déjà les battre. Ne pas conclure à une
compétition globale avant d'avoir pris le minimum sur tous les profils.

BR est une réduction analytique par convexité conjointe et permutation
interne de blocs. Il ne prouve pas un équilibrage entre modes ni l'optimalité
de la norme minimale. Preuve en cours de revue et antériorité à vérifier.

## Jalon BR,FA,MF

BR et FA ont été relus par Sol6.1Max. La compression est exacte, y compris
les singularités ; borne de degré uniforme en m et algorithme théorique
polynomial en m numérique à T fixé. Aucun moteur QE exécuté. Certificat
BR :6cas,14équilibrages stricts. Compression :6cas,1267cellules,14catégories
au maximum. MF ferme rationnellement un profil m24T12r5, avec dual global
sur24orbites. Cela ne calcule pas le minimum sur tous les profils de ce cas.

Claude a terminé en460,197s avec modèle claude-opus-5-5 confirmé. Sa remarque
J1 sur une composante duale de type est corrigée dans la revue ; BR.6 est
retenu après preuve directe. Les propositions spectrales supplémentaires
restent pistes, sans être élevées au rang de résultats vérifiés.

Explorations conservées : competition_level2 et competition (niveau+6),
avec versions de script. Deux profils minimaux distincts ; le meilleur
trouvé exclut déjà les profils non minimaux examinés par leur borne N/T.
Pas de contre-exemple global et pas d’exhaustivité générale revendiquée.

Échec technique conservé : premier appel shell sans escalade indisponible
(chemin exécutable sandbox absent), puis lecture locale réussie avec le
mécanisme d’autorisation. Aucun refus d’envoi Claude dans cette boucle.
Test de corruption initial « énergie=0 » non rejeté : le premier cas avait
effectivement énergie nulle. Mutation remplacée par999 ; dix tests passent.
Erreur de chemin exploratoire claims/registry.jsonl : le registre réel est
reports/claims.json. Aucune archive préexistante modifiée par ces erreurs.

Commandes de construction et contrôle :

```bash
python3 -B experiments/round22/build_balancing.py OUTPUT_BALANCING
python3 -B certificates/block_balancing.py experiments/round22/balancing.json
python3 -B experiments/round22/build_compression.py OUTPUT_COMPRESSION
python3 -B certificates/category_compression.py experiments/round22/compression.json
PYTHONPATH=src python3 -m unittest discover -s tests -p test_block_compression.py -v
python3 -B -m experiments.round22.reproduce
python3 reproduce.py
```

Les chemins OUTPUT désignent de nouveaux fichiers. Reproduction exacte
incluant le lot MF, comparaison aux octets et huit altérations MF rejetées.
L’inventaire contient les données de recherche numérique mais ne les relance
pas : elles ne sont pas utilisées comme preuve universelle. Sources dans
literature/round22.md. Nouveauté et percée majeure toujours non établies.
