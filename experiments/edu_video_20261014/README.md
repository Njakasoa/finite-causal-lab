# Vidéo pédagogique en motion design — « Imiter un secret avec une mémoire limitée »

Date : 14 octobre 2026. Vidéo sans voix off, avec des textes en français. Elle explique l'article `manuscripts/lab_review/main_v0_2.tex` à un public de niveau licence.

## Fichiers

| Fichier | Contenu |
|---|---|
| `render/memoire_finie_simulation_causale_v1.mp4` | vidéo finale : H.264, 1920×1080, 30 i/s, 3 min 16, sans piste audio |
| `render/poster.png` | image d'affiche (t = 4 s) |
| `render/SHA256SUMS.txt` | empreintes |
| `edu_video.py` | générateur unique : PIL pour le dessin (suréchantillonnage ×2), ffmpeg pour l'encodage |
| `storyboard/` | une image clé par scène et une planche contact |
| `qa/` | planche extraite du MP4 (une image toutes les 7 s) et contrôle de la scène 6 |

## Reproduction

```
python3 -B edu_video.py storyboard storyboard
python3 -B edu_video.py render render/memoire_finie_simulation_causale_v1.mp4 --workers 4
```

Le rendu prend environ 3 min avec 4 processus et fonctionne entièrement en local.
- Polices : Ubuntu (licence Ubuntu Font) et DejaVu Sans.
- Aucun service externe ni aucun modèle génératif n'est utilisé.

## Déroulé (196 s)

| # | Scène | Durée |
|---|---|---|
| 0 | Titre | 6 s |
| 1 | Le secret | 20 s |
| 2 | Le défi | 20 s |
| 3 | Le jeu | 20 s |
| 4 | L'idée clé | 28 s |
| 5 | Quand ça tombe juste | 26 s |
| 6 | Ce que dit la théorie | 26 s |
| 7 | À quoi ça sert | 22 s |
| 8 | Comment on sait | 20 s |
| 9 | À retenir | 8 s |

## Provenance des chiffres affichés

| Écran | Valeur | Source |
|---|---|---|
| 4 | mots 110, 101, 011 ; groupes par tour ; ½ × ½ × 1 = 1/4 ; erreur 3/4 | article §9.1 et figure 3 ; contrôle exact `experiments/lab_scientific_review_20261014/examples/certificate.json` |
| 4 | ε = 1 − M^(−T) | article, th. « Robust identity » [A, L] |
| 5 | n=6, m=3 : succès (1/2)^T | article §4, cas divisible (M = q) |
| 5 | n=9 : 3∣3 et 3∣6, M=λ ; n=11 : 3∤4 et 3∤8, M>λ | article §9.2, th. « Exact integer attainment » [A, L] |
| 5 | λ ≈ 5,5254 < M ≈ 5,5256 (n=11) | encadrement numérique certifié : `experiments/independent_review_opus_20261014/numerics/` (contrôle 12c) ; indice flottant, pas une preuve |
| 6 | écart en C/q³ | th. « Eventual structure » ; la courbe est marquée « schéma », ce n'est pas un tracé de données |
| 6 | C = (2025/524288)·E*, E* ≈ 3,008137596…, degré 6 | article, th. « Reference class of degree six » ; supplément, annexe A |
| 7 | 12 étiquettes, 3 tours : 9 tiroirs → 1/3, 10 → 1/2, mémoire figée → 1/8 | article §9.3 et figure 4 |
| 8 | 3 144 énoncés vérifiés, 262 affirmations | certificat G044 et catalogue ; revue indépendante du 14 octobre 2026 |

## Limites

- Ce sont des simplifications pédagogiques :
  - le « testeur » et les « tiroirs » sont des images ;
  - l'erreur ε est présentée qualitativement (variation totale) ;
  - la scène 6 ne montre qu'un schéma de décroissance.
- La vidéo affirme seulement ce que l'article affirme, et précise que la nouveauté reste à établir.
- Aucun envoi à un service externe pour la fabrication. Le fichier est public depuis le 14 octobre 2026 dans https://github.com/Njakasoa/finite-causal-lab. La mention « travail non publié » de la vidéo signifie : non publié dans une revue.
