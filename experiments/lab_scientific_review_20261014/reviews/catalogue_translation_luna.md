# Revue de fidélité de la traduction anglaise — Luna Max

**Avis : PASS avec périmètre limité.** Je n’ai pas repéré d’erreur matérielle de traduction ou de statut dans les notices FCL-001–160 ni dans le principal anglais `main_english001.tex` comparé au principal français 006. Cet avis porte sur la fidélité des textes et des portées annoncées; il ne constitue ni une nouvelle preuve mathématique ni un nouveau contrôle Lean.

Le registre de référence est `registry_before.json` (SHA-256 `ef26b550e1212695c62cd77cb421354a50e2257c7fd98e146ec7d18399190320`); le catalogue courant est `catalogue.json` (SHA-256 `bb5b9a1e1a39afcbf08007c7f605865641a41854e534e721bcb1da9e688f773b`). Le catalogue comprend 262 affirmations historiques en 10 familles, dont FCL-003 et FCL-007 sont explicitement réfutées. Il contient 46 jalons de formalisation cumulés; le supplément source cite 219 identifiants Lean, issus du jalon G044 qui compile 489 modules et audite 3 144 déclarations publiques. Ces nombres ne signifient pas que les 262 affirmations sont toutes des théorèmes compilés. L’archive v0.19 conserve 18 environnements d’énoncé et 17 environnements de preuve.

J’ai comparé les 160 notices anglaises aux énoncés/hypothèses du registre et aux statuts actuels. Les décisions éditoriales les plus importantes sont fidèles : FCL-062 sépare le critère entier G032 du pont opérationnel G041 et ne confond pas la construction cyclique historique avec la construction Lean; FCL-071 garde les constantes EC.1 historiques distinctes des constantes G033; FCL-073 et FCL-075 reflètent la fermeture du contrat G034–G044 sans prétendre avoir identifié les témoins, périodes ou listes historiques exacts. Les constantes de FCL-076–080 restent analytiques ou certifiées sur des domaines finis. Dans les notices 081–160, les cas à profil fixé, les certificats finis et les résultats asymptotiques sont également délimités; les portées Lean partielles de FCL-083, FCL-135 et FCL-140 ne sont pas généralisées.

Pour le principal anglais, j’ai vérifié la correspondance des formules et hypothèses dans le cadre causal, les trois contrats, la capacité, la norme relaxée et son critère d’atteinte entière, les classes CP/IG, le régime de degré six à trois tours, les exemples et leurs légendes. Le degré six à horizon fixé reste distinct de la question ouverte à tous les horizons. Les légendes conservent notamment la confidentialité de $S_t$ et la projection publique $Y_t$, la condition « préparation ponctuelle et politique déterministe » pour l’exemple de TV égal à $3/4$, et le caractère analytique non-Lean du dimensionnement mémoire $n=12$. Les deux principaux ont les mêmes 12 sections, 10 théorèmes, 6 propositions, 16 preuves, 4 figures, 51 labels et 21 clés bibliographiques; les références internes et citations résolvent, et les champs auteur sont vides.

Les empreintes des fichiers anglais examinés sont :

- `catalogue_english_001_020.json` — `cedcf81f46d7eabbb2c6c8676099a97d0ba776f4e94e8332ce9d04c8b2db5516` (20 notices, FCL-001–FCL-020)
- `catalogue_english_021_040.json` — `a1ef5d08ed54ad26b9abf213cc637a275814ae3ca11434d3301570298d30059d` (20 notices, FCL-021–FCL-040)
- `catalogue_english_041_060.json` — `eeab95367ca63fc192567e05e9f8e38f0b96ce004fea2b5543cc9020c032efdd` (20 notices, FCL-041–FCL-060)
- `catalogue_english_061_080.json` — `81483cd66a7353f835943c7d5b3c05d698dd5568e8cda6daccac407c852e7ffe` (20 notices, FCL-061–FCL-080)
- `catalogue_english_081_160.json` — `547b201a53226472d20d92e2594612e9207259d5655d35ec66ff7038602d9df6` (80 notices, FCL-081–FCL-160)
- `main_english001.tex` — `ace010e06ad9241e545c5116c31c91ad593b6b9eb9b62664a708eefe0e1eecd8`
- principal français 006 — `9eed92d4fc96437eb2fa31ec0b7976d622090b52959d1fe39cabb8982abb32e4`

Le périmètre reste incomplet : les notices FCL-161–262, le supplément anglais final et le PDF compilé n’ont pas été audités ici. La revue visuelle doit donc attendre la source anglaise figée et son PDF. Aucun texte de source ni résultat scientifique n’a été modifié pour cet audit. Les données structurées, empreintes et contrôles sont dans [catalogue_translation_luna.json](catalogue_translation_luna.json).
