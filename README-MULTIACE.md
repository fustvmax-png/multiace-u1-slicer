# MultiACE U1 Slicer (fork non officiel)

Vrai OrcaSlicer 2.5.4 + intégration MultiACE pour Snapmaker U1.
Non officiel, sans affiliation Snapmaker / Anycubic / OrcaSlicer.
**Local seulement : aucun compte, rien envoyé à Bambu.**

## Ce que le fork ajoute

1. **Synchro couleurs native (C++)** — l'icône synchro de Préparer lit
   l'état multiACE en lecture seule (`GET /multiace/api/state`, aucun
   réglage touché) et envoie toutes les voies selon l'installation
   (2 ACE = 8 bobines, mode Head par tête T1-T4 + chargeur d'origine).
   Orca crée les emplacements filament et recolore badges et objet avec
   les vraies couleurs. Voie vide = placeholder, aucune couleur inventée.
   Sans multiACE ou en cas d'échec : repli inchangé sur les 4 têtes
   d'origine (`print_task_config`).
   Code : `src/slic3r/Utils/SnapmakerPrinterAgent.cpp`
   (`fetch_multiace_filament_info`), réécrit depuis notre plugin Sync,
   aucun code Snorca repris.
2. **Plugins intégrés, activés par défaut** — MultiACE U1 Pro 2.0.28
   (Preflight, panneau ACE, séchage, Live animé…) et MultiACE U1 Sync
   0.3.9, livrés dans `resources/multiace_plugins/` et semés une seule
   fois dans `<config>/orca_plugins/` avant la découverte des plugins
   (`src/slic3r/plugin/BundledMultiAcePlugins.cpp`). Un seul exemplaire :
   une installation manuelle existante gagne toujours ; supprimer ou
   désactiver le plugin est respecté ; les réglages ne sont jamais
   écrasés. Les permissions (réseau vers l'adresse de ta U1, threading)
   restent demandées par les plugins comme en installation manuelle.
   Ne pas garder multiACE Bridge / ancien Live actifs en plus
   (double Preflight).
3. **Nom et config séparés** — affiché « MultiACE U1 Slicer »
   (`SLIC3R_APP_NAME`), dossier de config séparé
   (`SLIC3R_APP_KEY = MultiACEU1Slicer`, soit
   `%APPDATA%\MultiACEU1Slicer` sous Windows) : l'Orca actuel n'est pas
   écrasé, mais presets et réglages repartent de zéro (à réimporter).
   Les traductions gardent le catalogue amont « OrcaSlicer ».
   Le contrôle de mise à jour Orca officiel est désactivé (il
   remplacerait le fork). Exe, installeur et icône gardent encore le nom
   OrcaSlicer (rebrand minimal volontaire).
4. **Crédits/licences** : voir `NOTICE-MULTIACE.md`.

## Build Windows

Workflow GitHub Actions manuel (`.github/workflows/build-windows.yml`,
Windows x64) : récupère OrcaSlicer officiel v2.5.4, applique
`multiace.patch`, copie `overlay/`, produit installateur + portable.
L'installeur est non signé (SmartScreen).

## Testé / à confirmer

- Projet vide → icône synchro Préparer → 8 slots A1-B4 vraies couleurs,
  badges + objet recoloré ; projet non vide → fenêtre de mapping.
- 1 ACE, mode Head, et sans ACE (repli 4 têtes).
- Premier lancement : plugins présents et activés, un seul exemplaire,
  permissions demandées, adresse U1 à saisir (aucune pré-remplie).
- Dialogue d'envoi avec 8 filaments (répartition têtes/ACE).
