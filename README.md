# MultiACE U1 Slicer Test — test privé, rien publié

Base de la **première 2.5.9** : OrcaSlicer **2.5.5**, version affichée
**2.5.9 Test**, installation séparée (`MultiACEU1SlicerTest`, dossier,
raccourcis et config à part, mise à jour automatique coupée). Artefacts
seulement, aucune Release.

**Sans Full Spectrum** : aucun ajout Spectrum (pas de Cycle / Match /
réglages Full domain), le mélange de couleurs d'origine Orca est laissé
tel quel.

Ajouté : **impression directe depuis la page d'origine** — découper,
touche Imprimer, attribution des couleurs parmi tous les filaments
synchronisés (ACE + chargeurs origine), Nivellement / Dynamic flow /
Timelapse, touche Imprimer lance directement avec échanges ACE
automatiques, sans fenêtre Preflight. L'export garde le Preflight
d'origine. Correctif touche Imprimer + miniatures (retour build 36, photo :
ancien bouton « Imprimer » grisé, profil d'origine revenu avec le
projet ouvert) : les agents imprimante sont forcés à chaque
démarrage, et après ouverture d'un projet le profil U1 est réparé
automatiquement (agent MultiACE, miniatures G-code 48/300 forcees et reinjectees dans le fichier prepare si la preparation les perd, envoi en file en clair pour les metadonnees Moonraker, M73,
adresse déjà saisie dans Pro reprise si absente), la touche du haut
affiche « Imprimer la plaque » — rien à cocher. Badge Pro 2.0.34
visible dans le panneau pour vérifier la version installée. Nom
imprimante corrigé : une U1 enregistrée « Snapmaker Artisan »
s'affiche « Snapmaker U1 » dans la fenêtre Imprimer.

Inchangé : Multi (2 ACE = 8), Head + chargeurs origine (sans ACE 4,
1 ACE 7, 2 ACE 10, 3 ACE 13, 4 ACE 16), fenêtres lisibles Pro 2.0.34,
Sync 0.3.15, assignation couleurs optimisée. Aucun réglage multiACE
touché, aucune adresse personnelle. Non officiel, non affilié
Snapmaker / Anycubic / OrcaSlicer. Licences : voir `NOTICE-MULTIACE.md`.

Test d'abord : installer par-dessus le test précédent, ouvrir,
Préparer → synchronisation (Multi = 8), découper jusqu'au bout,
vérifier la touche « Imprimer le plateau » en haut, l'ouvrir
(attribution couleurs + Nivellement / Dynamic flow / Timelapse),
puis petite pièce surveillée en impression directe. Head ami = 7 à
confirmer.
Publication seulement après test réel + feu vert.

---

# MultiACE U1 Slicer Test — private test, nothing published

Based on the **first 2.5.9**: OrcaSlicer **2.5.5**, displayed **2.5.9
Test**, separate install (`MultiACEU1SlicerTest`, own folder, shortcuts
and config, auto-update off). Artifacts only, no Release.

**No Full Spectrum**: no Spectrum additions (no Cycle / Match / Full
domain settings); stock Orca colour mixing is left as is.

Added: **direct print from the original page** — slice, Print button,
assign colours from every synchronized filament (ACE + stock feeders),
Bed leveling / Dynamic flow / Timelapse, Print starts directly with
automatic ACE swaps, no Preflight window. Export keeps the original
Preflight. Print-button + thumbnail fix (build 36 report, photo: legacy greyed
"Print" button, stock profile back with the opened project): printer
agents are forced on at every start, and after opening a project the
U1 profile is repaired automatically (MultiACE agent, G-code
thumbnails 48/300, M73, address already entered in Pro reused when
missing), top button shows "Print plate" — nothing to tick. Pro
2.0.34 badge visible in the panel to check the installed version.
Printer name fixed: a U1 saved as "Snapmaker Artisan" shows as
"Snapmaker U1" in the Print window.

Unchanged: Multi (2 ACE = 8), Head + stock feeders (no ACE 4, 1 ACE 7,
2 ACE 10, 3 ACE 13, 4 ACE 16), readable windows Pro 2.0.34, Sync
0.3.15, optimized colour assignment. No multiACE setting touched, no
personal address. Unofficial, not affiliated with Snapmaker / Anycubic
/ OrcaSlicer. Licences: see `NOTICE-MULTIACE.md`.

Test first: install over the previous test build, open, Prepare →
sync (Multi = 8), slice to the end, check the "Print plate" button at
the top, open it (colour assignment + Bed leveling / Dynamic flow /
Timelapse), then a small supervised direct print. Head friend = 7 to
confirm. Publish only after real test + go-ahead.
