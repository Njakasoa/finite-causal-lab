# Session — PDF du manuscrit D6 sous WSL, 12 octobre 2026

Demande: «utiliser wsl pour générer le pdf». Base locale propre: b1198d356bb316feb3ea548828aaeedce109f22b. Instructions et trois fichiers d’entrée lus. Aucun nouveau goal applicatif ni sous-agent.

## Compilation effectuée

La distribution WSL2 ne contenait aucun TeX exécutable. Une version portable officielle de Tectonic0.17.0, Linux x86_64 musl, est téléchargée dans /tmp/finite-causal-tex-wsl. Son SHA-256 correspond exactement au digest de la publication GitHub. URL, version et empreintes de l’archive et du binaire sont dans toolchain.json. Aucun paquet système installé, aucune licence du dépôt modifiée. Le manuscrit n’est jamais transmis à un service de compilation.

Le cache et la configuration TeX utilisent /tmp/finite-causal-tex-cache et /tmp/finite-causal-tex-config. Premier lancement255,094s: téléchargement des ressources TeX puis compilation réussie. Deuxième et troisième compilations entièrement hors ligne,1,134s et1,066s. Toutes les compilations sont bornées à540secondes; une seule active à la fois, exécution shell désactivée par --untrusted. Les arguments exacts figurent dans attempt1.json, attempt2.json et attempt3.json.

Les trois sorties et journaux sont conservés. La première révélait un débordement de matrice, un accent non représentable et des défauts de composition. Deux corrections de présentation ont ajusté l’espacement, les possibilités de césure, l’alignement du tableau de provenance et la commande d’accent Horobeţ. Le contrôle par inversion exacte de ces changements retrouve intégralement source_before.tex, dont l’empreinte est celle du manuscrit0.2 validé. Aucun contenu mathématique ni affirmation modifiés; les replays scientifiques inchangés n’ont pas été répétés.

## Livrable et contrôle

manuscripts/degree_six/main.pdf:20pages,186363octets. Le parseur PDF vérifie des pages lisibles non vides, le titre, la bibliographie, l’absence de références «??», de caractères de remplacement et de texte hors page. Le journal final ne signale ni commande indéfinie, ni référence non résolue, ni caractère absent. Un aperçu global et une inspection lisible du titre, du faisceau et de la bibliographie confirment leur rendu.

Avertissements non bloquants conservés dans le journal: une ligne de texte dépasse de3,97133points sa largeur de composition, sans sortir de la page, et trois lignes bibliographiques sont peu remplies. Le PDF est lisible. Le résultat et les SHA-256 sont dans pdf_verification.json.

L’ouverture du PDF dans Codex est mise en file. La compilation TeX réussie ne constitue pas une formalisation logique des preuves. Les quinze sources ciblées et les huit lacunes de l’audit restent inchangées; aucune priorité historique ajoutée.

## Conservation et état

Les trois documents d’état et le guide du manuscrit signalent le PDF disponible. Le registre reçoit uniquement une nouvelle sortie manuscript_outputs; toutes ses entrées précédentes sont identiques. Le source reçoit seulement les corrections typographiques contrôlées. Tous les autres fichiers préexistants sont conservés, y compris les certificats, les contre-exemples, les essais et les manifests historiques. Le manifeste du présent jalon constate séparément cette nouvelle sortie.

Les outils de lecture PDF/PyMuPDF servent au rendu et au contrôle du document, pas à une preuve numérique. Le lanceur codex-linux-sandbox étant absent, les commandes locales ont utilisé l’examen automatique de permission; aucun rejet. Les ressources et le compilateur temporaires peuvent être retéléchargés à partir des métadonnées conservées lors d’une autre session.

Prochain jalon scientifique inchangé: relecture indépendante du manuscrit complet et approfondissement de l’antériorité. Tout reste dans le dépôt local: aucun push, publication, contact, paiement, appel Claude ou licence nouvelle. Sauvegarde par commit local.

Le contrôle Git global d’espaces a signalé des espaces finaux produits automatiquement dans les fichiers TeX .aux et .log. Ces sorties sont conservées brutes pour leur provenance. Le contrôle des autres fichiers exclut uniquement ces journaux/intermédiaires générés; aucune correction scientifique ou permission supplémentaire n’est impliquée.
