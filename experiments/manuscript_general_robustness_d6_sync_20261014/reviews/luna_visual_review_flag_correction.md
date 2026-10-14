# Correction du reçu de revue visuelle Luna

Le reçu initial comportait external_publication: true par erreur. La préflight candidate indique elle-même external_publication: false et installed: false; l’erreur venait de l’interprétation inversée de ce booléen lors de la création du reçu. Aucun acte de publication n’a été autorisé ni effectué.

Le reçu initial a été archivé à l’identique sous [luna_visual_review_before_publication_flag_correction.json](luna_visual_review_before_publication_flag_correction.json), SHA-256 c755c9b0e8bc8863ccf1bf07cd42a1f70b9a75537883fc453a1dcafd17e08220. Le reçu courant ne change que la valeur de external_publication, de true à false (SHA-256 avant c755c9b0e8bc8863ccf1bf07cd42a1f70b9a75537883fc453a1dcafd17e08220, après e8b81523bf7f587163a40bc699ddcfdeb8320adc49249881c593140d3e99d0eb). La comparaison JSON confirme que ce champ est l’unique valeur modifiée.

Aucun contenu mathématique, source LaTeX, PDF ou image n’a été modifié. Cette correction de métadonnée ne constitue pas une autorisation de publication.

Préflight consultée : [attempt002/pdf_preflight.json](../attempt002/pdf_preflight.json), SHA-256 12af1c2a691e25b3e78fa4126e98781c0303fc00505fc3b1749c10fb593e927f; external_publication=false, installed=false.
