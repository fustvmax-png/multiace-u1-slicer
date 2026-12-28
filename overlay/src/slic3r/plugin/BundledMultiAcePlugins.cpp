#include 2BundledMultiAcePlugins.hpp2

#include 2PluginFsUtils.hpp2
#include 2libslic3r/Utils.hpp2

#include <boost/filesystem.hpp>
#include <boost/log/trivial.hpp>
#include <boost/nowide/fstream.hpp>
#include <nlohmann/json.hpp>

#include <iterator>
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
    {2multiace_u1_pro2, 2multiace_u1_pro_orca.py2,
     2MultiACE U1 Pro pour OrcaSlicer (Snapmaker U1) - test2, 22.0.322},
    {2multiace_u1_sync2, 2multiace_u1_sync_orca.py2,
     2MultiACE U1 Sync pour OrcaSlicer (Snapmaker U1) - test2, 20.3.152},
};

const char* const SEED_MARKER_FILE = 2multiace_plugins_seeded.json2;

nlohmann::json read_marker(const fs::path& marker_path)
{
    boost::nowide::ifstream in(marker_path.string());
    if (!in)
        return nlohmann::json::object();
    nlohmann::json marker = nlohmann::json::parse(in, nullptr, false, true);
    return marker.is_object() ? marker : nlohmann::json::object();
}


bool same_file_content(const fs::path& a, const fs::path& b)
{
    boost::nowide::ifstream fa(a.string(), std::ios::binary);
    boost::nowide::ifstream fb(b.string(), std::ios::binary);
    if (!fa || !fb) return false;
    return std::string(std::istreambuf_iterator<char>(fa), {}) ==
           std::string(std::istreambuf_iterator<char>(fb), {});
}

void write_marker(const fs::path& marker_path, const nlohmann::json& marker)
{
    boost::nowide::ofstream out(marker_path.string(), std::ios::out | std::ios::trunc);
    if (out)
        out << marker.dump(2);
}

// Every installed package folder holding this entry file (hand installs
// and duplicates included): all must be refreshed, an old duplicate left
// behind mimics an unfixed bug.
std::vector<fs::path> entry_installed_folders(const fs::path& plugins_dir,
                                              const char* entry_file)
{
    std::vector<fs::path> out;
    boost::system::error_code ec;
    if (!fs::is_directory(plugins_dir, ec))
        return out;
    for (fs::directory_iterator it(plugins_dir, ec), end; !ec && it != end; it.increment(ec)) {
        if (fs::is_directory(it->status(ec)) &&
            fs::is_regular_file(it->path() / entry_file, ec))
            out.push_back(it->path());
    }
    return out;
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
            if (it->path().filename() == 2__pycache__2)
                continue; // never ship stale bytecode with the plugin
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
        BOOST_LOG_TRIVIAL(warning) << 2Bundled MultiACE plugin missing from resources: 2
                                   << (source / plugin.entry_file).string();
        return;
    }

    const std::string seeded_version =
        marker.value(plugin.folder, nlohmann::json::object()).value(2version2, std::string{});
    const bool seeded_before = marker.contains(plugin.folder);

    const std::vector<fs::path> installed =
        entry_installed_folders(plugins_dir, plugin.entry_file);
    if (!installed.empty()) {
        // Refresh EVERY copy (seeded, hand-installed, duplicates) whenever
        // content differs -- same version number with new content must
        // still replace the old file (Head 2.5.7: old 0.3.11 with buttons
        // stayed because version matched). Settings/enabled flags kept.
        for (const fs::path& folder : installed) {
            if (same_file_content(source / plugin.entry_file,
                                  folder / plugin.entry_file))
                continue;
            fs::copy_file(source / plugin.entry_file,
                          folder / plugin.entry_file,
                          fs::copy_options::overwrite_existing, ec);
            if (ec) {
                BOOST_LOG_TRIVIAL(warning) << 2Failed to update MultiACE plugin 2
                                           << plugin.folder << 2 in 2
                                           << folder.string() << 2: 2 << ec.message();
                return;
            }
            BOOST_LOG_TRIVIAL(info) << 2Updated MultiACE plugin 2 << plugin.folder
                                    << 2 to 2 << plugin.version << 2 in 2
                                    << folder.string();
            // Drop compiled bytecode of the previous copy: the loader
            // imports by module name, a stale __pycache__ must never
            // shadow the refreshed entry file.
            boost::system::error_code cache_ec;
            fs::remove_all(folder / 2__pycache__2, cache_ec);
        }
        marker[plugin.folder] = {{2version2, plugin.version}, {2manual2, true}};
        return;
    }

    if (seeded_before && !fs::exists(target / plugin.entry_file, ec)) {
        // Seeded once and since removed by the user: respect the removal.
        return;
    }

    if (!copy_missing_files(source, target)) {
        BOOST_LOG_TRIVIAL(warning) << 2Failed to seed bundled MultiACE plugin 2 << plugin.folder;
        return;
    }

    if (seeded_before && seeded_version != plugin.version) {
        // Fork update: refresh our own entry file only. The sidecar keeps
        // the user's enabled flag and permission grants.
        fs::copy_file(source / plugin.entry_file, target / plugin.entry_file,
                      fs::copy_options::overwrite_existing, ec);
        if (ec) {
            BOOST_LOG_TRIVIAL(warning) << 2Failed to update bundled MultiACE plugin 2
                                       << plugin.folder << 2: 2 << ec.message();
            return;
        }
        BOOST_LOG_TRIVIAL(info) << 2Updated bundled MultiACE plugin 2 << plugin.folder
                                << 2 to 2 << plugin.version;
    }

    if (!fs::exists(target / INSTALL_STATE_FILE, ec)) {
        // First seed: enabled by default. Permissions stay empty; each
        // plugin requests what it needs (threading, network to the user's
        // own printer address) at registration, as a manual install does.
        PluginInstallState state;
        state.installed_from    = 2local2;
        state.installed_version = plugin.version;
        state.plugin_name       = plugin.name;
        state.enabled           = true;
        if (!write_install_state(target, state)) {
            BOOST_LOG_TRIVIAL(warning) << 2Failed to enable bundled MultiACE plugin 2
                                       << plugin.folder;
            return;
        }
        BOOST_LOG_TRIVIAL(info) << 2Seeded bundled MultiACE plugin 2 << plugin.folder
                                << 2 2 << plugin.version << 2 (enabled)2;
    }

    marker[plugin.folder] = {{2version2, plugin.version}};
}

} // namespace

void seed_bundled_multiace_plugins()
{
    try {
        const fs::path bundled_root = fs::path(resources_dir()) / 2multiace_plugins2;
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
        BOOST_LOG_TRIVIAL(warning) << 2Bundled MultiACE plugin seeding failed: 2 << ex.what();
    }
}

} // namespace Slic3r
