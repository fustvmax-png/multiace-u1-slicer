# MultiACE U1 Slicer v2.5.4 (Windows x64)

Fork **non officiel** d'OrcaSlicer 2.5.4 pour Snapmaker U1 avec multiACE.
Non affilié à Snapmaker, Anycubic, OrcaSlicer ni Bambu Lab.

## Télécharger

- `MultiACE-U1-Slicer_Windows_Installer_V2.5.4_x64.exe` : installateur Windows x64 (non signé, SmartScreen peut avertir).
- `MultiACE-U1-Slicer-Windows-x64-portable.zip` : version portable.
- `SHA256SUMS.txt` : empreintes de contrôle.
- `MultiACE-U1-Slicer-source.zip` : nos modifications (patch + overlay + workflow), à appliquer sur OrcaSlicer officiel v2.5.4.

S'installe à côté de ton Orca actuel, dossier de réglages séparé.

## Ce que ça ajoute

- Synchronisation couleurs réelle dans **Préparer** : toutes les bobines ACE selon ton installation (1 à 4 ACE, mode Multi ou Head, sans ACE = repli 4 têtes d'origine). Badges et objet recolorés aux vraies couleurs.
- MultiACE U1 Pro intégré (Preflight, panneau ACE, séchage, Live) et MultiACE U1 Sync, activés par défaut.
- Local seulement : adresse de ta U1 à saisir toi-même (aucune pré-remplie), aucun compte Bambu, rien envoyé à Bambu. Le slicer lit l'état multiACE, il ne touche ni au firmware ni aux réglages multiACE.
- G-code Snapmaker U1 si le profil Snapmaker U1 est choisi. Vérifie le profil affiché avant d'imprimer.
- Multilingue (base OrcaSlicer).

## English

Unofficial OrcaSlicer 2.5.4 fork for the Snapmaker U1 with multiACE. Real colour sync in **Prepare** for every ACE spool in your setup (1–4 ACE, Multi or Head mode, no ACE = original 4 toolheads). Bundled MultiACE U1 Pro + Sync plugins. Local only: enter your own U1 address, no Bambu account, nothing sent to Bambu. Snapmaker U1 G-code when the Snapmaker U1 profile is selected. Windows installer is unsigned (SmartScreen may warn).

## Licences et crédits

OrcaSlicer (SoftFever et contributeurs) : AGPL-3.0, voir `LICENSE.txt` dans le zip source. Plugins MultiACE U1 Pro / Sync par fustvmax-png : GPL-3.0 (Pro dérivé de multiACE Bridge de Dragg30000). Merci à decay71 (multiACE) et paxx12 (firmware U1 étendu). Détail : `NOTICE-MULTIACE.md` dans le zip source.
