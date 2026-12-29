# Notice — MultiACE U1 Snapmaker Test Etape 2 (étape 2, test non officiel)

Projet indépendant et non officiel, non affilié à Snapmaker, Anycubic
ou OrcaSlicer. Aucun logo de ces marques n'est repris comme le nôtre ;
les noms cités le sont pour compatibilité et crédits seulement.

- Base : Snapmaker Orca officiel stable 2.4.3
  (https://github.com/Snapmaker/OrcaSlicer), lui-même dérivé
  d'OrcaSlicer / Bambu Studio / PrusaSlicer / Slic3r. Licence
  AGPL-3.0, voir LICENSE.txt de l'arbre amont.
- Full Spectrum d'origine Snapmaker gardé tel quel.
- multiACE côté imprimante : projet de decay71, lu en lecture seule
  (`/multiace/api/state`, livedata, `print_task_config`). Aucun
  réglage multiACE ou firmware n'est touché par ce slicer.
- Firmware paxx12 : environnement d'exécution de la U1, non modifié.
- Logique Preflight d'origine : MultiACE Bridge de Dragg30000
  (GPL-3.0) pour l'historique du projet MultiACE U1 ; aucun code
  Snorca (Mnemonic3D) copié, référence comportementale seulement.
- Code MultiACE de ce paquet : cœur C++ natif voies/état/synchro,
  bouton Sync Préparer, identité séparée. AGPL-3.0.
- Aucune adresse personnelle, aucun identifiant, aucune clé dans ce
  paquet : chaque utilisateur saisit l'adresse de sa propre U1.
