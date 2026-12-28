# MultiACE U1 Slicer Test — version parallèle privée

**Test privé Fabrice, rien publié.** Installation séparée de la version qui
marche : nom, dossier, raccourcis et configuration `MultiACEU1SlicerTest`
séparés, mise à jour automatique coupée. Base OrcaSlicer **2.5.5**,
version affichée **2.5.9** (test).

Contenu : Multi inchangé (2 ACE = 8), fenêtres lisibles Pro **2.0.33**,
correctif Head + chargeurs origine Sync **0.3.15** (sans ACE 4, Head
1 ACE 7, 2 ACE 10, 3 ACE 13, 4 ACE 16), Full Spectrum complet type Snapmaker Orca, en natif : dialogue
Color Mixing avec **Ratio** 2-3 filaments, **Cycle** séquence couche par
couche (`1224`, ou `1/12/12/4` au-delà de 9 filaments, jamais subdivisé),
**Match** couleur cible parmi les seuls filaments synchronisés, minimum
15 % réglable, **Gradient** 2 couleurs + courbe, peinture et sauvegarde du
mélange ; **Subdivide Mix Layer** à sa place d'origine (Process > Quality),
**Full domain** et **Apply Subdivision to Infill** actifs par défaut sans
réglage affiché (test crash onglet Process). Même matière seulement,
résultat approximatif, petite pièce surveillée, couche fine 0,08-0,10 mm
conseillée.
Assignation des couleurs optimisée globalement (plus d'inversion Blanc/Gris : chaque couleur du projet prend la bobine la plus proche, toutes ensemble). Impression directe depuis la page d'origine : découper, touche Imprimer, attribution des couleurs parmi tous les filaments synchronisés (ACE + chargeurs origine), Nivellement / Dynamic flow / Timelapse, touche Imprimer lance directement (échanges ACE automatiques, sans fenêtre Preflight). Références Snorca-MultiAce et Snapmaker Orca en texte seulement, code
propre, aucun logo repris. Non officiel, non affilié Snapmaker / Anycubic /
OrcaSlicer. Licences : voir `NOTICE-MULTIACE.md`.

Test Fabrice d'abord : installer à côté, lancement, Multi = 8, fenêtres
lisibles, petite pièce Full Spectrum surveillée. Head confirmé seulement
après retour réel ami = 7. Publication seulement après fiabilité + feu vert.

---

# MultiACE U1 Slicer Test — private parallel build

**Private test, nothing published.** Separate install from the working
version: name, folder, shortcuts and `MultiACEU1SlicerTest` config kept
apart, auto-update off. OrcaSlicer **2.5.5** base, displayed **2.5.9** (test).

Includes unchanged Multi (2 ACE = 8), readable windows Pro **2.0.33**,
Head + stock feeders fix Sync **0.3.15** (no ACE 4, Head 1 ACE 7, 2 ACE 10,
3 ACE 13, 4 ACE 16), Full Spectrum, Snapmaker Orca style, native: Color Mixing dialog with
**Ratio** (2-3 filaments), **Cycle** layer sequence (`1224`, or `1/12/12/4`
beyond 9 filaments, never subdivided), **Match** target colour from the
synchronized filaments only, adjustable 15% minimum, **Gradient** (2 colours
+ curve), mixed-colour painting and saving; **Subdivide Mix Layer** in its original place (Process > Quality), **Full
domain** and **Apply Subdivision to Infill** on by default with no shown
setting (Process-tab crash test). Same material only, approximate result, small supervised part,
0.08-0.10 mm layer height recommended. Snorca-MultiAce and
Snapmaker Orca referenced in text only, own code, no borrowed logos.
Unofficial, not affiliated with Snapmaker / Anycubic / OrcaSlicer.
Licences: see `NOTICE-MULTIACE.md`.
