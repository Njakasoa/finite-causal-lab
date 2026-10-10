# L’intégralité de Tf est automatique dans la classe IG

Boucle27, 10 octobre2026. Preuve analytique AF, dérivée par root et
contre-vérifiée par Sol6.1Max. Aucun test fini n’est une prémisse, aucune
nouveauté historique ni formalisation compilée revendiquées.

Contrat inchangé : UN encodeur et UN transducteur pour toutes préparations
et politiques adaptatives, label initial seulement, action avant observation,
m états persistants, horloge externe, aucune graine persistante extérieure.
Fixer m,T≥2,0<r<m et une classe CP de q, puis q tend vers l’infini.
Toutes les quantités ci-dessous sont celles d’IG, pas des fractions libres.

**AF.** Si fL={dL*}=fH={dH*}=f, alors Tf est entier. Par conséquent,
pour TOUS les paramètres IG, la borne de norme est atteinte exactement si

    fL=fH,     et alors C_s=c_IG² f(1−f)/2.             (AF.1)

La suffisance sous h>0 repose sur EF ; le régime h=0 repose sur CG. Ce
lemme ne remplace pas ces constructions de couplages ni leur récupération.

Preuve arithmétique. Poser g=gcd(m,r), M=m/g,R=r/g,L=M−R,
k=floor(TR/M), H=TR−kM, A=(M−H)q+R(k+1−T). Alors a=gA et

    dH*=kA/(TR),    dL*=(T−k)A/(TL),
    dL*−dH*=HA/(TLR).                                (AF.2)

Si les fractions coïncident, la dernière expression est entière. Donc
R divise HA. Or H≡−kM modR et gcd(M,R)=1, d’où R divise kA. Ainsi
TdH*=kA/R est entier, donc Tf entier. Cela vaut aussi lorsque H=0.
En outre M dH*=A−L(dL*−dH*) est entier : le dénominateur réduit de f
divise gcd(M,T), où M est la taille réduite, et pas seulement m.

Pour h>0, SE donne la nécessité fL=fH et EF donne la suffisance grâce à
l’intégralité automatique. Si h=0, AF.2 donne dL*=dH* ; CG atteint la
borne pour toutes les classes. Si f=0, le profil nul réalise l’égalité.
Dans tous les cas contraires l’inégalité est stricte, par atteinte IG.
En particulier, toute constante globale irrationnelle exige fL≠fH.
Cette implication manquait de preuve dans l’ancienne réponse Claude25 :
la conclusion devient justifiée par AF+EF, pas rétroactivement par SE seul.

Le test de classe se ramène à la congruence entière explicite

    H(M−H) q ≡ −HR(k+1−T)  (mod TLR).                 (AF.3)

Elle est nécessaire et suffisante à AF.1, y compris H=0 où elle est
identiquement vraie. Poser d=gcd(H(M−H),TLR). Il existe des solutions si
et seulement si d divise HR(k+1−T). Lorsqu’elles existent, elles forment
une progression modulo TLR/d, obtenue par inversion après division par d.
Si ce module vaut1, toutes les classes conviennent. Cette période de
l’ensemble d’égalité n’est pas annoncée comme la période minimale des
autres constantes IG.

Le filtre exact m≤48,T≤16 trouve1368classes à fractions égales non nulles,
toutes avec Tf entier. Cette découverte bornée a motivé la preuve AF.2,
mais ne justifie aucune extension à des fractions abstraites étrangères
aux degrés IG. Paramètres et script sont conservés dans round27.
