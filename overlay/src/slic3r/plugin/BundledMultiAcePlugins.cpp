#include "BundledMultiAcePlugins.hpp"

#include "PluginFsUtils.hpp"
#include "libslic3r/Utils.hpp"

#include <boost/filesystem.hpp>
#include <boost/log/trivial.hpp>
#include <boost/nowide/fstream.hpp>
#include <nlohmann/json.hpp>

#include <string>
#include <vector>

namespace Slic3r {
namespace {

namespace fs = boost::filesystem;

struct BundledPlugin {
    const char* folder;     // package folder, in resources and in orca_plugins
    const char* entry_file; // the single .py entry of the package
    const char* name;       // display name from the plugin header
    const char* version;    // version from the plugin header
};

// Keep in sync with resources/multiace_plugins/<folder>/<entry_file>.
constexpr BundledPlugin BUNDLED_PLUGINS[] = {
    {"multiace_u1_pro", "multiace_u1_pro_orca.py",
     "MultiACE U1 Pro pour OrcaSlicer (Snapmaker U1) - test", "2.0.28"},
    {"multiace_u1_sync", "multiace_u1_sync_orca.py",
     "MultiACE U1 Sync pour OrcaSlicer (Snapmaker U1) - test", "0.3.13"},
};

const char* const SEED_MARKER_FILE = "multiace_plugins_seeded.json";

nlohmann::json read_marker(const fs::path& marker_path)
{
    boost::nowide::ifstream in(marker_path.string());
    if (!in)
        return nlohmann::json::object();
    nlohmann::json marker = nlohmann::json::parse(in, nullptr, false, true);
    return marker.is_object() ? marker : nlohmann::json::object();
}

void write_marker(const fs::path& marker_path, const nlohmann::json& marker)
{
    boost::nowide::ofstream out(marker_path.string(), std::ios::out | std::ios::trunc);
    if (out)
        out << marker.dump(2);
}

// True when some installed package folder already holds this entry file:
// the user installed the plugin by hand and that copy must stay the only one.
bool entry_already_installed(const fs::path& plugins_dir, const char* entry_file,
                             const fs::path& own_folder)
{
    boost::system::error_code ec;
    if (!fs::is_directory(plugins_dir, ec))
        return false;
    for (fs::directory_iterator it(plugins_dir, ec), end; !ec && it != end; it.increment(ec)) {
        if (!fs::is_directory(it->status(ec)) || it->path() == own_folder)
            continue;
        if (fs::is_regular_file(it->path() / entry_file, ec))
            return true;
    }
    return false;
}

// Copies every file of the bundled package that is missing in the target
// folder. Existing files are never overwritten here.
bool copy_missing_files(const fs::path& from, const fs::path& to)
{
    boost::system::error_code ec;
    fs::create_directories(to, ec);
    bool ok = fs::is_directory(to, ec);
    for (fs::directory_iterator it(from, ec), end; ok && !ec && it != end; it.increment(ec)) {
        const fs::path target = to / it->path().filename();
        if (fs::is_regular_file(it->status(ec))) {
            if (it->path().filename() == INSTALL_STATE_FILE)
                continue; // the sidecar is written by seed_one, never shipped
            if (!fs::exists(target, ec)) {
                fs::copy_file(it->path(), target, ec);
                ok = !ec;
            }
        } else if (fs::is_directory(it->status(ec))) {
            ok = copy_missing_files(it->path(), target);
        }
    }
    return ok;
}

void seed_one(const BundledPlugin& plugin, const fs::path& bundled_root,
              const fs::path& plugins_dir, nlohmann::json& marker)
{
    const fs::path source = bundled_root / plugin.folder;
    const fs::path target = plugins_dir / plugin.folder;
    boost::system::error_code ec;
    if (!fs::is_regular_file(source / plugin.entry_file, ec)) {
        BOOST_LOG_TRIVIAL(warning) << "Bundled MultiACE plugin missing from resources: "
                                   << (source / plugin.entry_file).string();
        return;
    }

    const std::string seeded_version =
        marker.value(plugin.folder, nlohmann::json::object()).value("version", std::string{});
    const bool seeded_before = marker.contains(plugin.folder);

    if (entry_already_installed(plugins_dir, plugin.entry_file, target)) {
        BOOST_LOG_TRIVIAL(info) << "Bundled MultiACE plugin " << plugin.folder
                                << " already installed by hand, keeping that copy";
        marker[plugin.folder] = {{"version", plugin.version}, {"manual", true}};
        return;
    }

    if (seeded_before && !fs::exists(target / plugin.entry_file, ec)) {
        // Seeded once and since removed by the user: respect the removal.
        return;
    }

    if (!copy_missing_files(source, target)) {
        BOOST_LOG_TRIVIAL(warning) << "Failed to seed bundled MultiACE plugin " << plugin.folder;
        return;
    }

    if (seeded_before && seeded_version != plugin.version) {
        // Fork update: refresh our own entry file only. The sidecar keeps
        // the user's enabled flag and permission grants.
        fs::copy_file(source / plugin.entry_file, target / plugin.entry_file,
                      fs::copy_options::overwrite_existing, ec);
        if (ec) {
            BOOST_LOG_TRIVIAL(warning) << "Failed to update bundled MultiACE plugin "
                                       << plugin.folder << ": " << ec.message();
            return;
        }
        BOOST_LOG_TRIVIAL(info) << "Updated bundled MultiACE plugin " << plugin.folder
                                << " to " << plugin.version;
    }

    if (!fs::exists(target / INSTALL_STATE_FILE, ec)) {
        // First seed: enabled by default. Permissions stay empty; each
        // plugin requests what it needs (threading, network to the user's
        // own printer address) at registration, as a manual install does.
        PluginInstallState state;
        state.installed_from    = "local";
        state.installed_version = plugin.version;
        state.plugin_name       = plugin.name;
        state.enabled           = true;
        if (!write_install_state(target, state)) {
            BOOST_LOG_TRIVIAL(warning) << "Failed to enable bundled MultiACE plugin "
                                       << plugin.folder;
            return;
        }
        BOOST_LOG_TRIVIAL(info) << "Seeded bundled MultiACE plugin " << plugin.folder
                                << " " << plugin.version << " (enabled)";
    }

    marker[plugin.folder] = {{"version", plugin.version}};
}

} // namespace

void seed_bundled_multiace_plugins()
{
    try {
        const fs::path bundled_root = fs::path(resources_dir()) / "multiace_plugins";
        const fs::path plugins_dir  = fs::path(get_orca_plugins_dir());
        const fs::path marker_path  = fs::path(data_dir()) / SEED_MARKER_FILE;

        boost::system::error_code ec;
        fs::create_directories(plugins_dir, ec);

        nlohmann::json marker = read_marker(marker_path);
        for (const BundledPlugin& plugin : BUNDLED_PLUGINS)
            seed_one(plugin, bundled_root, plugins_dir, marker);
        write_marker(marker_path, marker);
    } catch (const std::exception& ex) {
        // Seeding must never block startup: the plugins can still be
        // installed by hand from the resources folder.
        BOOST_LOG_TRIVIAL(warning) << "Bundled MultiACE plugin seeding failed: " << ex.what();
    }
}

} // namespace Slic3r
