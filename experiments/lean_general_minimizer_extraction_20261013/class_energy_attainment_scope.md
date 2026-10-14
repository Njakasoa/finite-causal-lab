# Atteinte du minimum énergétique par classe

Source finale compilée : `GeneralTensorGHClassEnergyAttainment.lean`, SHA350b85963cd5eaf68037d500aaabae41df27573fabd461728c996cbac671a7ea. Les trois tentatives sont archivées ; la dernière a rc0, journal vide et source inchangée. Deux essais antérieurs comportaient seulement des avis de style, conservés. Le sous-agent a ensuite subi une déconnexion de flux en rédigeant cette note, après compilation ; aucune preuve n'a été perdue, relancée ou changée pour cette raison. Root a relu le fichier et complète la note.

L'ensemble fini `Good` contient uniquement les couples possédant une vraie graine et au moins un B faisable. Chaque fibre non vide est compacte et l'énergie EReal semi-continue, donc admet un B minimisant. Le minimum sur les couples `Good` est atteint par finitude ; l'égalité avec le double infimum se prouve par les deux inégalités. Les fibres vides contribuent +∞ et ne reçoivent aucun témoin fictif.

La première API exige seulement un couple graine/B faisable et peut rendre +∞. La seconde reçoit un véritable B dont l'énergie est ≤L réel, puis donne un minimum atteint entre0 etL. Dans le terminal global, ce candidat fini est construit par extraction depuis de vrais minimiseurs sur q=s+Pn pour chaque P>0,s<P. Aucune connexité, positivité stricte, inversibilité ou limite entière complète n'est ajoutée.
