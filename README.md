# MultiACE U1 Slicer Test — parallèle refait sur base 2.5.8

**Test privé Fabrice, rien publié.** Installation séparée de la version qui
marche : nom, dossier, raccourcis et configuration `MultiACEU1SlicerTest`
séparés, mise à jour automatique coupée. Base OrcaSlicer **2.5.4** (celle de
la **v2.5.8 qui fonctionne**), version affichée **2.5.9** (test). La base
Orca 2.5.5 du parallèle précédent crashait au découpage chez Fabrice : les
modifications du parallèle ont donc été refaites sur la base 2.5.8.

Contenu repris du parallèle : Multi inchangé (2 ACE = 8), fenêtres lisibles
Pro **2.0.33**, Head + chargeurs origine Sync **0.3.15** (sans ACE 4, Head
1 ACE 7, 2 ACE 10, 3 ACE 13, 4 ACE 16), Full Spectrum natif type Snapmaker
Orca : dialogue Color Mixing **Ratio** 2-3 filaments, **Cycle** couche par
couche (`1224`, ou `1/12/12/4` au-delà de 9 filaments, jamais subdivisé),
**Match** couleur cible parmi les seuls filaments synchronisés, minimum
15 % réglable, **Gradient** 2 couleurs + courbe, peinture et sauvegarde ;
**Subdivide Mix Layer** à sa place d'origine (Process > Quality), **Full
domain** et **Apply Subdivision to Infill** actifs par défaut sans réglage
affiché. Même matière seulement, résultat approximatif, petite pièce
surveillée, couche fine 0,08-0,10 mm conseillée. Assignation des couleurs
optimisée globalement. Impression directe depuis la page d'origine :
découper, touche Imprimer, attribution parmi tous les filaments synchronisés
(ACE + chargeurs origine), Nivellement / Dynamic flow / Timelapse, touche
Imprimer lance directement (échanges ACE automatiques, sans Preflight ;
l'export garde le Preflight).

Correctifs Orca **2.5.5** repris un par un sur cette base (pas la base 2.5.5
entière) : presets utilisateur invalides conservés au lieu d'être supprimés,
fermeture complète sous Windows, crash remplissage combiné + raft, crash au
démarrage si le fichier log ne s'ouvre pas, crash à la fermeture (liste
d'objets), crash comparaison de presets imprimante, M73 retiré avec plusieurs
pauses quand il est désactivé. Le reste des changements Orca 2.5.5 n'est pas
repris dans ce test, pour isoler le crash.

Références Snorca-MultiAce et Snapmaker Orca en texte seulement, code
propre, aucun logo repris. Non officiel, non affilié Snapmaker / Anycubic /
OrcaSlicer. Licences : voir `NOTICE-MULTIACE.md`.

Test Fabrice d'abord : installer à côté, lancement, **découper un fichier**
(le crash était au découpage), Multi = 8, puis petite pièce Full Spectrum et
impression directe surveillées. Head confirmé seulement après retour réel
ami = 7. Publication seulement après fiabilité + feu vert. La v2.5.8
publique reste intacte.

---

# MultiACE U1 Slicer Test — parallel rebuilt on the 2.5.8 base

**Private test, nothing published.** Separate install from the working
version: name, folder, shortcuts and `MultiACEU1SlicerTest` config kept
apart, auto-update off. OrcaSlicer **2.5.4** base (the working **v2.5.8**
base), displayed **2.5.9** (test). The previous parallel build on the Orca
2.5.5 base crashed while slicing, so the parallel changes were rebuilt on
the 2.5.8 base.

Includes unchanged Multi (2 ACE = 8), readable windows Pro **2.0.33**, Head +
stock feeders Sync **0.3.15** (no ACE 4, Head 1 ACE 7, 2 ACE 10, 3 ACE 13,
4 ACE 16), native Snapmaker Orca style Full Spectrum: Color Mixing dialog
with **Ratio** (2-3 filaments), **Cycle** layer sequence (`1224`, or
`1/12/12/4` beyond 9 filaments, never subdivided), **Match** target colour
from the synchronized filaments only, adjustable 15% minimum, **Gradient**
(2 colours + curve), painting and saving; **Subdivide Mix Layer** in its
original place (Process > Quality), **Full domain** and **Apply Subdivision
to Infill** on by default with no shown setting. Same material only,
approximate result, small supervised part, 0.08-0.10 mm layer height
recommended. Globally optimized colour assignment. Direct print from the
original page: slice, Print button, assignment among all synchronized
filaments (ACE + stock feeders), Auto bed levelling / Dynamic flow /
Timelapse, Print launches directly (automatic ACE swaps, no Preflight;
export keeps Preflight).

Selected Orca **2.5.5** fixes cherry-picked onto this base (not the whole
2.5.5 base): invalid user presets preserved instead of deleted, complete
exit on Windows, infill-combination + raft crash, startup crash when the log
file cannot be opened, exit crash (object list), printer-preset comparison
crash, M73 kept out with several pauses when disabled. The remaining Orca
2.5.5 changes are not included in this test, to isolate the crash.

Snorca-MultiAce and Snapmaker Orca referenced in text only, own code, no
borrowed logos. Unofficial, not affiliated with Snapmaker / Anycubic /
OrcaSlicer. Licences: see `NOTICE-MULTIACE.md`.
