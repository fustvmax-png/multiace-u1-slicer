<p align="center"><img src="docs/images/hero.svg" alt="MultiACE U1 Slicer" width="900"></p>

# MultiACE U1 Slicer

> [!IMPORTANT]
> # 🚀 Mise à jour mode Head disponible — v2.5.5
> # 🚀 Head mode update available — v2.5.5
>
> 🇫🇷 **Toutes les couleurs disponibles sont actualisées dans Préparer, aussi en mode Head** : bobines ACE + couleurs moteurs d'origine. **1 ACE = 7 filaments · 2 ACE = 10 · 3 ACE = 13 · 4 ACE = 16.** Mise à jour automatique incluse à partir de la v2.5.5. Téléchargez la v2.5.5 (Windows + Mac universel) dans les [Releases GitHub](https://github.com/fustvmax-png/multiace-u1-slicer/releases/tag/v2.5.5).
>
> 🇬🇧 **All available colours update in Prepare, including Head mode**: ACE spools + original feeder colours. **1 ACE = 7 filaments · 2 ACE = 10 · 3 ACE = 13 · 4 ACE = 16.** Automatic update check included from v2.5.5. Download v2.5.5 (Windows + universal Mac) from [GitHub Releases](https://github.com/fustvmax-png/multiace-u1-slicer/releases/tag/v2.5.5).

**[Français](#français) · [English](#english)**

---

## Français

Le slicer de ta **Snapmaker U1** avec **toutes tes bobines ACE**, dans le même logiciel.

> ⚠️ Logiciel **non officiel**, non affilié à Snapmaker, Anycubic, OrcaSlicer ni Bambu Lab.
> Base : OrcaSlicer 2.5.4, avec MultiACE U1 Pro intégré.

### ✨ Ce que ça fait

- 🎨 **Synchronisation couleurs réelle dans Préparer** : toutes les bobines ACE selon ton installation, badges et objet recolorés aux vraies couleurs. Filament hors ACE intact, voie vide = aucune couleur inventée.
- 🧩 **MultiACE U1 Pro intégré** : Preflight guidé, panneau ACE, séchage, Live animé, Mes bobines, historique et coût estimé.
- 🏠 **100 % local** : aucun compte Bambu, rien envoyé à Bambu. Tu saisis l'adresse de ta propre U1 (réseau local ou Tailscale), aucune adresse pré-remplie.
- 🖨️ **G-code Snapmaker U1** si le profil Snapmaker U1 est choisi. Vérifie toujours le profil affiché avant d'imprimer.
- 🌍 Multilingue. S'installe à côté de ton Orca actuel, réglages séparés, rien écrasé.
- 🔒 Le logiciel lit l'état multiACE, il ne touche ni au firmware ni aux réglages multiACE.
- 🔔 **Mises à jour automatiques** : au démarrage, le logiciel vérifie les Releases GitHub MultiACE U1 Slicer et propose le téléchargement si une nouvelle version existe. Jamais de remplacement par Orca officiel, échec réseau silencieux.

<p align="center"><img src="docs/images/sync-couleurs.svg" alt="Synchronisation couleurs" width="900"></p>

### 🧰 Selon ton installation

**Multi** : 1 ACE = 4 bobines · 2 ACE = 8 · 3 ACE = 12 · 4 ACE = 16. **Head** : 1 ACE = 7 filaments (4 ACE + 3 moteurs d'origine) · 2 ACE = 10 · 3 ACE = 13 · 4 ACE = 16. **Sans ACE** = 4 têtes d'origine.

<p align="center"><img src="docs/images/installations.svg" alt="Installations ACE" width="900"></p>
<p align="center"><img src="docs/images/preflight.svg" alt="MultiACE U1 Pro intégré" width="900"></p>

### ⬇️ Télécharger et installer (Windows)

1. Va dans **[Releases](../../releases)** et télécharge l'installateur Windows x64 (ou le portable).
2. Double-clique l'installateur. Il n'est pas signé : si Windows SmartScreen prévient, clique **Informations complémentaires → Exécuter quand même**.
3. Ouvre **MultiACE U1 Slicer**, choisis le profil **Snapmaker U1**.
4. Saisis l'adresse de ta U1 (locale ou Tailscale), puis dans **Préparer**, clique la synchronisation couleurs : tes bobines ACE arrivent aux vraies couleurs.

### 🍏 Télécharger et installer (Mac)

> ⚠️ Version Mac **non testée sur un vrai Mac** pour le moment (je n'en ai pas) : retours bienvenus, dites-moi si ça marche chez vous !

1. Va dans **[Releases](../../releases)** et télécharge `MultiACE-U1-Slicer_Mac_universal_V2.5.5.dmg` (Apple Silicon + Intel).
2. Ouvre le DMG, glisse **MultiACE U1 Slicer** dans **Applications**.
3. Premier lancement : **clic droit sur l'application → Ouvrir**. Pas de signature Apple payante, macOS avertit, c'est normal.
4. Choisis le profil **Snapmaker U1**, saisis l'adresse de ta U1, puis synchronisation couleurs dans **Préparer**.

### 📦 Code source

Le zip source de la Release contient nos modifications : `multiace.patch` (à appliquer sur OrcaSlicer officiel v2.5.4) + `overlay/` (plugins, logo, images). Les workflows GitHub Actions du dépôt reconstruisent le Windows x64 et le Mac universel.

### 📜 Licences et crédits

OrcaSlicer (SoftFever et contributeurs) : **AGPL-3.0**, voir `LICENSE.txt`.
Plugins MultiACE U1 Pro / Sync par fustvmax-png : **GPL-3.0** (Pro dérivé de multiACE Bridge de Dragg30000).
Merci à **decay71** (multiACE) et **paxx12** (firmware U1 étendu). Détail : `NOTICE-MULTIACE.md`.

---

## English

The slicer for your **Snapmaker U1** with **all your ACE spools**, in one app.

> ⚠️ **Unofficial** software, not affiliated with Snapmaker, Anycubic, OrcaSlicer or Bambu Lab.
> Based on OrcaSlicer 2.5.4, with MultiACE U1 Pro built in.

### ✨ What it does

- 🎨 **Real colour sync in Prepare**: every ACE spool in your setup, badges and model recoloured with the true colours. Non-ACE filament untouched, empty slot = no invented colour.
- 🧩 **MultiACE U1 Pro built in**: guided Preflight, ACE panel, drying, animated Live, My spools, history and cost estimate.
- 🏠 **100% local**: no Bambu account, nothing sent to Bambu. Enter your own U1 address (local network or Tailscale), none pre-filled.
- 🖨️ **Snapmaker U1 G-code** when the Snapmaker U1 profile is selected. Always check the displayed profile before printing.
- 🌍 Multilingual. Installs next to your current Orca, separate settings, nothing overwritten.
- 🔒 Reads multiACE state only; never touches firmware or multiACE settings.
- 🔔 **Automatic update check**: on startup, checks MultiACE U1 Slicer GitHub Releases and offers the download when a new version is available. Never replaced by stock Orca, silent on network failure.

### 🧰 Your setup

**Multi**: 1 ACE = 4 spools · 2 ACE = 8 · 3 ACE = 12 · 4 ACE = 16. **Head**: 1 ACE = 7 filaments (4 ACE + 3 original feeders) · 2 ACE = 10 · 3 ACE = 13 · 4 ACE = 16. **No ACE** = original 4 toolheads.

### ⬇️ Download and install (Windows)

1. Go to **[Releases](../../releases)** and download the Windows x64 installer (or portable).
2. Double-click the installer. It is unsigned: if Windows SmartScreen warns, click **More info → Run anyway**.
3. Open **MultiACE U1 Slicer**, select the **Snapmaker U1** profile.
4. Enter your U1 address (local or Tailscale), then in **Prepare** click colour sync: your ACE spools appear in their true colours.

### 🍏 Download and install (Mac)

> ⚠️ Mac build **not tested on a real Mac** yet (I don't have one): feedback welcome, please tell me if it works for you!

1. Go to **[Releases](../../releases)** and download `MultiACE-U1-Slicer_Mac_universal_V2.5.5.dmg` (Apple Silicon + Intel).
2. Open the DMG, drag **MultiACE U1 Slicer** into **Applications**.
3. First launch: **right-click the app → Open**. No paid Apple signature, macOS warns, this is expected.
4. Select the **Snapmaker U1** profile, enter your U1 address, then colour sync in **Prepare**.

### 📦 Source code

The Release source zip contains our changes: `multiace.patch` (apply to official OrcaSlicer v2.5.4) + `overlay/` (plugins, logo, images). The repository GitHub Actions workflows rebuild Windows x64 and the universal Mac build.

### 📜 Licences and credits

OrcaSlicer (SoftFever and contributors): **AGPL-3.0**, see `LICENSE.txt`.
MultiACE U1 Pro / Sync plugins by fustvmax-png: **GPL-3.0** (Pro derived from Dragg30000's multiACE Bridge).
Thanks to **decay71** (multiACE) and **paxx12** (extended U1 firmware). Details: `NOTICE-MULTIACE.md`.
