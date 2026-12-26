#pragma once

namespace Slic3r {

// Seeds the MultiACE plugins bundled with this fork
// (resources/multiace_plugins/) into {data_dir}/orca_plugins/, enabled by
// default, before plugin discovery runs.
//
// The plugin loader only discovers packages under {data_dir}/orca_plugins
// (see get_plugin_directories), and a package without a .install_state.json
// sidecar is never auto-loaded, so seeding = copy once + sidecar with
// enabled=true. Rules that keep exactly one copy and never fight the user:
//  - a package whose entry file already exists in any installed plugin
//    folder is skipped (a manual install always wins);
//  - each bundled package is seeded once: a marker file in data_dir
//    records the seeded version, so deleting or disabling the plugin is
//    respected on later starts;
//  - when the bundled version changes, only the entry file of our own
//    seeded folder is refreshed; the sidecar (enabled flag, permissions,
//    capability choices) and every other file are left untouched;
//  - plugin settings folders are never touched.
void seed_bundled_multiace_plugins();

} // namespace Slic3r
