<p align="center"><img src="docs/images/hero.svg" alt="MultiACE U1 Slicer" width="900"></p>

# MultiACE U1 Slicer

**[Français](#français) · [English](#english)**

---

## Français

Le slicer de ta **Snapmaker U1** avec **toutes tes bobines ACE + les chargeurs d'origine**, dans le même logiciel.

> ⚠️ Logiciel **non officiel**, non affilié à Snapmaker, Anycubic, OrcaSlicer ni Bambu Lab.
> Base : OrcaSlicer 2.5.4, avec MultiACE U1 Pro intégré.

> 🧪 **État des tests, en toute honnêteté**
> - ✅ **Mode Multi testé en vrai** : 2 ACE = **8 couleurs** synchronisées dans Préparer, fenêtres lisibles (plugin Pro 2.0.31).
> - ⚠️ **Mode Head pas encore testé en vrai** : les chargeurs d'origine + ACE sont prévus (voir comptes ci-dessous), mais aucun retour réel confirmé pour l'instant. Si tu es en Head, teste sur une petite pièce surveillée et dis-nous le résultat.

### ✨ Fonctions

- 🎨 **Synchronisation couleurs réelle dans Préparer** : une seule touche, toutes les bobines selon ton installation, badges et objet recolorés aux vraies couleurs — pas juste le nom et la pastille. Filament hors ACE intact, voie vide = aucune couleur inventée.
- 🖨️ **Profil Snapmaker U1 MultiACE automatique** : à l'ouverture, ton profil U1 bascule tout seul sur le profil MultiACE, adresse de l'imprimante gardée. Rien à choisir.
- 🧩 **MultiACE U1 Pro intégré** : Preflight guidé avant impression, panneau ACE (charger / échanger / décharger / sécher), Live animé selon ton installation, Mes bobines, historique avec relance, coût estimé, alertes bobine insuffisante.
- 🔢 **Pourcentage + miniature sur l'écran U1** : profils U1 avec M73 à chaque couche et miniatures 48/300 par défaut. Si tu avais modifié ton profil, réinitialise-le ou garde ta correction manuelle.
- 🏠 **100 % local** : aucun compte Bambu, rien envoyé à Bambu. Tu saisis l'adresse de ta propre U1 (réseau local ou Tailscale), aucune adresse pré-remplie.
- 🔒 **Lecture seule côté imprimante** : le logiciel lit l'état multiACE, il ne touche ni au firmware, ni aux réglages multiACE, ni à l'écran d'origine.
- 🌍 Multilingue. S'installe à côté de ton Orca actuel, réglages séparés, rien écrasé. Mises à jour depuis nos Releases GitHub seulement, jamais Orca officiel.

<p align="center"><img src="docs/images/sync-couleurs.svg" alt="Synchronisation couleurs" width="900"></p>

### 🧰 Selon ton installation

| Installation | Filaments dans Préparer |
|---|---|
| Sans ACE | **4** chargeurs d'origine |
| Head 1 ACE | **7** = 4 ACE + 3 chargeurs |
| Head 2 ACE | **10** = 8 ACE + 2 chargeurs |
| Head 3 ACE | **13** = 12 ACE + 1 chargeur |
| Head 4 ACE | **16** ACE |
| Multi 1 / 2 / 3 / 4 ACE | **4 / 8 / 12 / 16** ACE |

<p align="center"><img src="docs/images/installations.svg" alt="Installations ACE" width="900"></p>
<p align="center"><img src="docs/images/preflight.svg" alt="MultiACE U1 Pro intégré" width="900"></p>

### ⬇️ Télécharger et installer (Windows)

1. Va dans **[Releases](../../releases)** et télécharge l'installateur Windows x64 (ou le portable).
2. Double-clique l'installateur, **par-dessus** l'ancien si tu l'avais déjà, ne désinstalle pas. Il n'est pas signé : si Windows SmartScreen prévient, clique **Informations complémentaires → Exécuter quand même**.
3. Ouvre **MultiACE U1 Slicer** : le profil **Snapmaker U1 MultiACE** se met tout seul.
4. Adresse de ta U1 (locale ou Tailscale), port **7125** si demandé.
5. **Préparer → icône synchronisation à côté de Filament** : toutes tes couleurs arrivent. Rien d'autre à faire.
6. Première fois : petite pièce surveillée, vérifie le profil affiché avant d'imprimer.

> 🍎 Mac : pas de version pour l'instant, Windows seulement.

### 📦 Code source

Le zip source de la Release contient nos modifications : `multiace.patch` (à appliquer sur OrcaSlicer officiel v2.5.4) + `overlay/` (plugins, logo, images) + le workflow GitHub Actions qui reconstruit le Windows x64.

### 📜 Licences et crédits

OrcaSlicer (SoftFever et contributeurs) : **AGPL-3.0**, voir `LICENSE.txt`.
Plugins MultiACE U1 Pro / Sync par fustvmax-png : **GPL-3.0** (Pro dérivé de multiACE Bridge de Dragg30000).
Merci à **decay71** (multiACE) et **paxx12** (firmware U1 étendu). Détail : `NOTICE-MULTIACE.md`.

---

## English

The slicer for your **Snapmaker U1** with **all your ACE spools + the original feeders**, in one app.

> ⚠️ **Unofficial** software, not affiliated with Snapmaker, Anycubic, OrcaSlicer or Bambu Lab.
> Based on OrcaSlicer 2.5.4, with MultiACE U1 Pro built in.

> 🧪 **Test status, honestly**
> - ✅ **Multi mode tested for real**: 2 ACE = **8 colours** synced in Prepare, readable windows (Pro plugin 2.0.31).
> - ⚠️ **Head mode not yet tested for real**: original feeders + ACE are included (counts below), but no confirmed real-world result yet. If you use Head mode, test on a small supervised print and tell us how it goes.

### ✨ Features

- 🎨 **Real colour sync in Prepare**: one click, every spool in your setup, badges and model recoloured with the true colours — not just the name and dot. Non-ACE filament untouched, empty slot = no invented colour.
- 🖨️ **Automatic Snapmaker U1 MultiACE profile**: on launch, your U1 profile switches to the MultiACE profile by itself, printer address kept. Nothing to select.
- 🧩 **MultiACE U1 Pro built in**: guided Preflight before printing, ACE panel (load / swap / unload / dry), animated Live matching your setup, My spools, history with reprint, cost estimate, low-spool warnings.
- 🔢 **Percentage + thumbnail on the U1 screen**: U1 profiles with M73 on every layer and 48/300 thumbnails by default. If you edited your profile, reset it or keep your manual fix.
- 🏠 **100% local**: no Bambu account, nothing sent to Bambu. Enter your own U1 address (local network or Tailscale), none pre-filled.
- 🔒 **Read-only on the printer**: reads multiACE state only; never touches firmware, multiACE settings or the original screen.
- 🌍 Multilingual. Installs next to your current Orca, separate settings, nothing overwritten. Updates from our GitHub Releases only, never official Orca.

### 🧰 Your setup

| Setup | Filaments in Prepare |
|---|---|
| No ACE | **4** original feeders |
| Head 1 ACE | **7** = 4 ACE + 3 feeders |
| Head 2 ACE | **10** = 8 ACE + 2 feeders |
| Head 3 ACE | **13** = 12 ACE + 1 feeder |
| Head 4 ACE | **16** ACE |
| Multi 1 / 2 / 3 / 4 ACE | **4 / 8 / 12 / 16** ACE |

### ⬇️ Download and install (Windows)

1. Go to **[Releases](../../releases)** and download the Windows x64 installer (or portable).
2. Double-click the installer, **over the top** of the old one if you had it, do not uninstall. It is unsigned: if Windows SmartScreen warns, click **More info → Run anyway**.
3. Open **MultiACE U1 Slicer**: the **Snapmaker U1 MultiACE** profile selects itself.
4. Your U1 address (local or Tailscale), port **7125** if asked.
5. **Prepare → sync icon next to Filament**: all your colours arrive. Nothing else to do.
6. First time: small supervised print, check the displayed profile before printing.

> 🍎 Mac: no version for now, Windows only.

### 📦 Source code

The Release source zip contains our changes: `multiace.patch` (apply to official OrcaSlicer v2.5.4) + `overlay/` (plugins, logo, images) + the GitHub Actions workflow that rebuilds Windows x64.

### 📜 Licences and credits

OrcaSlicer (SoftFever and contributors): **AGPL-3.0**, see `LICENSE.txt`.
MultiACE U1 Pro / Sync plugins by fustvmax-png: **GPL-3.0** (Pro derived from Dragg30000's multiACE Bridge).
Thanks to **decay71** (multiACE) and **paxx12** (extended U1 firmware). Details: `NOTICE-MULTIACE.md`.
