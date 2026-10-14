# Nécessité et spécialisations arithmétiques de GH.5

13 octobre 2026. Source finale `GeneralTensorGHIntegerArithmetic.lean`,
SHA-256 `6670499067479db481052e23dd7e26505ac5e71db904766f3034721825114e55`.
Essai final `binary_arithmetic_attempt_1791893450285245420` : rc0,
journal vide, 7,743 s, source inchangée. Tous les essais précédents,
y compris les échecs et avertissements transitoires, sont archivés avec
source, journal et paramètres exacts. Deux interruptions du flux du
sous-agent sont des erreurs de service ; les états terminaux des essais
et l'absence de processus Lean actif ont été vérifiés avant reprise par
l'assembleur, sans recommencer les preuves existantes.

Sous m,T>=2, q>=1, 0<r<m, le cast d'un tenseur naturel atteignant le vrai
minimum relaxé satisfait les deux divisibilités Tr|ka et T(m-r)|(T-k)a.
La classification G031 fournit les groupes hauts et le profil, sans
les supposer. Les marges de la couche k sont les casts de sommes
naturelles ; un état haut et un état bas existent, et les dénominateurs
sont strictement positifs. Le wrapper sur `integerDomain` n'ajoute
aucune balance ni support initial.

Les divisibilités de la couche supérieure, Tr|(k+1)b et
T(m-r)|(T-k-1)b, découlent des deux premières et des identités exactes de
masse et d'incidence. Pour m=2,r=1, le critère complet équivaut à
T|n*k*(k+1). L'identité sans soustraction
T*k*(q+1)+k*a=n*k*(k+1) relie les deux formes ; le degré bas est
redondant avec le degré haut puisque k*a+(T-k)*a=T*a. La spécialisation
utilise le vrai k fini et ne requiert aucun seuil asymptotique.

Les cas b=0, k=0 et k=T-1 sont admis. Ces théorèmes sont purement
tensoriels ; aucune valeur opérationnelle ou nouveauté n'est déduite.
