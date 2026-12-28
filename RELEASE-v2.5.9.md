# MultiACE U1 Slicer v2.5.9 — Windows x64

Logiciel non officiel pour Snapmaker U1, base OrcaSlicer 2.5.5, MultiACE U1 Pro intégré.

## Français
- Miniature sur l'écran d'origine pendant l'impression : l'identité écrite dans l'en-tête du G-code redevient `OrcaSlicer <version>` (avec le nom du fork, la U1 classait le fichier en trancheur non reconnu et n'affichait pas la miniature). Le nom affiché de l'application ne change pas.
- Un gros G-code envoyé compressé en `.ufp` contient aussi `/Metadata/thumbnail.png` (miniature 300x300), là où la U1 la cherche dans un `.ufp`.
- Plugin Pro **2.0.35** (badge en haut du panneau), Sync 0.3.15. Mode Head testé sur matériel réel, mode Multi inchangé.
- Mises à jour automatiques via les Releases GitHub MultiACE U1 Slicer, jamais de remplacement par Orca officiel.
- Windows : installateur non signé, SmartScreen peut avertir (Informations complémentaires, Exécuter quand même). Installer par-dessus l'ancien, ne pas désinstaller.

## English
- Thumbnail on the stock screen while printing: the identity written in the G-code header is `OrcaSlicer <version>` again (with the fork name, the U1 classified the file as an unknown slicer and showed no thumbnail). The app display name is unchanged.
- A large G-code sent compressed as `.ufp` now also contains `/Metadata/thumbnail.png` (300x300 thumbnail), where the U1 looks for it in a `.ufp`.
- Pro plugin **2.0.35** (badge at the top of the panel), Sync 0.3.15. Head mode tested on real hardware, Multi mode unchanged.
- Automatic update check via MultiACE U1 Slicer GitHub Releases, never replaced by stock Orca.
- Windows: unsigned installer, SmartScreen may warn (More info, Run anyway). Install over the top of the old one, do not uninstall.

Téléchargement / Download : https://github.com/fustvmax-png/multiace-u1-slicer/releases/tag/v2.5.9
