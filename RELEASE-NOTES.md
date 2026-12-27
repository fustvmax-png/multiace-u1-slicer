# MultiACE U1 Slicer v2.5.6 — Windows x64 + Mac universel

Logiciel non officiel pour Snapmaker U1, base OrcaSlicer 2.5.4, MultiACE U1 Pro intégré.

## Français

- **Correctif mode Head (vrai correctif)** : la synchronisation Préparer lit maintenant le câblage Head réel de multiACE (`head_ctx` de `/preflight/livedata`) et les couleurs moteurs d'origine (`print_task_config`). Head 1 ACE = 7 filaments, 2 ACE = 10, 3 ACE = 13, 4 ACE = 16. Multi inchangé.
- Anciens textes plugin « MMU / fermer-rouvrir » retirés : synchronisation native Préparer seulement.
- Mises à jour automatiques via les Releases GitHub MultiACE U1 Slicer, jamais de remplacement par Orca officiel.
- Windows : installateur non signé, SmartScreen peut avertir. Mac universel **non testé sur un vrai Mac**, premier lancement clic droit → Ouvrir.

## English

- **Head mode fix (real fix)**: Prepare sync now reads multiACE's real Head wiring (`head_ctx` from `/preflight/livedata`) and the original feeder colours (`print_task_config`). Head 1 ACE = 7 filaments, 2 ACE = 10, 3 ACE = 13, 4 ACE = 16. Multi unchanged.
- Old plugin "MMU / close-reopen" texts removed: native Prepare sync only.
- Automatic update check via MultiACE U1 Slicer GitHub Releases, never replaced by stock Orca.
- Windows: unsigned installer, SmartScreen may warn. Universal Mac **not tested on a real Mac**, first launch right-click → Open.

Téléchargement / Download : https://github.com/fustvmax-png/multiace-u1-slicer/releases/tag/v2.5.6
