# MultiACE U1 Slicer Test — test privé, rien publié

Base : le **build 35 fonctionnel** (commit `b2865ce`, première 2.5.9
sans Full Spectrum, OrcaSlicer 2.5.5, version affichée 2.5.9 Test,
installation séparée `MultiACEU1SlicerTest`, mise à jour automatique
coupée). Artefacts seulement, aucune Release.

**Seul changement par rapport au build 35 : la miniature sur l'écran
d'origine pendant l'impression.**

- L'identité écrite dans l'en-tête du G-code redevient
  `OrcaSlicer <version>` : avec le nom du fork, la U1 classait le
  fichier en type de trancheur non reconnu et l'écran d'origine
  n'affichait pas la miniature. Le nom affiché de l'application ne
  change pas.
- Un gros G-code envoyé compressé en `.ufp` contient maintenant aussi
  `/Metadata/thumbnail.png` (la miniature 300x300 du fichier), là où
  la U1 la cherche dans un `.ufp`.

Badge plugin : **Pro 2.0.35** (pour voir que ce n'est plus le
build 35). Aucun autre changement : pas de fenêtre d'impression
directe ajoutée, impression comme sur le build 35, Multi / Head /
sans ACE inchangés, aucun réglage multiACE touché, aucune adresse
personnelle. Non officiel, non affilié Snapmaker / Anycubic /
OrcaSlicer. Licences : voir `NOTICE-MULTIACE.md`.

Test : installer par-dessus le build 35, vérifier le badge
Pro 2.0.35, découper le même projet, imprimer comme d'habitude :
la miniature doit apparaître sur l'écran d'origine pendant
l'impression. Publication seulement après test réel + feu vert.

---

# MultiACE U1 Slicer Test — private test, nothing published

Base: the **working build 35** (commit `b2865ce`, first 2.5.9
without Full Spectrum, OrcaSlicer 2.5.5, displayed 2.5.9 Test,
separate install `MultiACEU1SlicerTest`, auto-update off).
Artifacts only, no Release.

**Only change from build 35: the thumbnail on the stock screen
while printing.**

- The identity written in the G-code header is
  `OrcaSlicer <version>` again: with the fork name, the U1 treated
  the file as an unrecognised slicer type and the stock screen
  showed no thumbnail. The application display name is unchanged.
- A large G-code sent compressed as `.ufp` now also carries
  `/Metadata/thumbnail.png` (the file's 300x300 thumbnail), where
  the U1 looks for it inside a `.ufp`.

Plugin badge: **Pro 2.0.35** (so it is visibly not build 35).
Nothing else changed: no direct-print window added, printing as on
build 35, Multi / Head / no-ACE unchanged, no multiACE setting
touched, no personal address. Unofficial, not affiliated with
Snapmaker / Anycubic / OrcaSlicer. Licences: see
`NOTICE-MULTIACE.md`.

Test: install over build 35, check the Pro 2.0.35 badge, slice the
same project, print as usual: the thumbnail should appear on the
stock screen while printing. Publish only after real test +
go-ahead.
