# Notices and credits — MultiACE U1 Slicer (unofficial fork)

This is an **unofficial** fork. It is not affiliated with, endorsed by, or
supported by Snapmaker, Anycubic, Bambu Lab, or the OrcaSlicer project.
It is built for Snapmaker U1 printers running the multiACE service; nothing here
modifies printer firmware or multiACE settings (the slicer only reads
`GET /multiace/api/state`).

## Components and licences

- **OrcaSlicer 2.5.4** (SoftFever and contributors) — the base slicer,
  including its printer profiles (Snapmaker U1 profile included).
  GNU Affero General Public License v3.0; see `LICENSE.txt`.
  Fork modifications are marked in the source (search for "MultiACE" /
  "fork" comments) and listed in `README-MULTIACE.md`.
- **MultiACE U1 Pro** plugin (`resources/multiace_plugins/multiace_u1_pro/`,
  version 2.0.28) by **fustvmax-png**, derived from **multiACE Bridge**
  0.71.2 by **Dragg30000**. GNU General Public License v3.0; see the
  `LICENSE` file in that folder.
- **MultiACE U1 Sync** plugin (`resources/multiace_plugins/multiace_u1_sync/`,
  version 0.3.9) by **fustvmax-png**. GNU General Public License v3.0;
  see the `LICENSE` file in that folder.
- **multiACE** by **decay71** and contributors — the printer-side service
  this fork talks to. Not included here; this fork is only a client.
  Thanks also to **paxx12** and contributors for the extended U1 firmware
  multiACE runs on.
- **Fonts** embedded in the MultiACE U1 Pro plugin (modified Hubot Sans /
  Mona Sans, renamed) — SIL Open Font License 1.1; see `OFL.txt` in the
  plugin folder.
- **Snorca-MultiAce** (Mnemonic3D) was read as a reference for behaviour
  only. **No Snorca code is included in this fork**; the native colour
  sync was rewritten from our own MultiACE U1 Sync plugin and the
  documented multiACE state format.

## Licence combination

OrcaSlicer is AGPL-3.0 and the bundled plugins are GPL-3.0. GPL-3.0
section 13 permits combining GPL-3.0 code with AGPL-3.0 code; the combined
work is then distributed under the AGPL terms, with corresponding source
available and all copyright notices kept. This note is not legal advice.
