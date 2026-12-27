# /// script
# requires-python = ">=3.12"
#
# [tool.orcaslicer.plugin]
# name = "MultiACE U1 Sync pour OrcaSlicer (Snapmaker U1) - test"
# description = "MultiACE U1 printer agent by fustvmax-png: ACE spools in OrcaSlicer native filament AMS synchronisation (Prepare sync icon), in addition to MultiACE U1 Pro. / Agent imprimante MultiACE U1 par fustvmax-png : les bobines ACE dans la synchronisation filament AMS native d'OrcaSlicer (icone synchro de Preparer), en plus de MultiACE U1 Pro."
# author = "fustvmax-png"
# version = "0.3.15"
# ///
"""MultiACE U1 Sync 0.3.9-test : synchronisation comme la video.

utilisateur, 2026-12-25 18h15 (video) : dans Preparer, il clique
l'icone de synchronisation a cote de Filament, la fenetre native
"Synchroniser les informations de filament AMS" s'ouvre, mais elle
ne montre que les 4 tetes (AMS Lite A1-A4), pas ses 2 ACE (8
bobines, panneau a droite de la video). 18h25 : le plugin compagnon
0.1.x (onglet, assistant PowerShell, fermeture d'Orca, copie de
projet) "sert pas a se que je veut faire" ; "refait un truc comme
je tes demande dans ma video".

0.2.0 refait donc la synchronisation par la vraie voie d'Orca :
un agent imprimante (orca.printer_agent.PrinterAgentBase,
id multiace_u1, nom "MultiACE U1"). Quand utilisateur clique l'icone
synchro de Preparer, Orca appelle fetch_filament_info() ; l'agent
lit l'etat multiACE (lecture seule, aucun reglage de decay71
touche), envoie les plateaux ACE au format AMS (Multi : ACE 1 ->
unite 0, ACE 2 -> unite 1 ; Head : voies par tete T1..T4,
chargeur d'origine compris), et c'est Orca lui-meme qui ouvre sa
fenetre avec les ACE et synchronise Preparer (Ajouter / Fusionner).
Aucun assistant, aucune fermeture, aucune copie, aucune conf
patchee, aucune permission process.

L'agent remplace l'agent Snapmaker pour le preset choisi : il
assure donc aussi connexion, etat Device (Moonraker, leger),
envoi et impression par Moonraker, commandes pause/reprendre/
arret et G-code. Retour arriere : remettre l'agent Snapmaker dans
les reglages imprimante. Le plugin principal MultiACE U1 Pro ne
change pas (Preflight, panneau ACE, sechage, Live) ; sa synchro
auto est coupee pour ne pas se battre avec la native, tous ses
autres reglages gardes.

Activation une fois : Preferences -> Developpeur -> Fonctions
experimentales -> Utiliser les agents imprimante ; puis reglages
imprimante (mode Avance) -> Informations de base -> Avance ->
Agent imprimante : MultiACE U1. Si l'onglet Appareil montre
Bambu Lab / "Pas d'imprimante", l'agent n'est pas encore actif ou
pas encore choisi : ne pas connecter la U1 la, suivre les etapes
de l'onglet MultiACE Sync, qui affiche l'agent reel du profil.
0.2.1 : connexion verifiee sur la vraie U1 (adresse du profil ou
adresse deja configuree dans MultiACE U1 Pro / Bridge), jamais un
faux "connecte" Bambu.
0.2.3 (capture utilisateur 19h01 : "Ce controle n'est pas pris en
charge sur cette imprimante") : les controles Orca de l'agent
sont implementes et traduits en vraies commandes U1/Moonraker
au lieu de repondre -7010 (non pris en charge) : mouvements,
maison, temperatures, ventilateur, lumiere, vitesse, camera
snapshot, rafraichir/selecter/calibrer ACE, et les commandes
JSON Bambu des namespaces print/system/info/pushing/camera.
0.2.2 (utilisateur 18h51 "pareil", 18h56 "Une solution") : le choix
manuel de l'agent dans le profil etait l'etape qui bloquait.
Ancien bouton d'activation (retire en 0.3.11) :
U1 verifiee d'abord (lecture ACE reelle), puis le plugin regle
lui-meme le profil imprimante courant par l'API Orca
(printer_agent=multiace_u1 + adresse U1 verifiee), comme une
modification faite a la main, profil marque modifie a enregistrer.
Il ne reste qu'un seul reglage qu'Orca ne laisse pas toucher par
plugin : la case experimentale "Utiliser les agents imprimante"
(preferences, config applicative bloquee par l'audit plugin).
Diagnostic exact dans l'onglet : profil regle ou non, agent
reellement actif dans Orca ou non (callbacks recus), donc on sait
lequel des deux reglages manque au lieu de "pareil". Charge AMS
alignee sur l'agent Moonraker d'Orca (plus de remain=-1 ni de
drapeaux en trop), dev_id coherent annonce/connexion/messages.
0.3.1 (capture utilisateur 2026-12-25 20h14) : agent actif et
fetch_filament_info appele avec 8 voies, mais erreurs repetees
"request_permissions() called outside plugin discovery context".
Cause : le plugin redemandait la permission dans connect/lecture/
activation, hors register_capabilities, et essayait la cle legacy
"network" avant "network_http". Correction selon docs officielles
Orca : declaration unique pendant register_capabilities seulement,
pour toutes les adresses U1 deja connues (reglages ce plugin,
MultiACE U1 Pro, Bridge, profil), en network_http + network_socket
+ threading. Aucun appel hors decouverte. Nouvelle adresse saisie
apres chargement : enregistree, redemarrage Orca demande pour la
declarer et faire afficher l'autorisation au chargement.
Diagnostic deduplique, sans adresse affichee.
0.3.2 (capture utilisateur 2026-12-25 20h20) : le diagnostic
montrait encore, en boucle et avec l'ancienne cle legacy, des
erreurs que la 0.3.1 ne peut pas produire ainsi ; un ancien
exemplaire etait donc probablement encore charge, ou la 0.3.1
pas rechargee. Version affichee en gros dans l'onglet et dans
chaque ligne de diagnostic, detection d'enregistrement en
double dans le meme Orca, cle legacy retiree du code, machine
annoncee/choisie/connectee diagnostiquee sans adresse, et
Appareil explique honnetement : l'interface native d'Orca
reste une coquille de style Bambu (HMS, camera, N/A tant que
l'etat n'arrive pas, plug-in reseau v00.00.00.00 attendu pour
un agent Python), la priorite est la synchro Preparer.
0.3.3 (captures utilisateur 2026-12-25 20h27) : agent actif,
machine choisie/connectee et fetch_filament_info appele avec
8 voies, mais la fenetre Preparer dit encore aucun filament.
Code officiel Orca relu : en mode Pull, la fenetre lit la liste
juste apres le retour de fetch, alors qu'un message local_message
Python est traite en CallAfter, donc trop tard pour ce clic ;
les agents integres parsent l'AMS directement et synchroniquement.
De plus notre etat etait un message diff msg=1 sans base complete
(diff2all peut le rejeter avant le parsing AMS), sans printer_type
ni version, et le polling envoyait ensuite des etats sans AMS.
Correction : mode Subscription officiel (Orca recharge la liste
a chaque message LAN de la machine choisie), etat complet msg=0
pousse des la connexion et a chaque polling avec l'AMS en cache,
payload aligne Moonraker officiel (cols/ctype, display_name
ACE 1/ACE 2, calibrate_remain_flag, poids si connu), printer_type
et version ota. Diagnostic fetch/push precis sans adresse.
0.3.4 (retour utilisateur 2026-12-25 20h37 : "Rien se passe quand
je clic dessus") : en 0.3.3 Subscription, l'etat complet ACE
etait bien pousse (2 unites, 8 plateaux, bits 3/FF) mais le
clic icone synchro ne declenchait ni fetch ni fenetre. Docs et
code officiels Orca : Subscription recharge la liste a chaque
message LAN, Pull appelle fetch_filament_info au clic ; les
agents integres Moonraker/Snapmaker sont en Pull. Correction :
retour Pull (clic = fetch + fenetre native) EN GARDANT l'etat
complet msg=0 pousse des la connexion et a chaque polling,
donc la liste ACE est deja parsee par Orca avant le clic et
fetch repond depuis le cache frais sans attendre le reseau.
Champs d'etat completes pour is_info_ready / dialogue :
sdcard present (stockage virtuel Moonraker), version ota avec
sn generique, tray_now/tray_tar inconnus = 255, plateaux lus,
tray_sub_brands present meme vide. Instructions : section
Filament ouverte dans Preparer avant le clic.
0.3.5 (captures utilisateur 2026-12-25 20h42-20h43) : Appareil
parse bien l'etat agent (camera U1 reelle, temperatures,
progression/couche impression, diagramme AMS), donc machine
choisie/connectee et local_message fonctionnent ; mais le clic
Preparer ne rappelle toujours pas fetch_filament_info, et le
diagramme ne montre que A1-A4 + Ext au lieu de ACE 1 + ACE 2.
Cause payload : info="0002" = type AMS_LITE (DevFilaSystemParser
type bits 0-3, extruder bits 8-11), un seul boitier dans
l'interface Orca. Correction : info="0001" = AMS standard
multi-boitiers, ACE 1 = A, ACE 2 = B, bits 3/FF inchanges.
Le clic natif reste garde (Pull + etat complet), mais l'API
agent Python ne peut pas forcer Orca a l'appeler : ajout dans
l'onglet Sync d'un gros bouton direct qui applique les voies
selon installation via l'API preset officielle
(begin_update slot + preset matiere/marque), relit noms/couleurs
apres ecriture et dit honnetement ce qui est applique ou refuse
par l'API. Emplacements
hors ACE intacts et verifies, voies vides sans couleur inventee.
0.3.6 (test reel utilisateur 2026-12-25 20h48) : bouton direct
6/8 presets, 0 couleur exacte. Erreurs exactes : tx.set
"filament_colour" refuse (Unknown filament preset setting) et
preset Bambu PLA Basic @System non offert par le selecteur du
slot Snapmaker U1. Cause : filament_colour est la couleur du
projet/emplacement, pas un reglage de preset ; le reglage preset
est default_filament_colour, et l'API plugin ne sait pas ecrire
directement la couleur d'emplacement. Correction : parents
filtres compatibles/visibles seulement (jamais Bambu @System sur
U1), presets MultiACE distincts par voie dans le bundle local
officiel Orca (user/<compte>/_local/multiace-u1-sync/filament),
chacun heritant du parent compatible et portant
default_filament_colour exact, reload_local, assignation par
begin_update, relecture noms/couleurs, nouvel essai parent ->
preset MultiACE si la couleur d'emplacement n'a pas suivi.
Compte rendu court, hors ACE intact verifie.
0.3.7 (utilisateur 2026-12-25 20h56-20h57) : la touche native
synchro doit fonctionner, et le bouton direct ne doit pas etre
un "leurre d'ecriture" : en 0.3.6 les noms/presets/carres
changeaient mais les badges numeros 1-8 gardaient les anciennes
couleurs projet. Code officiel Orca relu : la couleur projet
est project_config.filament_colour ; l'outil officiel plugin
loutil suppose filament_set_colour lecrit comme le
bouton couleur du slot (sync_colour_config + evenement), et
"filament_list" la relit depuis project_config. Le bouton
direct assigne donc toujours les presets MultiACE compatibles,
puis ecrit chaque couleur projet par cet outil, relit
filament_list et ne dit reussi que si la couleur projet relue
est exacte 8/8, hors ACE intact ; refus outil/permission =
echec honnete, jamais un carre preset pris pour la couleur
projet. Permission tools declaree dans register_capabilities.
Touche native : diagnostic date fetch recu/non, version Orca,
machine selectionnee par Orca (agent/connectee) sans adresse ;
plateau vide = Orca applique directement sans fenetre, objet
sur le plateau = fenetre ACE 1/ACE 2 puis Ajouter.
0.3.8 (utilisateur 2026-12-25 21h09, "Non") : enregistrement
Sync vu 2 fois meme version, synchro directe 8/8 presets mais
0/8 couleurs projet, erreurs repetees module orca.host has no
attribute tools, touche native aucun fetch. Verification
Orca 2.5.4 exacte (source v2.5.4) : aucun orca.host.tools,
aucun setter couleur projet dans les bindings host ; l'API
plugin 2.5 assigne un preset a un emplacement existant mais
ne sait pas ecrire la couleur d'emplacement/projet. Seule la
synchro AMS native (Sidebar::sync_ams_list ->
load_ams_list -> build_filament_ams_list -> Pull
fetch_filament_info -> SyncAmsInfoDialog -> preset_bundle
sync_ams_list) ecrit project_config.filament_colour.
Correction : outil inexistant supprime, bouton direct honnete
presets seulement + renvoi touche native, doublon
d'enregistrement bloque (premier exemplaire seul enregistre
page/agent, sinon fetch sur l'autre copie invisible ici),
diagnostic mode Pull demande par Orca au clic.
0.3.9 (captures utilisateur 2026-12-25 21h16) : plus de doublon,
etat complet ACE 2 unites/8 plateaux bits 3/FF, machine
selectionnee multiace_u1 connectee/en ligne, mais touche native
aucun fetch et couleurs projet 0/8. Code Orca 2.5.4 exact :
get_filament_sync_mode est aussi demande au chargement pour
afficher le bouton, ce n'est pas une preuve de clic ; si le
handler tourne avec machine selectionnee et agent Pull, fetch
est appele avant tout controle modele/dialogue. Correction
plugin : identite dev_id canonique print_host+printhost_port
partout (annonce dev_ip, selection, connexion, etat, fetch),
adoption de l'identite donnee par Orca au lieu de garder
l'ancienne, activation qui regle print_host/printhost_port
sans port perime, diagnostic Pull/fetch date et compte avec
raison probable, bouton Actualiser le diagnostic apres clic,
etat device 4 extrudeurs/buses selon diametres du profil.
Plugin non officiel, GPL-3.0, rien publie avant test reel.
"""

import hashlib
import json
import os
import re
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

import orca

VERSION = "0.3.15-test"
TAB_NAME = "MultiACE Sync"
TIMEOUT = 8
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_STOP = threading.Event()
_AGENT_LIVE = {"live": False, "connected": False, "fetched": False,
               "registered": False, "register_error": "",
               "selected_machine": "", "machine_name": "",
               "model_id": "snapmaker-snapmaker-u1",
               "connection": "pas encore demandée par Orca",
               "duplicate_warning": "", "last_push": "",
               "last_fetch": "", "last_direct": "",
               "last_fetch_at": 0.0, "last_push_at": 0.0,
               "orca_version": "", "selected_printer": "",
               "pull_calls": 0, "last_pull_at": 0.0,
               "fetch_calls": 0, "identity": "",
               "nozzle_diameters": []}
_STORAGE_CACHE = None
_EVENTS = []
_EVENTS_LOCK = threading.Lock()
_EVENT_LAST = {}
_DECLARED_HOSTS = set()


def note_event(text):
    """Diagnostic visible, sans spam : meme message au plus 1/min."""
    text = str(text)
    now = time.time()
    with _EVENTS_LOCK:
        if now - _EVENT_LAST.get(text, 0) < 60:
            return
        _EVENT_LAST[text] = now
        if len(_EVENT_LAST) > 64:
            for key in sorted(_EVENT_LAST, key=_EVENT_LAST.get)[:-32]:
                del _EVENT_LAST[key]
        _EVENTS.append("[%s] %s %s" % (
            VERSION, time.strftime("%H:%M:%S"), text))
        del _EVENTS[:-12]

def _detect_duplicate_registration():
    """Detecte un second exemplaire Sync charge dans le meme Orca.

    Les copies du plugin sont des modules distincts mais partagent
    l'objet orca du processus : un marqueur dessus voit donc un
    ancien exemplaire encore actif (capture 20h20 : erreurs en
    boucle impossibles pour la version corrigee). Un simple
    rechargement peut aussi le declencher : message prudent,
    jamais d'accusation, et aucun blocage.
    """
    try:
        seen = getattr(orca, "_multiace_u1_sync_registrations", None)
        if not isinstance(seen, list):
            seen = []
            setattr(orca, "_multiace_u1_sync_registrations", seen)
        seen.append(VERSION)
        if len(seen) > 1:
            warning = (
                "⚠ Enregistrement Sync vu %d fois dans cet Orca "
                "(versions : %s). Un ancien exemplaire est peut-être "
                "encore actif : garde une seule copie MultiACE U1 "
                "Sync dans Plugins (version %s)."
                % (len(seen), ", ".join(seen), VERSION))
            _AGENT_LIVE["duplicate_warning"] = warning
            note_event(warning)
            return warning
    except Exception:
        pass
    return ""


def _machine_diag(selected=None, name="", connection=None):
    """Diagnostic machine sans jamais afficher d'adresse/dev_id brut."""
    if selected:
        _AGENT_LIVE["selected_machine"] = "oui"
    elif selected == "":
        _AGENT_LIVE["selected_machine"] = "non"
    if name:
        _AGENT_LIVE["machine_name"] = str(name)
    if connection:
        _AGENT_LIVE["connection"] = str(connection)


def _capture_host_diag():
    """Version Orca + machine selectionnee, sans adresse.

    app_info()/selected_printer() sont fil-interface seulement
    dans le code officiel : on les tente depuis l'onglet (on_load/
    on_message/register), jamais depuis un worker, et un refus
    laisse simplement le diagnostic precedent. C'est ce qui
    distingue, au clic natif, "aucune machine selectionnee dans
    DeviceManager" (retour silencieux d'Orca, aucun fetch) de
    "machine choisie/connectee mais fetch non appele".
    """
    try:
        info = orca.host.app_info()
        if isinstance(info, dict) and info.get("version"):
            _AGENT_LIVE["orca_version"] = str(info["version"])[:40]
    except Exception:
        pass
    try:
        bundle = orca.host.preset_bundle()
        raw = bundle.full_config_value("nozzle_diameter")
        vals = raw if isinstance(raw, (list, tuple)) else str(raw or "").split(";")
        diameters = []
        for value in vals:
            try:
                diameters.append(float(str(value).strip().strip('"')))
            except ValueError:
                pass
        if diameters:
            _AGENT_LIVE["nozzle_diameters"] = diameters[:4]
    except Exception:
        pass
    try:
        printer = orca.host.selected_printer()
    except Exception:
        return
    if printer is None:
        _AGENT_LIVE["selected_printer"] = (
            "aucune machine sélectionnée dans Orca")
        return
    if isinstance(printer, dict):
        _AGENT_LIVE["selected_printer"] = (
            "agent %s · %s · %s · en ligne %s"
            % (printer.get("agent") or "?",
               "connectée" if printer.get("connected")
               else "non connectée",
               printer.get("connection") or "lien ?",
               "oui" if printer.get("online") else "non"))


def _native_hint():
    """Ce que le dernier clic natif prouve, en clair."""
    fetched_at = float(_AGENT_LIVE.get("last_fetch_at") or 0)
    if fetched_at:
        age = max(0, int(time.time() - fetched_at))
        return ("Touche native : fetch reçu par l'agent il y a "
                "%d s. Orca doit alors montrer la fenêtre ACE 1/"
                "ACE 2 (objet sur le plateau, puis Ajouter) ou "
                "appliquer directement sans fenêtre (plateau "
                "vide) : vérifie les badges numéros 1-8 et "
                "l'objet aux vraies couleurs ACE, filament 9 "
                "intact." % age)
    selected = _AGENT_LIVE.get("selected_printer") or ""
    pull_calls = int(_AGENT_LIVE.get("pull_calls") or 0)
    pull_at = float(_AGENT_LIVE.get("last_pull_at") or 0)
    pull_note = ""
    if pull_calls:
        pull_note = (" Mode Pull demandé par Orca %d fois, "
                     "dernière il y a %d s : au chargement cela "
                     "sert aussi à afficher le bouton, ce n'est "
                     "pas une preuve de clic."
                     % (pull_calls,
                        max(0, int(time.time() - pull_at))))
    if "aucune machine" in selected:
        return ("Synchro : icône Préparer (native, invisible ici), et Orca n'a "
                "aucune machine sélectionnée : le clic retourne "
                "en silence avant fetch. Onglet Appareil, choisis "
                "Snapmaker U1 MultiACE, reviens ici vérifier "
                "« machine sélectionnée », puis Préparer → icône "
                "synchro." + pull_note)
    if selected and "multiace_u1" not in selected:
        return ("Synchro : icône Préparer (native, invisible ici), machine "
                "sélectionnée par Orca = %s, pas MultiACE U1. "
                "Choisis Snapmaker U1 MultiACE dans Appareil, "
                "puis Préparer → icône synchro." % selected
                + pull_note)
    if selected and "non connectée" in selected:
        return ("Synchro : icône Préparer (native, invisible ici), machine "
                "MultiACE U1 sélectionnée mais non connectée "
                "dans Orca. Attends l'état complet ACE envoyé "
                "ci-dessus, puis Préparer → icône synchro."
                + pull_note)
    if selected:
        return ("Synchro : icône Préparer (native, invisible ici), alors que la "
                "machine MultiACE U1 est sélectionnée/connectée. "
                "Dans Orca 2.5.4, si le clic atteint le bouton "
                "avec cette machine et l'agent Pull, fetch est "
                "appelé avant la fenêtre : raison probable = "
                "clic non reçu par ce bouton (icône grisée "
                "pendant un tranchage en arrière-plan, section "
                "Filament fermée, autre icône) ou machine/agent "
                "changé au moment du clic. Mets un objet sur le "
                "plateau, ouvre Filament, attends la fin du "
                "tranchage, clique l'icône synchro, puis reviens "
                "et clique « Actualiser le diagnostic après "
                "clic »." + pull_note)
    return ("Synchro : icône Préparer (native, invisible ici) pour l'instant. "
            "Après le clic icône synchro dans Préparer, reviens "
            "ici et clique « Actualiser le diagnostic après "
            "clic » : si aucun fetch daté n'apparaît, Orca n'a "
            "pas appelé l'agent (capture cet onglet + Préparer "
            "section Filament ouverte) ; le bouton direct "
            "ci-dessous reste le secours." + pull_note)


ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="8" width="56" height="48" rx="10" fill="#06281f" stroke="#10b981" stroke-width="3"/>
<circle cx="20" cy="24" r="7" fill="#f2c94c"/><circle cx="44" cy="24" r="7" fill="#56ccf2"/>
<circle cx="20" cy="43" r="7" fill="#eb5757"/><circle cx="44" cy="43" r="7" fill="#bb6bd9"/>
<path d="M27 24h10M27 43h10" stroke="#e9ecef" stroke-width="3" stroke-linecap="round"/>
</svg>"""


def storage_dir():
    global _STORAGE_CACHE
    if _STORAGE_CACHE is None:
        path = orca.host.plugin.storage()
        if not path:
            raise RuntimeError("dossier de stockage du plugin indisponible")
        os.makedirs(path, exist_ok=True)
        _STORAGE_CACHE = path
    return _STORAGE_CACHE


def data_dir():
    """Dossier de donnees OrcaSlicer (celui qui contient OrcaSlicer.conf)."""
    candidates = []
    try:
        candidates.append(os.path.abspath(__file__))
    except Exception:
        pass
    try:
        candidates.append(storage_dir())
    except Exception:
        pass
    for base in candidates:
        parts = base.replace("\\", "/").split("/")
        if "orca_plugins" in parts:
            return os.path.normpath(
                "/".join(parts[:parts.index("orca_plugins")]) or "/")
    fallbacks = []
    if os.environ.get("APPDATA"):
        fallbacks.append(os.path.join(os.environ["APPDATA"], "OrcaSlicer"))
    fallbacks.append(os.path.expanduser("~/.config/OrcaSlicer"))
    fallbacks.append(os.path.expanduser(
        "~/Library/Application Support/OrcaSlicer"))
    for path in fallbacks:
        if os.path.isfile(os.path.join(path, "OrcaSlicer.conf")):
            return path
    raise RuntimeError("dossier de donnees d'OrcaSlicer introuvable")


def sync_dir():
    path = os.path.normpath(
        os.path.join(data_dir(), "multiace_u1_sync"))
    os.makedirs(path, exist_ok=True)
    return path


def _path(name):
    return os.path.join(sync_dir(), name)


def write_json_atomic(path, value):
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", suffix=".json", dir=folder)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(value, f, ensure_ascii=False, indent=1)
            f.write("\n")
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def read_json(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def log_event(message):
    try:
        with open(_path("sync.log"), "a", encoding="utf-8") as f:
            f.write("%s %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"),
                                 message))
    except Exception:
        pass


def log_tail(lines=14):
    try:
        with open(_path("sync.log"), encoding="utf-8",
                  errors="replace") as f:
            return "".join(f.readlines()[-lines:]).strip()
    except Exception:
        return ""


def normalize_host(text):
    text = str(text or "").strip().strip('"')
    if not text or re.search(r"[\x00-\x20\x7f]", text):
        return ""
    if "://" not in text:
        text = "http://" + text
    try:
        parts = urllib.parse.urlsplit(text)
        host, port = parts.hostname or "", parts.port
    except ValueError:
        return ""
    if not host or not re.fullmatch(
            r"[A-Za-z0-9.\-]+|\[[0-9A-Fa-f:]+\]|[0-9A-Fa-f:]+", host):
        return ""
    if ":" in host and not host.startswith("["):
        host = "[" + host + "]"
    return host + (":%d" % port if port and port != 80 else "")


def origin_of(host):
    return "http://" + host if host else ""


def _settings_host(folder):
    data = read_json(os.path.join(data_dir(), folder, "settings.json"))
    host = normalize_host(data.get("host"))
    if host:
        return host
    for printer in data.get("printers") or []:
        if isinstance(printer, dict):
            host = normalize_host(printer.get("host"))
            if host:
                return host
    return ""


def preset_host():
    try:
        bundle = orca.host.preset_bundle()
        preset = bundle.current_printer_preset()
        return normalize_host(
            preset.config_value("print_host")
            or bundle.full_config_value("print_host") or "")
    except Exception:
        return ""


def _split_host_port(host):
    host = normalize_host(host)
    if not host:
        return "", ""
    if host.startswith("["):
        end = host.find("]")
        if end > 0 and host[end + 1:end + 2] == ":":
            return host[:end + 1], host[end + 2:]
        return host, ""
    if host.count(":") == 1:
        name, port = host.rsplit(":", 1)
        if port.isdigit():
            return name, port
    return host, ""


def dev_id_from_address(host, port=""):
    """Meme identite que MachineObject::dev_id_from_address."""
    name, inline_port = _split_host_port(host)
    if not name:
        return ""
    chosen = str(port or "").strip() or inline_port
    return name + (":" + chosen if chosen else "")


def preset_address():
    """print_host + printhost_port du profil, identite Orca exacte."""
    try:
        bundle = orca.host.preset_bundle()
        preset = bundle.current_printer_preset()
        raw_host = preset.config_value("print_host")
        if raw_host is None or str(raw_host).strip() == "":
            raw_host = bundle.full_config_value("print_host")
        raw_port = preset.config_value("printhost_port")
        if raw_port is None or str(raw_port).strip() == "":
            raw_port = bundle.full_config_value("printhost_port")
    except Exception:
        return "", "", ""
    host = normalize_host(raw_host)
    port = str(raw_port or "").strip()
    if not port.isdigit():
        port = ""
    dev_id = dev_id_from_address(host, port)
    http_host = dev_id if port and port != "80" else _split_host_port(host)[0]
    if not http_host:
        http_host = host
    return http_host, port, dev_id


def canonical_dev_id(host):
    """Identite a annoncer/pousser pour cette U1, port compris."""
    host = normalize_host(host)
    _preset_http, _port, preset_dev = preset_address()
    if preset_dev and _split_host_port(preset_dev)[0] == _split_host_port(host)[0]:
        return preset_dev
    return dev_id_from_address(host)


def effective_host(explicit=""):
    """Adresse deja configuree : ce plugin, MultiACE U1 Pro, Bridge, profil."""
    host = normalize_host(explicit)
    if host:
        return host
    own = read_json(_path("settings.json"))
    host = normalize_host(own.get("host"))
    if host:
        return host
    for folder in ("multiace_u1_orca", "multiace_bridge"):
        host = _settings_host(folder)
        if host:
            return host
    return preset_host()


def save_own_host(host):
    data = read_json(_path("settings.json"))
    data["host"] = host
    write_json_atomic(_path("settings.json"), data)


def candidate_hosts(explicit=""):
    """Adresses U1 possibles, dans l'ordre, sans doublon.

    Orca peut appeler l'agent avec une adresse de profil vide ou
    fausse (profil copie, print_host jamais rempli : utilisateur pilote
    sa U1 depuis MultiACE U1 Pro). On essaie donc aussi l'adresse
    deja configuree dans ce plugin, MultiACE U1 Pro, Bridge, puis
    le profil, et on ne garde que celle qui repond vraiment en
    multiACE : jamais une connexion Bambu par defaut.
    """
    out = []

    def add(value):
        host = normalize_host(value)
        if host and host not in out:
            out.append(host)

    add(explicit)
    try:
        add(read_json(_path("settings.json")).get("host"))
    except Exception:
        pass
    for folder in ("multiace_u1_orca", "multiace_bridge"):
        try:
            add(_settings_host(folder))
        except Exception:
            pass
    try:
        add(preset_host())
    except Exception:
        pass
    return out


def setup_status():
    """Etat reel du profil Orca, pour dire quoi faire sans deviner.

    Capture utilisateur 2026-12-25 18h44 : onglet Appareil sur
    Bambu Lab, "Pas d'imprimante". Cela veut dire que l'agent
    MultiACE U1 n'est pas encore actif (agents imprimante
    experimentaux coupes) ou pas encore choisi dans le profil :
    Orca montre alors son agent Bambu par defaut. On lit le profil
    courant (lecture seule) et on affiche l'agent reel.
    """
    status = {"preset": "", "model": "", "agent": "",
              "print_host": "", "printhost_port": "",
              "host_type": "", "host": "",
              "agent_ok": False, "message": ""}
    try:
        bundle = orca.host.preset_bundle()
        preset = bundle.current_printer_preset()
        status["preset"] = str(getattr(preset, "name", "") or "")
        for key, field in (("printer_model", "model"),
                           ("printer_agent", "agent"),
                           ("host_type", "host_type"),
                           ("print_host", "print_host"),
                           ("printhost_port", "printhost_port")):
            value = preset.config_value(key)
            if value is None or str(value).strip() == "":
                value = bundle.full_config_value(key)
            status[field] = str(value or "").strip()
    except Exception:
        pass
    try:
        status["host"] = effective_host()
    except Exception:
        status["host"] = ""
    status["agent_ok"] = status["agent"] == "multiace_u1"
    status["agent_live"] = bool(_AGENT_LIVE.get("live"))
    status["agent_connected"] = bool(_AGENT_LIVE.get("connected"))
    status["agent_fetched"] = bool(_AGENT_LIVE.get("fetched"))
    status["agent_registered"] = bool(_AGENT_LIVE.get("registered"))
    status["register_error"] = _AGENT_LIVE.get("register_error", "")
    status["version"] = VERSION
    status["selected_machine"] = _AGENT_LIVE.get(
        "selected_machine", "")
    status["machine_name"] = _AGENT_LIVE.get("machine_name", "")
    status["model_id"] = _AGENT_LIVE.get("model_id", "")
    status["connection"] = _AGENT_LIVE.get("connection", "")
    status["duplicate_warning"] = _AGENT_LIVE.get(
        "duplicate_warning", "")
    status["last_push"] = _AGENT_LIVE.get("last_push", "")
    status["last_fetch"] = _AGENT_LIVE.get("last_fetch", "")
    status["last_direct"] = _AGENT_LIVE.get("last_direct", "")
    status["orca_version"] = _AGENT_LIVE.get("orca_version", "")
    status["selected_printer"] = _AGENT_LIVE.get(
        "selected_printer", "")
    status["native_hint"] = _native_hint()
    status["pull_calls"] = int(_AGENT_LIVE.get("pull_calls") or 0)
    status["fetch_calls"] = int(_AGENT_LIVE.get("fetch_calls") or 0)
    status["identity"] = _AGENT_LIVE.get("identity", "")
    with _EVENTS_LOCK:
        status["events"] = list(_EVENTS)
    # Diagnostic simple (2026-12-27) : le bouton Activer a casse
    # la selection machine chez Fabrice. Plus aucun bouton qui
    # ecrit dans le profil, plus de journal technique affiche.
    if status["duplicate_warning"]:
        status["message"] = status["duplicate_warning"]
    elif status["agent_ok"] and status["agent_live"]:
        status["message"] = (
            "Prêt ✓\n"
            "Va dans Préparer et clique l’icône synchronisation "
            "à côté de Filament.")
    elif status["agent_ok"]:
        status["message"] = (
            "Profil MultiACE U1 ✓\n"
            "Va dans Préparer et clique l’icône synchronisation "
            "à côté de Filament.")
    else:
        status["message"] = (
            "Va dans Préparer et clique l’icône synchronisation "
            "à côté de Filament.\n"
            "Si rien ne vient : Appareil → choisis Snapmaker U1 "
            "MultiACE, puis réessaie dans Préparer.")
    return status


def activate_sync(host=""):
    """Desactive le 2026-12-27 : ne touche plus jamais au profil.

    Le bouton Activer a casse la selection machine chez Fabrice.
    La synchronisation se fait uniquement par l'icone native
    dans Preparer. Fonction gardee seulement pour qu'un ancien
    message ne puisse plus rien modifier.
    """
    raise SyncError(
        "Bouton retiré : va dans Préparer et clique l’icône "
        "synchronisation à côté de Filament.")


def _slot_snapshot(bundle):
    """Noms + couleurs actuels des emplacements, lecture seule."""
    names = []
    try:
        names = [str(x or "") for x in
                 bundle.current_filament_preset_names()]
    except Exception:
        names = []
    colours = []
    try:
        raw = bundle.full_config_value("filament_colour")
        if isinstance(raw, (list, tuple)):
            colours = [str(x or "") for x in raw]
        elif raw:
            colours = [x.strip().strip('"')
                       for x in str(raw).split(";")]
    except Exception:
        colours = []
    return names, colours




DIRECT_BUNDLE_ID = "multiace-u1-sync"
DIRECT_BUNDLE_PREFIX = "_local/%s/" % DIRECT_BUNDLE_ID


def _preset_offered(preset):
    """Preset reellement offert par le selecteur du slot courant."""
    if preset is None:
        return False
    # Capture 20h48 : Bambu PLA Basic @System choisi par marque,
    # refuse par Orca car non offert sur Snapmaker U1. La
    # compatibilite/visibilite du catalogue fait foi, pas le score.
    if getattr(preset, "is_compatible", True) is False:
        return False
    if getattr(preset, "is_visible", True) is False:
        return False
    if str(getattr(preset, "bundle_id", "") or "") == DIRECT_BUNDLE_ID:
        return False
    return True


def _match_filament_preset(bundle, lane, current_name=""):
    """Parent compatible le plus proche : marque + matiere + type.

    Seuls les presets compatibles et visibles pour l'imprimante
    courante sont candidats. Repli : preset actuel du slot s'il
    est offert, sinon Generic <matiere> offert, sinon None.
    """
    material = str(lane.get("material") or "").strip()
    brand = str(lane.get("brand") or "").strip()
    subtype = str(lane.get("subtype") or "").strip()
    if not material:
        return None
    try:
        names = [str(x) for x in bundle.filaments.preset_names()]
    except Exception:
        names = []

    def norm(x):
        return re.sub(r"[^a-z0-9]+", " ",
                      str(x or "").lower()).strip()

    def preset_of(name):
        try:
            return bundle.filaments.find_preset(name)
        except Exception:
            return None

    want_mat, want_brand, want_sub = (
        norm(material), norm(brand), norm(subtype))
    best, best_score = None, -1
    for name in names:
        if name.startswith(DIRECT_BUNDLE_PREFIX):
            continue
        preset = preset_of(name)
        if not _preset_offered(preset):
            continue
        ptype = pbrand = ""
        try:
            ptype = str(preset.config_value("filament_type") or "")
            pbrand = str(preset.config_value("filament_vendor") or "")
        except Exception:
            pass
        # config_value peut renvoyer une liste serialisee.
        ptype = re.split(r"[;,]", ptype)[0]
        pbrand = re.split(r"[;,]", pbrand)[0]
        score = 0
        if norm(ptype) == want_mat or want_mat in norm(name):
            score += 40
        elif norm(ptype).split(" ")[0:1] == want_mat.split(" ")[0:1]:
            score += 15
        if want_brand and (norm(pbrand) == want_brand
                           or want_brand in norm(name)):
            score += 40
        if want_sub and want_sub in norm(name):
            score += 20
        if norm(name).startswith("generic " + want_mat):
            score += 10
        # Un parent Snapmaker/U1 offert passe avant un homonyme
        # d'une autre machine, a score egal.
        if "snapmaker" in norm(name) or " u1" in norm(name):
            score += 3
        if score > best_score:
            best, best_score = name, score
    if best is not None and best_score >= 40:
        return best
    if current_name and _preset_offered(preset_of(current_name)):
        return current_name
    for cand in names:
        if (norm(cand).startswith("generic " + want_mat)
                and _preset_offered(preset_of(cand))):
            return cand
    return best if best_score >= 15 else None


def _direct_preset_name(lane, slot):
    label = lane_label(lane).replace("·", "-")
    bits = ["MultiACE", label, lane.get("brand") or "",
            lane.get("material") or "", lane.get("subtype") or "",
            (norm_colour(lane.get("color")) or "").lstrip("#")]
    name = " ".join(str(x).strip() for x in bits if str(x).strip())
    name = re.sub(r'[\x00-\x1f\\/:*?"<>|;@]+', " ", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    return (name[:90].strip() or "MultiACE filament %d" % slot)


def _direct_preset(lane, parent, name):
    """Preset MultiACE distinct, couleur exacte du preset.

    filament_colour est la couleur projet/emplacement et n'est
    pas un reglage de preset (erreur reelle 20h48). Le reglage
    preset officiel est default_filament_colour : c'est la
    couleur qu'Orca donne au slot quand ce preset est choisi.
    Un preset distinct par voie evite qu'un reglage partage
    ecrase les autres slots utilisant le meme Generic.
    """
    preset = {
        "type": "filament",
        "name": name,
        "from": "Bundle",
        "instantiation": "true",
        "inherits": parent,
        "version": "1.0.0",
        "filament_settings_id": [name],
        "default_filament_colour": [norm_colour(lane.get("color"))],
        "description": "MultiACE U1 Sync : preset genere pour "
                       "cette bobine ACE, parent compatible Orca.",
    }
    if lane.get("brand"):
        preset["filament_vendor"] = [str(lane["brand"]).strip()]
    if lane.get("material"):
        preset["filament_type"] = [str(lane["material"]).strip()]
    return preset


def _user_folder_candidates(bundle):
    """Dossiers compte Orca possibles, actif d'abord si connu."""
    root = data_dir()
    found = []

    def add(folder):
        folder = str(folder or "").strip()
        if folder and folder not in found and "/" not in folder \
                and "\\" not in folder:
            found.append(folder)

    # Le fichier d'un preset utilisateur revele le compte actif :
    # user/<compte>/filament/<preset>.json (ou _local/...).
    for collection_name in ("filaments", "prints", "printers"):
        collection = getattr(bundle, collection_name, None)
        if collection is None:
            continue
        try:
            count = int(collection.size())
        except Exception:
            count = 0
        for index in range(min(count, 2000)):
            try:
                preset = collection.preset(index)
                path = str(getattr(preset, "file", "") or "")
                rel = os.path.relpath(path, os.path.join(root, "user"))
            except Exception:
                continue
            parts = rel.replace("\\", "/").split("/")
            if len(parts) > 1 and parts[0] not in (".", ".."):
                add(parts[0])
                return found
    try:
        entries = sorted(os.listdir(os.path.join(root, "user")))
    except Exception:
        entries = []
    for entry in entries:
        if entry != "default" and os.path.isdir(
                os.path.join(root, "user", entry)):
            add(entry)
    add("default")
    return found


def _bundle_snapshot(target):
    saved = {}
    if os.path.isdir(target):
        for base, _dirs, files in os.walk(target):
            for filename in files:
                path = os.path.join(base, filename)
                try:
                    with open(path, "rb") as f:
                        saved[os.path.relpath(path, target)] = f.read()
                except Exception:
                    pass
    return saved


def _restore_bundle(target, saved):
    try:
        if os.path.isdir(target):
            for base, _dirs, files in os.walk(target):
                for filename in files:
                    path = os.path.join(base, filename)
                    if os.path.relpath(path, target) not in saved:
                        try:
                            os.unlink(path)
                        except Exception:
                            pass
        for rel, raw in saved.items():
            path = os.path.join(target, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(raw)
    except Exception:
        pass


def _install_direct_bundle(bundle, presets):
    """Ecrit puis recharge le bundle local officiel MultiACE.

    Voie documentee Orca : un plugin ecrit ses presets dans un
    bundle local user/<compte>/_local/<id>/filament, puis
    orca.host.preset.bundles.reload_local(id) les charge sans
    redemarrage. Seul notre bundle est touche ; en cas de refus
    Orca, l'ancien contenu de notre bundle est remis.
    """
    if not presets:
        return ""
    bundles = orca.host.preset.bundles
    reload_local = getattr(bundles, "reload_local", None)
    if not callable(reload_local):
        raise SyncError("rechargement des presets Orca indisponible")
    files = {name + ".json": preset
             for name, preset in presets.items()}
    for preset in files.values():
        json.dumps(preset)
    last = None
    for folder in _user_folder_candidates(bundle):
        target = os.path.join(
            data_dir(), "user", folder, "_local", DIRECT_BUNDLE_ID)
        saved = _bundle_snapshot(target)
        try:
            filament_dir = os.path.join(target, "filament")
            os.makedirs(filament_dir, exist_ok=True)
            for filename, preset in files.items():
                write_json_atomic(
                    os.path.join(filament_dir, filename), preset)
            for filename in os.listdir(filament_dir):
                if filename.endswith(".json") \
                        and filename not in files:
                    os.unlink(os.path.join(filament_dir, filename))
            write_json_atomic(
                os.path.join(target, "bundle_metadata.json"), {
                    "author": "fustvmax-png",
                    "description": "Presets filament MultiACE U1 "
                                   "Sync, couleurs ACE exactes",
                    "filament_presets": sorted(presets),
                    "id": DIRECT_BUNDLE_ID,
                    "imported_time": int(time.time()),
                    "name": "MultiACE U1 Sync",
                    "print_presets": [],
                    "printer_presets": [],
                    "updated_time": int(time.time()),
                    "version": "1.0",
                })
            reload_local(DIRECT_BUNDLE_ID)
            return target
        except Exception as exc:  # noqa: BLE001
            _restore_bundle(target, saved)
            last = exc
            # Mauvais dossier compte : Orca dit que le bundle
            # n'existe pas, on essaie le dossier suivant.
            if "does not exist" not in str(exc).lower():
                break
    raise SyncError("presets MultiACE refuses par Orca (%s)" % last)


def direct_sync(host=""):
    """Bouton direct secours : presets ACE, honnete.

    Parents compatibles seulement, presets MultiACE distincts
    avec default_filament_colour exact, reload_local,
    assignation begin_update. Couleur projet (badges/objet) :
    l'API plugin Orca 2.5.4 ne sait pas l'ecrire
    (orca.host.tools absent, capture utilisateur 21h09 ; aucun
    setter dans les bindings host 2.5.4). Seule la synchro
    AMS native d'Orca l'ecrit. Ce bouton ne pretend donc
    jamais couleurs projet changees. Hors ACE intact.
    """
    hosts = candidate_hosts(host)
    if not hosts:
        raise SyncError("Aucune adresse U1 : entre-la ci-dessous.")
    state, used, last = None, "", None
    for cand in hosts:
        try:
            state, used = fetch_state(cand), cand
            break
        except Exception as exc:  # noqa: BLE001
            last = exc
    if state is None:
        raise SyncError("Snapmaker U1 injoignable (%s) : rien "
                        "applique." % last)
    lanes = sync_lanes(state)
    if not lanes:
        raise SyncError("Aucun ACE lu : rien applique.")
    try:
        bundle = orca.host.preset_bundle()
        filament_api = orca.host.preset.filament
    except Exception as exc:  # noqa: BLE001
        raise SyncError("API preset Orca indisponible (%s)." % exc)
    before_names, before_colours = _slot_snapshot(bundle)
    if len(before_names) < len(lanes):
        raise SyncError(
            "Preparer n'a que %d emplacement(s) filament, il en "
            "faut %d selon ton installation : clique l'icone "
            "synchronisation dans Preparer a cote de Filament, les "
            "filaments sont crees automatiquement aux vraies "
            "couleurs. Rien applique ici."
            % (len(before_names), len(lanes)))

    plans, presets, problems = {}, {}, []
    for i, lane in enumerate(lanes):
        slot = i + 1
        if lane.get("empty"):
            continue
        parent = _match_filament_preset(
            bundle, lane,
            before_names[i] if i < len(before_names) else "")
        if not parent:
            problems.append(slot)
            continue
        colour = norm_colour(lane.get("color"))
        generated = ""
        if colour:
            name = _direct_preset_name(lane, slot)
            # Deux voies identiques gardent des presets distincts.
            if name in presets:
                name = "%s slot %d" % (name, slot)
            presets[name] = _direct_preset(lane, parent, name)
            generated = DIRECT_BUNDLE_PREFIX + name
        plans[slot] = {"parent": parent, "generated": generated,
                       "colour": colour}

    bundle_ok = True
    if presets:
        try:
            _install_direct_bundle(bundle, presets)
        except Exception:  # noqa: BLE001
            bundle_ok = False

    applied = []

    def assign(slot, preset_name):
        tx = filament_api.begin_update(
            slot_number=slot, preset_name=preset_name)
        tx.commit()

    for slot in sorted(plans):
        plan = plans[slot]
        target = plan["generated"] if bundle_ok else ""
        try:
            assign(slot, target or plan["parent"])
            applied.append(slot)
            plan["assigned"] = target or plan["parent"]
        except Exception:  # noqa: BLE001
            # Preset genere non offert/refuse : repli parent
            # compatible, jamais un preset d'une autre machine.
            if target:
                try:
                    assign(slot, plan["parent"])
                    applied.append(slot)
                    plan["assigned"] = plan["parent"]
                    continue
                except Exception:  # noqa: BLE001
                    pass
            if slot not in problems:
                problems.append(slot)

    # Couleur projet impossible depuis un plugin Orca
    # 2.5.4 : aucun appel d'outil, aucun leurre. colour_ok
    # reste vide, compte rendu renvoie a la touche native.
    colour_ok = []
    after_names, after_colours = _slot_snapshot(bundle)
    note_event("bouton direct : presets ACE appliqués, "
               "couleurs projet par la touche synchronisation "
               "native de Préparer")

    outside_ok = True
    for i in range(len(lanes), len(before_names)):
        if i < len(after_names) and after_names[i] != before_names[i]:
            outside_ok = False
        if (i < len(before_colours) and i < len(after_colours)
                and norm_colour(after_colours[i])
                != norm_colour(before_colours[i])):
            outside_ok = False

    wanted = [slot for slot, plan in plans.items() if plan["colour"]]
    stamp = time.strftime("%H:%M:%S")
    detail = ("%s · %d/%d filaments · %d/%d couleurs projet "
              "relues exactes · hors ACE %s"
              % (stamp, len(applied), len(plans), len(colour_ok),
                 len(wanted), "intact" if outside_ok else "a verifier"))
    _AGENT_LIVE["last_direct"] = detail
    note_event("synchro directe bouton Sync : " + detail)
    if not problems and outside_ok:
        message = ("Presets ACE appliqués : %d/%d filaments, "
                   "hors ACE intact. Couleurs projet badges/"
                   "objet : clique la touche synchronisation "
                   "native dans Préparer, elle seule les écrit "
                   "(Orca 2.5.4 ne laisse pas un plugin le "
                   "faire)."
                   % (len(applied), len(plans)))
    else:
        message = ("Synchronisation directe : %d/%d filaments, "
                   "%d/%d couleurs projet relues exactes, "
                   "hors ACE %s."
                   % (len(applied), len(plans), len(colour_ok),
                      len(wanted),
                      "intact" if outside_ok else "à vérifier"))
        if problems:
            message += (" Couleur projet non prouvée pour "
                        "filament(s) %s : accepte la permission "
                        "outils Orca si demandée, puis reclique. "
                        "Capture cet onglet et Préparer."
                        % ", ".join(str(x) for x in problems))
    return {"host": used, "lanes": lanes, "applied": applied,
            "colour_ok": colour_ok, "problems": problems,
            "outside_ok": outside_ok, "setup": setup_status(),
            "message": message}


def take_over_from_main():
    """Ce plugin gere seul la synchro : coupe la synchro auto du plugin
    principal (ace_sync=false, tous ses autres reglages gardes) et
    annule son eventuel assistant en attente, pour ne pas se battre.
    Toutes les autres fonctions du principal restent actives."""
    notes = []
    try:
        main_settings = os.path.join(
            data_dir(), "multiace_u1_orca", "settings.json")
        data = read_json(main_settings)
        if data and data.get("ace_sync") is not False:
            data["ace_sync"] = False
            write_json_atomic(main_settings, data)
            notes.append("synchro auto du plugin principal coupee "
                         "(ses autres fonctions sont gardees)")
    except Exception as exc:  # noqa: BLE001
        notes.append("synchro auto du principal non coupee : %s" % exc)
    try:
        main_job = os.path.join(data_dir(), "multiace_u1_orca",
                                "ace_full_sync_job.json")
        if os.path.exists(main_job):
            os.remove(main_job)
            notes.append("ancien assistant du principal annule")
    except Exception:
        pass
    return notes


class SyncError(Exception):
    pass


def fetch_state(host):
    """Lecture seule de l'etat multiACE. Aucun reglage touche."""
    if not host:
        raise SyncError("Aucune adresse U1. Entre l'adresse de ta U1, "
                        "exemple 192.168.1.50.")
    url = origin_of(host) + "/multiace/api/state"
    req = urllib.request.Request(url, method="GET")
    try:
        with _OPENER.open(req, timeout=TIMEOUT) as resp:
            raw = resp.read()
    except PermissionError:
        raise SyncError(
            "Autorise l'acces reseau a la U1 : Plugins -> "
            "Permissions -> MultiACE U1 Sync -> reseau, ou "
            "redemarre OrcaSlicer et accepte la fenetre "
            "d'autorisation au chargement.")
    except urllib.error.HTTPError as exc:
        raise SyncError("La U1 repond HTTP %d : multiACE est-il "
                        "installe et demarre ?" % exc.code)
    except (urllib.error.URLError, OSError) as exc:
        reason = getattr(exc, "reason", exc)
        if isinstance(reason, PermissionError):
            raise SyncError(
                "Autorise l'acces reseau a la U1 : Plugins -> "
                "Permissions -> MultiACE U1 Sync -> reseau, ou "
                "redemarre OrcaSlicer et accepte la fenetre "
                "d'autorisation au chargement.")
        raise SyncError("U1 injoignable (%s). Verifie l'adresse et "
                        "Tailscale si tu es a distance." % reason)
    try:
        state = json.loads(raw.decode("utf-8"))
    except ValueError:
        raise SyncError("Reponse illisible de la U1 (multiACE est-il "
                        "installe ?).")
    if not isinstance(state, dict) or "aces" not in state:
        if isinstance(state, dict) and (state.get("klippy")
                                        or state.get("error")):
            raise SyncError("Klipper n'est pas pret sur la U1 : "
                            "attends puis reessaie.")
        raise SyncError("Etat multiACE absent dans la reponse de la U1.")
    # Head wiring (head_ace / ace_heads / feeders) is NOT in /state:
    # per decay71 LOADOUT_API it lives in /preflight/livedata head_ctx.
    # Without this merge a Head install synced only its ACE lanes and
    # dropped the stock-feeder heads (1 ACE = 4 instead of 7), even
    # though the native agent was fixed: this Python agent is the one
    # answering when the profile selects multiace_u1. Read-only,
    # optional on older multiACE.
    def _get_json(path):
        try:
            req = urllib.request.Request(origin_of(host) + path,
                                         method="GET")
            with _OPENER.open(req, timeout=TIMEOUT) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    live = _get_json("/multiace/api/preflight/livedata")
    if isinstance(live.get("head_ctx"), dict):
        state["head_ctx"] = live["head_ctx"]
    if mode_of(state) == "head":
        query = _get_json("/printer/objects/query?print_task_config")
        status = ((query.get("result") or {}).get("status") or {})
        if isinstance(status.get("print_task_config"), dict):
            state["print_task_config"] = status["print_task_config"]
    return state


def _int_or_none(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def norm_colour(value):
    text = str(value or "").strip()
    match = re.fullmatch(r"#?([0-9a-fA-F]{6})(?:[0-9a-fA-F]{2})?", text)
    return "#" + match.group(1).upper() if match else ""


def _truthy(value):
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes", "on")
    return bool(value)


def mode_of(state):
    if not isinstance(state, dict):
        return ""
    vals = [state.get(k) for k in ("mode", "routing_mode", "topology")]
    ctx = state.get("head_ctx")
    if isinstance(ctx, dict):
        vals.append(ctx.get("mode"))
    for value in vals:
        text = str(value or "").strip().lower()
        if ("head" in text or "tete" in text or "tête" in text
                or "dedicated" in text or "per_tool" in text):
            return "head"
        if "multi" in text or text == "single":
            return "multi"
    # Real Head installs may carry no mode string: the wiring fields
    # themselves only exist in Head mode (same rule as native agent).
    sources = [state]
    if isinstance(ctx, dict):
        sources.append(ctx)
    for src in sources:
        if _truthy(src.get("head_mode")):
            return "head"
        for key in ("ace_heads", "ace_on_head", "head_ace",
                    "head_feeder", "wiring"):
            if _truthy(src.get(key)):
                return "head"
    # Secours Pro : toolheads melanges ACE + chargeurs = Head,
    # meme sans aucun champ de mode/cablage lisible.
    pro = _pro_wiring(state)
    if pro and pro[1]:
        return "head"
    return str(vals[0] or "").strip().lower()


def _toolhead_rows(state):
    raw = []
    if isinstance(state, dict):
        raw = (state.get("toolheads") or state.get("tool_heads")
               or state.get("heads") or [])
    if isinstance(raw, dict):
        raw = [dict(v, idx=k) if isinstance(v, dict) else v
               for k, v in raw.items()]
    rows = [r for r in raw if isinstance(r, dict)] \
        if isinstance(raw, list) else []
    # Pro-style robustness: idx sometimes 1..4 with no 0.
    idxs = [_int_or_none(r.get("idx", r.get("index", r.get("head"))))
            for r in rows]
    shift = 1 if (idxs and 0 not in idxs and all(
        i is not None and 1 <= i <= 4 for i in idxs)) else 0
    out = {}
    for i, row in enumerate(rows):
        idx = _int_or_none(row.get("idx", row.get(
            "index", row.get("head", i + shift))))
        if idx is not None:
            idx -= shift
        if idx is not None and 0 <= idx <= 3:
            out[idx] = row
    return out


def _pro_wiring(state):
    """Secours detection Pro : (head_ace, feeders) ou None.

    Fabrice 2026-12-27 : le plugin Pro detecte bien les chargeurs
    d'origine, Sync doit recuperer par la pour le bouton synchro.
    Pro lit state.toolheads : tete avec ace/slot = ACE, tete
    feeder/manual ou sans ace = chargeur d'origine. Secours
    seulement si les 4 tetes sont la et au moins une est ACE :
    il corrige un head_ace identite (4 tetes) quand livedata /
    ace_heads manque, sans jamais inventer une installation.
    """
    rows = _toolhead_rows(state)
    if len(rows) < 4:
        return None
    raw_aces = state.get("aces") or []
    if isinstance(raw_aces, dict):
        raw_aces = [dict(v, idx=k) if isinstance(v, dict) else v
                    for k, v in raw_aces.items()]
    ace_idxs = [_int_or_none(a.get("idx")) for a in raw_aces
                if isinstance(a, dict)] if isinstance(
                    raw_aces, list) else []
    ace_shift = 1 if (ace_idxs and 0 not in ace_idxs and all(
        i is not None and 1 <= i <= 4 for i in ace_idxs)) else 0
    head_ace, feeders = {}, set()
    for head, row in rows.items():
        ace = _int_or_none(row.get("ace", row.get("ace_index")))
        if ace is not None:
            ace -= ace_shift
        if (ace is not None and 0 <= ace <= 3
                and not row.get("feeder") and not row.get("manual")):
            head_ace[head] = ace
        else:
            feeders.add(head)
    if not head_ace:
        return None
    return head_ace, feeders


def _ace_heads_authoritative(state):
    """(ace_heads, dead) from livedata head_ctx, or (None, set()).

    Real multiACE shape (decay71 _head_mode_context): head_ace ALWAYS
    carries all 4 heads, feeder heads defaulting to head->head. Only
    ace_heads says which heads are really ACE-driven; feeders are the
    complement. Trusting head_ace alone gave Head 1 ACE = 4 ACE + 0
    feeder (friend's photos) instead of 7. A head wired to a
    disconnected ACE is dead: neither ACE nor feeder (decay71
    head_maps). Legacy: empty ace_heads falls back to ace_head.
    """
    if not isinstance(state, dict):
        return None, set()
    sources = [state]
    if isinstance(state.get("head_ctx"), dict):
        sources.append(state["head_ctx"])
    for src in sources:
        raw = src.get("ace_heads")
        if not isinstance(raw, list):
            continue
        allowed = set()
        for item in raw:
            head = _int_or_none(item.get("head", item.get("idx"))
                                if isinstance(item, dict) else item)
            if head is not None and 0 <= head <= 3:
                allowed.add(head)
        if not allowed:
            legacy = _int_or_none(src.get("ace_head"))
            if legacy is not None and 0 <= legacy <= 3:
                allowed = {legacy}
        head_ace_raw = src.get("head_ace") or {}
        connected = src.get("connected_aces")
        dead = set()
        if isinstance(connected, list):
            conn = {_int_or_none(x.get("idx") if isinstance(x, dict)
                                  else x) for x in connected}
            for head in allowed:
                ace = None
                if isinstance(head_ace_raw, dict):
                    ace = _int_or_none(head_ace_raw.get(
                        str(head), head_ace_raw.get(head)))
                if ace is None:
                    ace = head
                if ace not in conn:
                    dead.add(head)
        return allowed, dead
    return None, set()


def _head_ace_map(state):
    out = {}
    if not isinstance(state, dict):
        return out
    sources = [state]
    if isinstance(state.get("head_ctx"), dict):
        sources.append(state["head_ctx"])
    for src in sources:
        raw = src.get("head_ace")
        pairs = []
        if isinstance(raw, dict):
            pairs = list(raw.items())
        elif isinstance(raw, list):
            pairs = list(enumerate(raw[:4]))
        for key, value in pairs:
            if isinstance(value, dict):
                value = value.get("ace", value.get(
                    "ace_index", value.get("idx")))
            head, ace = _int_or_none(key), _int_or_none(value)
            if (head is not None and ace is not None
                    and 0 <= head <= 3 and 0 <= ace <= 3):
                out[head] = ace
    for src in sources:
        # ace_on_head: ACE unit -> wired head (array or dict).
        raw = src.get("ace_on_head")
        pairs = []
        if isinstance(raw, dict):
            pairs = list(raw.items())
        elif isinstance(raw, list):
            pairs = list(enumerate(raw[:4]))
        for key, value in pairs:
            if isinstance(value, dict):
                value = value.get("head", value.get(
                    "toolhead", value.get("idx")))
            ace, head = _int_or_none(key), _int_or_none(value)
            if (ace is not None and head is not None
                    and 0 <= ace <= 3 and 0 <= head <= 3):
                out.setdefault(head, ace)
        # wiring: [{ace, head}, ...] objects (or dict keyed by row).
        wiring = src.get("wiring")
        if isinstance(wiring, dict):
            wiring = [dict(v, idx=k) if isinstance(v, dict) else v
                      for k, v in wiring.items()]
        for row in wiring if isinstance(wiring, list) else []:
            if not isinstance(row, dict):
                continue
            ace = _int_or_none(row.get("ace", row.get("ace_index")))
            head = _int_or_none(row.get("head", row.get("toolhead")))
            if (ace is not None and head is not None
                    and 0 <= ace <= 3 and 0 <= head <= 3):
                out.setdefault(head, ace)
        # ace_heads (real livedata shape): list of the ACE-driven
        # heads, e.g. [3] for one ACE wired to T4. Pair them in
        # order with the connected ACE units. Without this the
        # Sync page showed only the 4 ACE lanes and dropped the
        # 3 stock-feeder heads, even in Head mode.
        ace_heads = src.get("ace_heads")
        if isinstance(ace_heads, list):
            units = []
            connected = src.get("connected_aces")
            if isinstance(connected, list):
                for item in connected:
                    ace = _int_or_none(item.get("idx")
                                       if isinstance(item, dict)
                                       else item)
                    if ace is not None and 0 <= ace <= 3:
                        units.append(ace)
            if not units:
                raw_units = state.get("aces") or []
                if isinstance(raw_units, dict):
                    raw_units = [dict(v, idx=k)
                                 if isinstance(v, dict) else v
                                 for k, v in raw_units.items()]
                for ace_row in raw_units if isinstance(
                        raw_units, list) else []:
                    if isinstance(ace_row, dict):
                        ace = _int_or_none(ace_row.get("idx"))
                        if ace is not None and 0 <= ace <= 3:
                            units.append(ace)
                units.sort()
            i = 0
            for item in ace_heads:
                head = _int_or_none(item.get("head", item.get("idx"))
                                    if isinstance(item, dict)
                                    else item)
                if head is not None and 0 <= head <= 3:
                    ace = units[i] if i < len(units) else i
                    if 0 <= ace <= 3:
                        out.setdefault(head, ace)
                    i += 1
    raw_aces = state.get("aces") or []
    if isinstance(raw_aces, dict):
        raw_aces = [dict(v, idx=k) if isinstance(v, dict) else v
                    for k, v in raw_aces.items()]
    for ace in raw_aces if isinstance(raw_aces, list) else []:
        if isinstance(ace, dict):
            idx = _int_or_none(ace.get("idx"))
            head = _int_or_none(ace.get("head", ace.get("toolhead")))
            if (idx is not None and head is not None
                    and 0 <= idx <= 3 and 0 <= head <= 3):
                out.setdefault(head, idx)
    if mode_of(state) == "head":
        for head, row in _toolhead_rows(state).items():
            if head in out or row.get("feeder") or row.get("manual"):
                continue
            ace = _int_or_none(row.get("ace", row.get("ace_index")))
            if ace is not None and 0 <= ace <= 3:
                out[head] = ace
    if mode_of(state) == "head":
        allowed, dead = _ace_heads_authoritative(state)
        if allowed is not None:
            # head_ace's feeder-head entries are identity defaults,
            # not wiring: keep only the real ACE heads, minus dead.
            out = {h: a for h, a in out.items()
                   if h in allowed and h not in dead}
            for head in allowed - dead:
                if head not in out:
                    ctx = state.get("head_ctx") or {}
                    raw = ctx.get("head_ace") or {}
                    ace = _int_or_none(raw.get(str(head),
                                               raw.get(head))) \
                        if isinstance(raw, dict) else None
                    out[head] = ace if ace is not None else head
        else:
            # Secours Pro : sans ace_heads, toolheads fait foi et
            # ecrase un head_ace identite qui donnait 4 + 0 feeder.
            pro = _pro_wiring(state)
            if pro:
                out = dict(pro[0])
    return out


def _feeder_heads(state, head_ace):
    out = set()
    if not isinstance(state, dict) or mode_of(state) != "head":
        return out
    for head, row in _toolhead_rows(state).items():
        if row.get("feeder") or row.get("manual"):
            out.add(head)
    sources = [state]
    if isinstance(state.get("head_ctx"), dict):
        sources.append(state["head_ctx"])
    for src in sources:
        for key in ("head_feeder", "feeders", "feeder_heads"):
            value = src.get(key)
            if isinstance(value, dict):
                for key2, on in value.items():
                    head = _int_or_none(key2)
                    if head is not None and 0 <= head <= 3 and on:
                        out.add(head)
            elif isinstance(value, list):
                if (len(value) == 4 and all(
                        isinstance(x, (bool, int))
                        and x in (0, 1, True, False) for x in value)):
                    out.update(i for i, on in enumerate(value) if on)
                else:
                    for item in value:
                        head = _int_or_none(
                            item.get("head", item.get("idx"))
                            if isinstance(item, dict) else item)
                        if head is not None and 0 <= head <= 3:
                            out.add(head)
        manual = src.get("manual_heads")
        if isinstance(manual, dict):
            manual = [manual.get(str(i), manual.get(i))
                      for i in range(4)]
        if isinstance(manual, list):
            for i, item in enumerate(manual[:4]):
                if isinstance(item, dict):
                    head = _int_or_none(item.get(
                        "head", item.get("idx", i)))
                    if head is not None and 0 <= head <= 3:
                        out.add(head)
    allowed, dead = _ace_heads_authoritative(state)
    if allowed is not None:
        out.update(h for h in range(4)
                   if h not in allowed and h not in dead)
        return {h for h in out
                if h not in head_ace and h not in dead
                and h not in allowed}
    pro = _pro_wiring(state)
    if pro:
        # Chargeurs detectes par le Pro (toolheads), identite
        # couleur/matiere lue ensuite dans la ligne toolhead.
        return {h for h in pro[1] if h not in head_ace}
    if head_ace:
        out.update(h for h in range(4) if h not in head_ace)
    return {h for h in out if h not in head_ace}


def _identity_of(row):
    ident = {}
    if isinstance(row, dict):
        for key in ("filament", "identity", "spool", "bound_spool",
                    "manual", "override"):
            if isinstance(row.get(key), dict):
                ident.update(row[key])
        ident.update(row)
    return ident


def ace_lanes(state):
    """Toutes les voies ACE selon l'installation reelle (2 ACE = 8)."""
    if not isinstance(state, dict):
        return []
    head_ace = _head_ace_map(state)
    mode = mode_of(state)
    spools = state.get("spools") if isinstance(
        state.get("spools"), dict) else {}
    binding = state.get("spool_binding") if isinstance(
        state.get("spool_binding"), dict) else {}
    raw_aces = state.get("aces") or []
    if isinstance(raw_aces, dict):
        raw_aces = [dict(v, idx=k) if isinstance(v, dict) else v
                    for k, v in raw_aces.items()]
    raw_idx = [_int_or_none(a.get("idx")) for a in raw_aces
               if isinstance(a, dict)] if isinstance(
                   raw_aces, list) else []
    ace_shift = 1 if (raw_idx and 0 not in raw_idx and all(
        i is not None and 1 <= i <= 4 for i in raw_idx)) else 0
    aces = {}
    for ace in raw_aces if isinstance(raw_aces, list) else []:
        if not isinstance(ace, dict):
            continue
        idx = _int_or_none(ace.get("idx"))
        if idx is not None:
            idx -= ace_shift
        if idx is not None and 0 <= idx <= 3:
            aces[idx] = ace
    top = max(aces) if aces else -1
    for i in range(top + 1):
        aces.setdefault(i, {"idx": i, "slots": []})
    out = []
    for idx in sorted(aces):
        ace = aces[idx]
        raw_slots = ace.get("slots") or []
        if isinstance(raw_slots, dict):
            raw_slots = [dict(v, idx=k) if isinstance(v, dict) else v
                         for k, v in raw_slots.items()]
        slot_idx = [_int_or_none(x.get("idx")) for x in raw_slots
                    if isinstance(x, dict)] if isinstance(
                        raw_slots, list) else []
        slot_shift = 1 if (slot_idx and 0 not in slot_idx and all(
            i is not None and 1 <= i <= 4 for i in slot_idx)) else 0
        slots = {}
        for slot in raw_slots if isinstance(raw_slots, list) else []:
            if isinstance(slot, dict):
                si = _int_or_none(slot.get("idx"))
                if si is not None:
                    si -= slot_shift
                if si is not None and 0 <= si <= 3:
                    slots[si] = slot
        for si in range(4):
            slot = slots.get(si) or {}
            sid = binding.get("%d_%d" % (idx, si))
            spool = spools.get(str(sid)) if sid is not None else None
            spool = spool if isinstance(spool, dict) else {}
            has = bool(slot.get("color") or slot.get("material")
                       or spool.get("color") or spool.get("material"))
            empty = not has
            if mode == "head":
                head = next((h for h, a in head_ace.items()
                             if a == idx), None)
            else:
                head = si
            weight = None
            for src in (slot, spool):
                for key in ("weight_g", "weight", "remaining_g",
                            "remaining"):
                    value = src.get(key)
                    if (isinstance(value, (int, float))
                            and not isinstance(value, bool)
                            and value >= 0):
                        weight = round(float(value))
                        break
                if weight is not None:
                    break
            out.append({
                "ace": idx, "slot": si, "empty": bool(empty),
                "color": "" if empty else norm_colour(
                    slot.get("color") or spool.get("color")),
                "material": "" if empty else str(
                    slot.get("material")
                    or spool.get("material") or "").strip(),
                "brand": "" if empty else str(
                    slot.get("brand") or spool.get("brand")
                    or "").strip(),
                "subtype": "" if empty else str(
                    slot.get("subtype") or spool.get("subtype")
                    or "").strip(),
                "weight_g": weight, "head": head, "source": "ace",
                "mode": mode})
    if mode == "head":
        out.sort(key=lambda x: (
            x["head"] if x["head"] is not None else 9,
            x["ace"], x["slot"]))
    return out


def sync_lanes(state):
    """Voies a mettre dans Preparer, selon l'installation.

    Multi : ACE 1 -> filaments 1-4, ACE 2 -> 5-8, etc.
    Head : par tete T1..T4, les 4 voies de l'ACE cable, ou 1 voie
    chargeur d'origine pour une tete sans ACE. ACE non cable apres.
    """
    lanes = ace_lanes(state)
    if mode_of(state) != "head":
        return lanes
    head_ace = _head_ace_map(state)
    feeders = _feeder_heads(state, head_ace)
    if not feeders:
        return lanes
    heads = _toolhead_rows(state)
    out = []
    for head in range(4):
        if head in head_ace:
            out.extend(x for x in lanes if x.get("ace") == head_ace[head])
        elif head in feeders:
            ident = _identity_of(heads.get(head) or {})
            # Identity may live only in manual_heads or in the
            # printer print_task_config parallel arrays (index=head).
            for src in (state, state.get("head_ctx") or {}):
                manual = src.get("manual_heads") if isinstance(src, dict) else None
                if isinstance(manual, dict):
                    manual = [manual.get(str(i), manual.get(i))
                              for i in range(4)]
                if isinstance(manual, list):
                    for i, item in enumerate(manual[:4]):
                        if not isinstance(item, dict):
                            continue
                        mh = _int_or_none(item.get("head",
                                                   item.get("idx", i)))
                        if mh == head:
                            for k, v in _identity_of(item).items():
                                if v and not ident.get(k):
                                    ident[k] = v
            # Real livedata feeders carry identity directly:
            # [{head, material, color}] (only loaded feeders).
            for src in (state, state.get("head_ctx") or {}):
                feeders_raw = src.get("feeders") \
                    if isinstance(src, dict) else None
                for item in feeders_raw if isinstance(
                        feeders_raw, list) else []:
                    if not isinstance(item, dict):
                        continue
                    if _int_or_none(item.get(
                            "head", item.get("idx"))) == head:
                        for k, v in _identity_of(item).items():
                            if v and not ident.get(k):
                                ident[k] = v
            ptc = state.get("print_task_config")
            if isinstance(ptc, dict):
                def _at(key):
                    arr = ptc.get(key)
                    return arr[head] if isinstance(arr, list) \
                        and head < len(arr) else None
                if _at("filament_exist") is not False:
                    if not (ident.get("color") or ident.get("colour")):
                        ident["color"] = _at("filament_color_rgba")
                    if not (ident.get("material") or ident.get("type")):
                        ident["material"] = _at("filament_type")
                    if not (ident.get("brand") or ident.get("vendor")):
                        ident["brand"] = _at("filament_vendor")
                    if not ident.get("subtype"):
                        ident["subtype"] = _at("filament_sub_type")
            colour = norm_colour(ident.get("color")
                                 or ident.get("colour") or "")
            material = str(ident.get("material")
                           or ident.get("type") or "").strip()
            empty = not (colour or material)
            weight = None
            for key in ("weight_g", "weight", "remaining_g",
                        "remaining"):
                value = ident.get(key)
                if (isinstance(value, (int, float))
                        and not isinstance(value, bool)
                        and value >= 0):
                    weight = round(float(value))
                    break
            out.append({
                "ace": None, "slot": None, "empty": bool(empty),
                "color": "" if empty else colour,
                "material": "" if empty else material,
                "brand": "" if empty else str(
                    ident.get("brand") or ident.get("vendor")
                    or "").strip(),
                "subtype": "" if empty else str(
                    ident.get("subtype") or "").strip(),
                "weight_g": weight, "head": head, "source": "feeder",
                "mode": "head"})
    wired = set(head_ace.values())
    out.extend(x for x in lanes if x.get("ace") not in wired)
    return out


def lane_label(lane):
    if lane.get("source") == "feeder":
        return "T%d origine" % ((lane.get("head") or 0) + 1)
    return "ACE %d · %d" % ((lane.get("ace") or 0) + 1,
                            (lane.get("slot") or 0) + 1)

# ------------------------------------------------- agent imprimante Orca
# C'est CET agent qui nourrit la fenetre native d'OrcaSlicer
# "Synchroniser les informations de filament AMS" (icone a cote de
# Filament dans Preparer, video utilisateur 2026-12-25 18h15) : Orca
# appelle fetch_filament_info(), on lui envoie les plateaux ACE au
# format AMS, et c'est Orca lui-meme qui synchronise Preparer
# (options Ajouter / Fusionner de sa fenetre). Aucun assistant,
# aucune fermeture d'Orca, aucune copie de projet, aucune conf
# patchee : le plugin compagnon 0.1.x ne servait pas a ca
# (utilisateur, 2026-12-25 18h25 : "se plug-in sert pas a se que je
# veut faire", "refait un truc comme je tes demande dans ma video").

AGENT_ID = "multiace_u1"
AGENT_NAME = "MultiACE U1"

# Identifiants generiques OrcaFilamentLibrary par matiere (meme table
# que l'agent Moonraker d'OrcaSlicer), utilises seulement si le
# bundle de presets ne donne pas d'identifiant par type.
_GENERIC_IDS = {
    "PLA": "OGFL99", "PLA-CF": "OGFL98", "PLA SILK": "OGFL96",
    "PLA-SILK": "OGFL96", "PLA HS": "OGFL95", "PLA-HS": "OGFL95",
    "ABS": "OGFB99", "ASA": "OGFB98", "PETG": "OGFG99",
    "PET": "OGFG99", "PCTG": "OGFG97", "PA": "OGFN99",
    "NYLON": "OGFN99", "PA-CF": "OGFN98", "PC": "OGFC99",
    "PE": "OGFP99", "PP": "OGFP97", "PVA": "OGFS99",
    "HIPS": "OGFS98", "BVOH": "OGFS97", "TPU": "OGFU99",
    "EVA": "OGFR99", "PHA": "OGFR98", "COPE": "OGFLC99",
    "SBS": "OFLSBS99",
}


def tray_info_idx(material):
    """Identifiant preset du plateau : bundle Orca d'abord."""
    material = str(material or "").strip()
    if not material:
        return ""
    try:
        bundle = orca.host.preset_bundle()
        filaments = bundle.filaments
        fn = getattr(filaments, "filament_id_by_type", None)
        if callable(fn):
            value = str(fn(material) or "").strip()
            if value:
                return value
    except Exception:
        pass
    key = material.upper().replace("_", " ").strip()
    if key in _GENERIC_IDS:
        return _GENERIC_IDS[key]
    base = re.split(r"[ +\-/]", key)[0]
    return _GENERIC_IDS.get(base, "OGFL99")


def _tray_colour(lane):
    colour = norm_colour(lane.get("color"))
    return colour[1:] + "FF" if colour else "00000000"


def ams_payload(state):
    """Etat multiACE -> charge AMS au format attendu par Orca.

    Multi : ACE 1 = unite 0, ACE 2 = unite 1, etc. (2 ACE = 8
    plateaux, dans l'ordre de Preparer). Head : voies par tete
    T1..T4 groupees par 4, chargeur d'origine compris. Voie vide :
    plateau placeholder, aucune couleur inventee.
    """
    lanes = sync_lanes(state)
    units = [lanes[i:i + 4] for i in range(0, len(lanes), 4)]
    ams_exist = 0
    tray_exist = 0
    has_level = False
    ams_array = []
    for unit_id, group in enumerate(units):
        ams_exist |= (1 << unit_id)
        trays = []
        group = list(group) + [{"empty": True}] * (4 - len(group))
        for slot_id, lane in enumerate(group):
            tray = {"id": str(slot_id),
                    "tag_uid": "0000000000000000"}
            if lane.get("empty"):
                tray.update({"tray_info_idx": "", "tray_type": "",
                             "tray_sub_brands": "",
                             "tray_color": "00000000",
                             "tray_slot_placeholder": "1"})
            else:
                tray_exist |= (1 << (unit_id * 4 + slot_id))
                material = str(lane.get("material") or "").strip()
                brand = str(lane.get("brand") or "").strip()
                subtype = str(lane.get("subtype") or "").strip()
                tray["tray_info_idx"] = tray_info_idx(material)
                tray["tray_type"] = material
                tray["tray_sub_brands"] = " ".join(
                    x for x in (brand, subtype) if x) or material
                tray["tray_color"] = _tray_colour(lane)
                # Meme forme que add_loaded_tray de l'agent
                # Moonraker officiel Orca.
                tray["cols"] = [tray["tray_color"]]
                tray["ctype"] = 1
                weight = lane.get("weight_g")
                if isinstance(weight, (int, float)) and weight >= 0:
                    tray["tray_weight"] = str(int(round(weight)))
                remain = lane.get("remain_percent")
                if isinstance(remain, (int, float)) and 0 <= remain <= 100:
                    tray["remain"] = int(round(remain))
                    tray["remain_measured"] = True
                    has_level = True
            trays.append(tray)
        ams_array.append({"id": str(unit_id), "info": "0001",
                          "display_name": "ACE %d" % (unit_id + 1),
                          "tray": trays})
    # Forme build_ams_payload de l'agent Moonraker officiel :
    # cols/ctype par plateau charge, display_name par unite,
    # calibrate_remain_flag seulement si un niveau est mesure.
    return {"ams": ams_array,
            "ams_exist_bits": "%X" % ams_exist,
            "tray_exist_bits": "%X" % tray_exist,
            "tray_read_done_bits": "%X" % tray_exist,
            "tray_is_bbl_bits": "0",
            "tray_now": "255", "tray_tar": "255",
            "version": 3,
            "calibrate_remain_flag": has_level}


def status_payload(state=None, moon=None):
    """Message d'etat format Bambu attendu par le modele Orca."""
    moon = moon or {}
    stats = moon.get("print_stats") or {}
    vsd = moon.get("virtual_sdcard") or {}
    extruder = moon.get("extruder") or {}
    bed = moon.get("heater_bed") or {}
    raw_state = str(stats.get("state") or "").lower()
    gcode_state = {"printing": "RUNNING", "paused": "PAUSE",
                   "complete": "FINISH", "error": "FAILED",
                   "cancelled": "FAILED"}.get(raw_state, "IDLE")
    progress = vsd.get("progress")
    percent = int(round(float(progress) * 100)) \
        if isinstance(progress, (int, float)) else 0
    info = stats.get("info") or {}
    print_obj = {
        # msg=0 = etat complet. msg=1 est un diff : sans base
        # complete, Orca peut le rejeter avant de parser l'AMS
        # (capture 20h27 : fetch appele, aucun filament affiche).
        "command": "push_status", "msg": 0,
        "printer_type": "snapmaker-snapmaker-u1",
        "sequence_id": str(int(time.time())),
        "gcode_state": gcode_state,
        "nozzle_temper": float(extruder.get("temperature") or 0),
        "nozzle_target_temper": float(extruder.get("target") or 0),
        "bed_temper": float(bed.get("temperature") or 0),
        "bed_target_temper": float(bed.get("target") or 0),
        "mc_percent": max(0, min(100, percent)),
        "mc_remaining_time": 0,
        "layer_num": int(info.get("current_layer") or 0),
        "total_layer_num": int(info.get("total_layer") or 0),
        "subtask_name": str(stats.get("filename") or ""),
        "print_error": 0,
        # Stockage virtuel Moonraker toujours present : sans ce
        # champ, Orca parse "pas de carte" et le dialogue synchro
        # peut refuser de mapper (controle stockage).
        "sdcard": True,
    }
    if state is not None:
        print_obj["ams"] = ams_payload(state)
    diameters = list(_AGENT_LIVE.get("nozzle_diameters") or [])
    if len(diameters) >= 4:
        # U1 = 4 tetes : sans ce bloc, Orca garde 1 extrudeur
        # par defaut et update_sync_status refuse le compte
        # du profil (4 buses). Diametres relus du profil,
        # temperatures T1 reelles, autres inconnues a 0,
        # aucun filament invente (snow/star inconnus).
        temp = int(round(float(extruder.get("temperature") or 0)))
        target = int(round(float(extruder.get("target") or 0)))
        print_obj["device"] = {
            "type": 1,
            "nozzle": {
                "exist": 15, "state": 0,
                "info": [{"id": i, "diameter": float(diameters[i]),
                          "type": "N/A", "stat": 0}
                         for i in range(4)]},
            "extruder": {
                "state": 4 | (15 << 15),
                "info": [{"id": i, "filam_bak": [], "info": 8,
                          "temp": ((target << 16) | temp) if i == 0 else 0,
                          "spre": 65535, "snow": 65535,
                          "star": 65535, "stat": 0, "hnow": i}
                         for i in range(4)]}}
    # Version ota : is_info_ready(check_version) d'Orca exige
    # module_vers non vide ; l'agent Moonraker officiel met un
    # placeholder equivalent dans son build_ams_payload.
    return {"print": print_obj,
            "info": {"command": "get_version",
                     "sequence_id": print_obj["sequence_id"],
                     "module": [{"name": "ota",
                                 "sw_ver": VERSION,
                                 "sn": "MultiACE-U1",
                                 "hw_ver": "1.0"}]}}


def _http_json(host, path, method="GET", timeout=8, body=None):
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(origin_of(host) + path,
                                 data=data, headers=headers,
                                 method=method)
    with _OPENER.open(req, timeout=timeout) as resp:
        raw = resp.read()
    return json.loads(raw.decode("utf-8")) if raw else {}


def moonraker_status(host):
    data = _http_json(
        host,
        "/printer/objects/query?print_stats&virtual_sdcard"
        "&extruder&heater_bed", timeout=6)
    result = data.get("result") or {}
    return result.get("status") or {}


def upload_gcode(host, path, name, start=False, progress=None,
                 cancel=None):
    """Envoi Moonraker (meme voie que le plugin principal)."""
    name = os.path.basename(str(name or path or "print.gcode"))
    if not re.search(r"\.(gcode|gco|g)$", name, re.IGNORECASE):
        name += ".gcode"
    safe = re.sub(r"[\x00-\x1f\x7f\"\\/]", "_", name)[-180:]
    boundary = "----MultiACEU1Sync" + uuid.uuid4().hex
    head = b""
    if start:
        head += ("--%s\r\nContent-Disposition: form-data; "
                 "name=\"print\"\r\n\r\ntrue\r\n"
                 % boundary).encode("ascii")
    head += ("--%s\r\nContent-Disposition: form-data; "
             "name=\"root\"\r\n\r\ngcodes\r\n"
             % boundary).encode("ascii")
    head += ("--%s\r\nContent-Disposition: form-data; name=\"file\"; "
             "filename=\"%s\"\r\nContent-Type: "
             "application/octet-stream\r\n\r\n"
             % (boundary, safe)).encode("utf-8")
    tail = ("\r\n--%s--\r\n" % boundary).encode("ascii")
    size = os.path.getsize(path)

    def body():
        yield head
        sent = len(head)
        total = len(head) + size + len(tail)
        with open(path, "rb") as f:
            while True:
                if cancel is not None and cancel():
                    raise SyncError("envoi annule")
                chunk = f.read(1 << 20)
                if not chunk:
                    break
                yield chunk
                sent += len(chunk)
                if progress:
                    progress(sent, total)
        yield tail
        if progress:
            progress(total, total)

    req = urllib.request.Request(
        origin_of(host) + "/server/files/upload", data=body(),
        method="POST",
        headers={"Content-Type": "multipart/form-data; boundary="
                 + boundary,
                 "Content-Length": str(len(head) + size + len(tail))})
    with _OPENER.open(req, timeout=3600) as resp:
        raw = resp.read()
    try:
        return json.loads(raw.decode("utf-8"))
    except ValueError:
        return {"ok": True}


_pa = getattr(orca, "printer_agent", None)
_AgentBase = _pa.PrinterAgentBase if _pa is not None else object


class MultiAceU1Agent(_AgentBase):
    """Agent imprimante MultiACE U1 : ACE dans la synchro native."""

    # Pas de __init__ : la base C++ OrcaSlicer doit s'initialiser
    # seule, sinon l'activation échoue silencieusement (règle
    # prouvée du plugin principal). État paresseux dans __dict__.
    def _s(self):
        d = self.__dict__
        if "_sync_state" not in d:
            d["_sync_state"] = {
                "callbacks": {}, "selected": "", "host": "",
                "dev_id": "", "identity_from_orca": False,
                "_state_cache": None,
                "_state_at": 0.0, "_stop": threading.Event(),
                "_thread": None, "_lock": threading.Lock()}
        return d["_sync_state"]

    @property
    def callbacks(self):
        return self._s()["callbacks"]

    @callbacks.setter
    def callbacks(self, value):
        self._s()["callbacks"] = value

    @property
    def selected(self):
        return self._s()["selected"]

    @selected.setter
    def selected(self, value):
        self._s()["selected"] = value

    @property
    def host(self):
        return self._s()["host"]

    @host.setter
    def host(self, value):
        self._s()["host"] = value

    @property
    def dev_id(self):
        return self._s()["dev_id"]

    @dev_id.setter
    def dev_id(self, value):
        self._s()["dev_id"] = value

    @property
    def identity_from_orca(self):
        return self._s()["identity_from_orca"]

    @identity_from_orca.setter
    def identity_from_orca(self, value):
        self._s()["identity_from_orca"] = bool(value)

    @property
    def _state_cache(self):
        return self._s()["_state_cache"]

    @_state_cache.setter
    def _state_cache(self, value):
        self._s()["_state_cache"] = value

    @property
    def _state_at(self):
        return self._s()["_state_at"]

    @_state_at.setter
    def _state_at(self, value):
        self._s()["_state_at"] = value

    @property
    def _stop(self):
        return self._s()["_stop"]

    @_stop.setter
    def _stop(self, value):
        self._s()["_stop"] = value

    @property
    def _thread(self):
        return self._s()["_thread"]

    @_thread.setter
    def _thread(self, value):
        self._s()["_thread"] = value

    @property
    def _lock(self):
        return self._s()["_lock"]

    @_lock.setter
    def _lock(self, value):
        self._s()["_lock"] = value

    # -- identification -------------------------------------------------
    def get_name(self):
        return AGENT_NAME

    def get_agent_info(self):
        return _pa.AgentInfo(
            AGENT_ID, AGENT_NAME, VERSION,
            "Snapmaker U1 + multiACE : les ACE dans la "
            "synchronisation filament native d'OrcaSlicer")

    # -- callbacks hote ---------------------------------------------------
    def _store(self, key, fn):
        self.callbacks[key] = fn
        # Callbacks recus = agent reellement actif dans Orca
        # (case experimentale cochee + profil regle). Detache
        # (fn None) = plus actif. Sert au diagnostic exact.
        if fn is not None and key in ("ssdp", "local_connect",
                                      "local_message"):
            _AGENT_LIVE["live"] = True
        elif fn is None and key == "local_message":
            _AGENT_LIVE["live"] = False
        labels = {"subscribe_failure": "subscribe_failure (branchement, pas un échec)",
                  "server_error": "server_error (branchement, pas une erreur serveur)"}
        note_event("callback %s %s" % (
            labels.get(key, key), "reçu" if fn else "retiré"))
        return 0

    def set_on_ssdp_msg_fn(self, fn):
        return self._store("ssdp", fn)

    def set_on_local_connect_fn(self, fn):
        return self._store("local_connect", fn)

    def set_on_local_message_fn(self, fn):
        return self._store("local_message", fn)

    def set_on_message_fn(self, fn):
        return self._store("message", fn)

    def set_on_user_message_fn(self, fn):
        return self._store("user_message", fn)

    def set_on_printer_connected_fn(self, fn):
        return self._store("printer_connected", fn)

    def set_on_subscribe_failure_fn(self, fn):
        return self._store("subscribe_failure", fn)

    def set_server_callback(self, fn):
        return self._store("server_error", fn)

    def set_queue_on_main_fn(self, fn):
        return self._store("queue_on_main", fn)

    def _emit(self, key, *args):
        fn = self.callbacks.get(key)
        if fn is None:
            note_event("émission %s impossible : callback absent" % key)
            return False
        queue = self.callbacks.get("queue_on_main")
        try:
            if queue is not None and \
                    threading.current_thread() is not threading.main_thread():
                queue(lambda: fn(*args))
            else:
                fn(*args)
            return True
        except Exception as exc:  # noqa: BLE001
            note_event("émission %s refusée : %s" % (key, exc))
            return False

    # -- decouverte / selection -------------------------------------------
    def start_discovery(self, start, sending=False):
        note_event("start_discovery(%s) appelé par Orca" % bool(start))
        if start:
            hosts = candidate_hosts(self.host)
            preset_http, _port, _dev = preset_address()
            if preset_http:
                hosts = [preset_http] + [h for h in hosts
                                         if h != preset_http]
            if hosts:
                self._announce(hosts[0])
            else:
                note_event("découverte : aucune adresse U1 connue, "
                           "entre-la dans l'onglet MultiACE Sync")
        return True

    def _announce(self, host):
        # Identite stable : meme dev_id pour annonce, connexion,
        # etat et synchro, sinon Orca affiche une machine
        # "Snapmaker U1..." mais attend l'etat d'une autre
        # (Connexion... / N/A, capture utilisateur 20h20).
        wanted = canonical_dev_id(host)
        if wanted and not self.identity_from_orca:
            self.dev_id = wanted
            self.selected = wanted
        _AGENT_LIVE["identity"] = (
            "alignée annonce/sélection/état (%s, port %s)"
            % (self._dev_label(self.dev_id),
               "renseigné" if _split_host_port(self.dev_id)[1]
               else "vide"))
        _machine_diag(name="Snapmaker U1 MultiACE")
        note_event("machine annoncée à Orca : Snapmaker U1 "
                   "MultiACE, modèle snapmaker-snapmaker-u1")
        self._emit("ssdp", json.dumps({
            "dev_id": self.dev_id,
            "dev_name": "Snapmaker U1 MultiACE",
            "dev_ip": self.dev_id or host, "dev_type": "snapmaker-snapmaker-u1",
            "dev_signal": "0", "connect_type": "lan",
            "bind_state": "free", "sec_link": "secure",
            "ssdp_version": "v1",
            "connection_name": "Snapmaker U1 MultiACE"}))

    def get_user_selected_machine(self):
        return self.selected

    def set_user_selected_machine(self, dev_id):
        self.selected = str(dev_id or "")
        host = normalize_host(self.selected)
        if host:
            self.host = host
        if self.selected:
            # Garder l'identite annoncee si Orca choisit cette
            # machine ; ne jamais afficher le dev_id brut (il
            # peut etre l'adresse locale).
            # Orca fait foi : garder une ancienne identite ici
            # enverrait l'etat AMS sur une autre MachineObject
            # que celle selectionnee pour le clic synchro.
            self.dev_id = self.selected
            self.identity_from_orca = True
            _AGENT_LIVE["identity"] = (
                "alignée sur la machine choisie par Orca (%s, "
                "port %s)" % (self._dev_label(self.dev_id),
                              "renseigné"
                              if _split_host_port(self.dev_id)[1]
                              else "vide"))
            _machine_diag(selected="oui",
                          name="Snapmaker U1 MultiACE")
            note_event("machine choisie par Orca : Snapmaker U1 "
                       "MultiACE")
        else:
            _machine_diag(selected="",
                          connection="machine désélectionnée")
            note_event("machine désélectionnée par Orca")
        return 0

    # -- connexion ----------------------------------------------------------
    def connect_printer(self, params):
        """Connexion Snapmaker verifiee, jamais Bambu par defaut.

        Orca peut passer une adresse de profil vide/fausse. On
        essaie les adresses connues (profil, ce plugin, MultiACE
        U1 Pro, Bridge) et on n'annonce "connecte" qu'apres une
        vraie reponse multiACE de la U1. Echec : local_connect=1
        avec le message, aucun faux connecte.
        """
        wanted = normalize_host(getattr(params, "host", "") or "")
        wanted_port = str(getattr(params, "port", "") or "").strip()
        if wanted and wanted_port.isdigit() and wanted_port != "80":
            wanted = dev_id_from_address(wanted, wanted_port)
        wanted_id = str(getattr(params, "dev_id", "") or "")
        # Identite stable : si Orca donne un dev_id, c'est lui
        # partout (annonce deja faite comprise au prochain
        # _announce) ; sinon l'adresse sert d'identite, comme
        # l'exemple officiel Orca.
        self.dev_id = wanted_id or self.dev_id or canonical_dev_id(wanted)
        if wanted_id:
            self.identity_from_orca = True
        self.selected = self.dev_id
        _machine_diag(selected="oui",
                      name="Snapmaker U1 MultiACE",
                      connection="connexion demandée par Orca, "
                                 "vérification de la vraie U1…")
        hosts = candidate_hosts(wanted)
        if not hosts:
            self._emit("local_connect", 1, self.dev_id,
                       "Aucune adresse U1 : entre l'adresse de ta "
                       "Snapmaker U1 dans l'onglet MultiACE Sync.")
            return -1
        note_event("connect_printer appelé par Orca")
        threading.Thread(target=self._connect_verified,
                         args=(hosts,), daemon=True,
                         name="multiace-u1-agent-connect").start()
        return 0

    def _connect_verified(self, hosts):
        last = None
        for host in hosts:
            try:
                state = fetch_state(host)
            except Exception as exc:  # noqa: BLE001
                last = exc
                continue
            self.host = host
            if not self.dev_id:
                self.dev_id = host
            self.selected = self.dev_id
            with self._lock:
                self._state_cache = state
                self._state_at = time.time()
            _AGENT_LIVE["connected"] = True
            _machine_diag(selected="oui",
                          name="Snapmaker U1 MultiACE",
                          connection="connectée, état envoyé à Orca")
            note_event("connexion U1 vérifiée, état envoyé à "
                       "Orca (même machine annoncée/choisie)")
            self._announce(host)
            self._emit("local_connect", 0, self.dev_id, "")
            self._start_polling()
            self._push_state()
            log_event("agent connecte a la Snapmaker U1")
            return
        _AGENT_LIVE["connected"] = False
        _machine_diag(connection="échec : U1 injoignable, "
                                 "voir l'adresse dans l'onglet Sync")
        note_event("connexion U1 impossible : l'onglet Appareil "
                   "peut rester sur Connexion…/N/A")
        self._emit("local_connect", 1, self.dev_id,
                   "Snapmaker U1 injoignable (%s). Verifie "
                   "l'adresse dans l'onglet MultiACE Sync."
                   % (last or "aucune reponse"))
        log_event("agent : connexion U1 impossible (%s)" % last)

    def disconnect_printer(self):
        self._stop.set()
        return 0

    def _start_polling(self):
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._poll_loop, daemon=True,
            name="multiace-u1-agent-status")
        self._thread.start()

    @staticmethod
    def _dev_label(dev_id):
        text = str(dev_id or "")
        if not text:
            return "machine non nommée"
        digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
        return "machine …%s" % digest

    def _emit_status(self, state, moon, why):
        payload = status_payload(state, moon)
        ams = (payload.get("print") or {}).get("ams") or {}
        units = ams.get("ams") or []
        lanes = sum(1 for u in units for t in u.get("tray") or []
                    if t.get("tray_type"))
        dev = self.dev_id or self.host
        sent = self._emit("local_message", dev, json.dumps(payload))
        stamp = time.strftime("%H:%M:%S")
        detail = ("%s · %s · %s · état complet msg=0 · %d unité(s) "
                  "ACE · %d plateau(x) chargé(s) · bits AMS %s / "
                  "plateaux %s · callback local_message %s"
                  % (stamp, why, self._dev_label(dev), len(units),
                     lanes, ams.get("ams_exist_bits", "?"),
                     ams.get("tray_exist_bits", "?"),
                     "émis" if sent else "ABSENT/refusé"))
        _AGENT_LIVE["last_push"] = detail
        _AGENT_LIVE["last_push_at"] = time.time()
        note_event("état ACE poussé avant synchro : " + detail)
        return sent

    def _poll_loop(self):
        # Etat Device leger : Moonraker toutes les 5 s, multiACE
        # seulement toutes les 60 s (lecture legere, aucun reglage
        # de decay71 touche). Echec : on espace, jamais de boucle.
        last_ace = 0.0
        while not self._stop.wait(5):
            host = self.host
            if not host:
                continue
            try:
                moon = moonraker_status(host)
            except Exception:
                self._stop.wait(10)
                continue
            # multiACE relu au plus 1/min, mais l'AMS en cache est
            # repoussé à chaque état : en Pull, la liste ACE est
            # ainsi déjà parsée par Orca avant le clic synchro.
            # Avant, les états sans AMS pouvaient vider la liste.
            state = self._state_cache
            if time.time() - last_ace >= 60:
                try:
                    state = self._ace_state(host, force=True)
                    last_ace = time.time()
                except Exception:
                    state = self._state_cache
            if state is not None:
                self._emit_status(state, moon, "polling")
            else:
                self._emit("local_message", self.dev_id or host,
                           json.dumps(status_payload(None, moon)))

    def _ace_state(self, host=None, force=False):
        host = host or self.host or effective_host()
        with self._lock:
            if (not force and self._state_cache is not None
                    and time.time() - self._state_at < 10):
                return self._state_cache
        state = fetch_state(host)
        with self._lock:
            self._state_cache = state
            self._state_at = time.time()
        return state

    def _push_state(self):
        try:
            state = self._ace_state(force=True)
            try:
                moon = moonraker_status(self.host)
            except Exception:
                moon = {}
            self._emit_status(state, moon, "connexion/demande Orca")
        except Exception as exc:  # noqa: BLE001
            note_event("lecture ACE impossible avant synchro : %s" % exc)
            log_event("agent : lecture ACE impossible (%s)" % exc)

    # -- synchronisation filament native (la demande de utilisateur) -----------
    def get_filament_sync_mode(self):
        # Pull, pas Subscription : retour utilisateur 20h37, en
        # Subscription l'etat complet ACE etait bien pousse
        # (2 unites, 8 plateaux, bits 3/FF) mais le clic icone
        # synchro ne declenchait rien, ni fetch ni fenetre.
        # Docs/code officiels Orca : Subscription recharge la
        # liste a chaque message LAN, Pull appelle
        # fetch_filament_info au clic ; les agents integres
        # Moonraker/Snapmaker sont en Pull. On garde donc Pull
        # pour le clic/fenetre, ET l'etat complet msg=0 pousse
        # des la connexion/polling : la liste ACE est deja
        # parsee par Orca avant le clic, fetch repond depuis
        # le cache frais sans attendre le reseau.
        _AGENT_LIVE["pull_calls"] = int(
            _AGENT_LIVE.get("pull_calls") or 0) + 1
        _AGENT_LIVE["last_pull_at"] = time.time()
        note_event("mode Pull demandé par Orca (affichage bouton "
                   "au chargement ou clic synchro, pas une "
                   "preuve de clic)")
        return _pa.FilamentSyncMode.Pull

    def fetch_filament_info(self, dev_id, sync_mode=None):
        """Orca clique l'icone synchro : on envoie les ACE, Orca
        ouvre sa fenetre avec ACE 1, ACE 2... et synchronise
        Preparer lui-meme. False si la U1 ne repond pas : aucun
        faux plateau invente."""
        hosts = candidate_hosts(self.host)
        if not hosts:
            note_event("fetch_filament_info : aucune adresse U1, "
                       "rien envoyé à Orca")
            log_event("synchro native : aucune adresse U1")
            return False
        state = None
        host = hosts[0]
        source = "lecture U1"
        # Cache frais d'abord : l'etat complet a deja ete pousse
        # avant le clic, fetch doit repondre tout de suite pour
        # qu'Orca ouvre sa fenetre avec la liste deja parsee.
        if (self._state_cache is not None
                and time.time() - self._state_at < 65):
            state = self._state_cache
            source = "cache frais (état déjà poussé avant le clic)"
        for host in ([] if state is not None else hosts):
            try:
                state = self._ace_state(host, force=True)
                break
            except Exception as exc:  # noqa: BLE001
                log_event("synchro native : U1 illisible (%s)" % exc)
                if "Autorise l'acces reseau" in str(exc):
                    note_event("autorisation réseau U1 à accepter "
                               "dans Plugins → Permissions")
        if state is None:
            note_event("fetch_filament_info : U1 illisible, "
                       "rien envoyé à Orca (voir autorisation "
                       "réseau / adresse dans l'onglet Sync)")
            return False
        self.host = host
        lanes = sync_lanes(state)
        if not lanes:
            note_event("fetch_filament_info : aucun ACE lu sur la "
                       "U1, rien envoyé à Orca")
            log_event("synchro native : aucun ACE lu")
            return False
        try:
            moon = moonraker_status(host)
        except Exception:
            moon = {}
        _machine_diag(selected="oui",
                      name="Snapmaker U1 MultiACE")
        wanted = str(dev_id or self.dev_id or host)
        if wanted:
            # L'etat doit partir sur la MachineObject du clic,
            # pas sur une ancienne identite annoncee.
            self.dev_id = wanted
            self.selected = wanted
            self.identity_from_orca = True
        _AGENT_LIVE["fetch_calls"] = int(
            _AGENT_LIVE.get("fetch_calls") or 0) + 1
        stamp = time.strftime("%H:%M:%S")
        fetch_detail = (
            "%s · %s · %d voies ACE · machine choisie oui · "
            "connexion agent %s · mode Pull · %s"
            % (stamp, self._dev_label(wanted), len(lanes),
               _AGENT_LIVE.get("connection") or "?", source))
        _AGENT_LIVE["last_fetch"] = fetch_detail
        _AGENT_LIVE["last_fetch_at"] = time.time()
        note_event("fetch_filament_info appelé par Orca : "
                   + fetch_detail)
        # Etat complet repousse tout de suite ; la liste deja
        # parsee avant le clic sert a la fenetre, ce message
        # rafraichit ensuite en CallAfter.
        sent = self._emit_status(state, moon, "fetch Orca")
        if sent:
            _AGENT_LIVE["fetched"] = True
            try:
                take_over_from_main()
            except Exception:
                pass
        log_event("synchro native : %d voies ACE envoyees a Orca "
                  "(mode %s)" % (len(lanes), mode_of(state) or "?"))
        return bool(sent)

    def get_camera_stream_mode(self):
        # Camera U1 reelle : snapshot HTTP de la U1 (meme voie que
        # le plugin principal), pas "aucune camera" qui faisait
        # afficher "controle non pris en charge" par Orca.
        return _pa.CameraStreamMode.HTTP_SNAPSHOT

    def get_camera_url(self):
        host = self.host or effective_host()
        return origin_of(host) + "/webcam/snapshot.jpg" if host else ""

    def command_start_camera(self, dev_id):
        return 0 if (self.host or effective_host()) else -1

    # -- commandes ------------------------------------------------------------
    def send_message(self, dev_id, json_str, qos=0, flag=0):
        return self._command(json_str)

    def send_message_to_printer(self, dev_id, json_str, qos=0, flag=0):
        return self._command(json_str)

    # -- controles Orca (capture utilisateur 19h01) -------------------------
    # Avant : seuls gcode_line/pause/resume/stop/push_status etaient
    # traduits, tout le reste repondait -7010 et Orca affichait
    # "Ce controle n'est pas pris en charge sur cette imprimante".
    # Maintenant chaque controle connu part en vraie commande
    # U1/Moonraker (ou lecture ACE pour rafraichir), bornes comprises.
    # Aucun reglage multiACE touche : commandes demandees par
    # l'utilisateur dans Orca seulement, comme le plugin principal.
    def _gcode(self, script):
        host = self.host or effective_host()
        if not host or not str(script or "").strip():
            return -1
        try:
            _http_json(host, "/printer/gcode/script?script="
                       + urllib.parse.quote(str(script)),
                       method="POST")
        except Exception:
            return -1
        return 0

    @staticmethod
    def _num(value, low, high):
        try:
            return max(low, min(high, float(value)))
        except (TypeError, ValueError):
            return None

    def _head_for_ace(self, state, ace):
        """Tete reliee a cet ACE selon l'etat reel, sinon None."""
        for head, wired in _head_ace_map(state).items():
            if wired == ace:
                return head
        for head, row in _toolhead_rows(state).items():
            if _int_or_none(row.get("ace",
                                    row.get("ace_index"))) == ace:
                return head
        return None

    def command_ams_refresh_rfid(self, dev_id, ams_id, slot_id,
                                 sequence_id=None, lan_mode=True):
        # Rafraichir = relire l'etat ACE reel et le repousser a
        # Orca (la relecture RFID elle-meme est faite par multiACE).
        try:
            self._ace_state(force=True)
        except Exception:
            return -1
        threading.Thread(target=self._push_state, daemon=True,
                         name="multiace-u1-agent-refresh").start()
        return 0

    def command_ams_select_tray(self, dev_id, tray_id,
                                sequence_id=None, lan_mode=True):
        tray = _int_or_none(tray_id)
        if tray is None or tray < 0:
            return -1
        try:
            state = self._ace_state(force=True)
        except Exception:
            return -1
        lanes = sync_lanes(state)
        if tray >= len(lanes):
            return -1
        lane = lanes[tray]
        if lane.get("empty") or lane.get("ace") is None:
            return -7020
        head = lane.get("head")
        if head is None:
            head = self._head_for_ace(state, lane["ace"])
        if head is None:
            # Aucune tete reliee connue : ne pas inventer un
            # chargement sur une mauvaise tete.
            return -7020
        return self._gcode("ACE_LOAD_HEAD HEAD=%d ACE=%d SLOT=%d"
                           % (head, lane["ace"], lane["slot"]))

    def command_ams_calibrate(self, dev_id, ams_id,
                              sequence_id=None, lan_mode=True):
        ace = _int_or_none(ams_id)
        if ace is None or not 0 <= ace <= 3:
            return -1
        try:
            state = self._ace_state(force=True)
        except Exception:
            return -1
        head = self._head_for_ace(state, ace)
        if head is None:
            return -7020
        return self._gcode("ACE_PA_CALIBRATE HEAD=%d FORCE=1" % head)

    def command_xyz_abs(self, dev_id, sequence_id=None,
                        lan_mode=True):
        return self._gcode("G90")

    def command_auto_leveling(self, dev_id, sequence_id=None,
                              lan_mode=True):
        return self._gcode("AUTO_BED_MESH_CALIBRATE")

    def command_go_home(self, dev_id, is_printing=False,
                        supports_mqtt_homing=False,
                        sequence_id=None, lan_mode=True):
        return self._gcode("G28")

    def command_set_bed(self, dev_id, temp,
                        supports_mqtt_bed_ctrl=False,
                        sequence_id=None, lan_mode=True):
        value = self._num(temp, 0, 120)
        return -1 if value is None else self._gcode(
            "M140 S%.0f" % value)

    def command_set_nozzle(self, dev_id, temp, sequence_id=None,
                           lan_mode=True):
        value = self._num(temp, 0, 350)
        return -1 if value is None else self._gcode(
            "M104 S%.0f" % value)

    def command_axis_control(self, dev_id, axis, unit, input_val,
                             speed=0, is_core_xy=False,
                             supports_mqtt_axis_control=False,
                             sequence_id=None, lan_mode=True):
        axis = str(axis or "").strip().upper()
        if axis not in ("X", "Y", "Z", "E"):
            return -1
        value = self._num(input_val, -300, 300)
        if value is None:
            return -1
        feed = self._num(speed, 1, 500) or 50
        move = "G0" if axis == "E" else "G1"
        return self._gcode(
            "G91\n%s %s%.3f F%.0f\nG90"
            % (move, axis, value, feed * 60))

    def _command(self, json_str):
        host = self.host or effective_host()
        if not host:
            return -1
        try:
            data = json.loads(json_str or "{}")
        except ValueError:
            return -7010
        if not isinstance(data, dict):
            return -7010
        # Orca envoie les controles dans plusieurs namespaces
        # (print, system, info, pushing, camera...) : avant, seul
        # "print" etait lu, la lumiere (system.ledctrl) et les
        # demandes d'etat tombaient en "non pris en charge".
        obj = {}
        namespace = ""
        for key in ("print", "system", "info", "pushing",
                    "camera", "xcam"):
            if isinstance(data.get(key), dict):
                obj, namespace = data[key], key
                break
        command = str(obj.get("command") or "")
        try:
            if command == "gcode_line":
                script = str(obj.get("param") or "")
                if not script:
                    return -7010
                return self._gcode(script)
            if command in ("pause", "resume", "stop"):
                _http_json(host, "/printer/print/" + command,
                           method="POST")
            elif command in ("push_status", "pushall",
                             "get_version"):
                threading.Thread(target=self._push_state,
                                 daemon=True,
                                 name="multiace-u1-agent-push").start()
            elif command == "ledctrl":
                mode = str(obj.get("led_mode") or "").lower()
                if mode not in ("on", "off"):
                    return -7010
                _http_json(host, "/multiace/api/print-control",
                           method="POST",
                           body={"verb": "light",
                                 "value": 100 if mode == "on" else 0})
            elif command == "print_speed":
                levels = {"1": 50, "2": 100, "3": 124, "4": 166}
                percent = levels.get(str(obj.get("param") or ""))
                if percent is None:
                    return -7010
                return self._gcode("M220 S%d" % percent)
            elif command == "back_to_center":
                return self._gcode("G28 X Y")
            elif command == "set_bed_temp":
                return self.command_set_bed(
                    "", obj.get("temp", obj.get("param")))
            elif command in ("set_nozzle_temp", "set_extruder_temp"):
                return self.command_set_nozzle(
                    "", obj.get("temp", obj.get("param")))
            elif command == "ams_control":
                action = str(obj.get("param") or "").lower()
                if action in ("resume", "pause"):
                    _http_json(host, "/printer/print/" + action,
                               method="POST")
                elif action in ("reset", "done", "abort"):
                    threading.Thread(
                        target=self._push_state, daemon=True,
                        name="multiace-u1-agent-push").start()
                else:
                    return -7010
            elif command == "ams_change_filament":
                tray = obj.get("target", obj.get("tray_id"))
                if tray is None and obj.get("ams_id") is not None:
                    tray = int(obj["ams_id"]) * 4 + int(
                        obj.get("slot_id") or 0)
                return self.command_ams_select_tray("", tray)
            elif command in ("ams_filament_setting",
                             "ams_user_setting",
                             "ipcam_record_set", "ipcam_timelapse",
                             "xcam_control_set"):
                # Reglages propres a Bambu sans equivalent U1 :
                # etat reel repoussee, aucun reglage multiACE
                # touche, pas d'avertissement bloquant.
                threading.Thread(target=self._push_state,
                                 daemon=True,
                                 name="multiace-u1-agent-push").start()
            elif command == "calibration":
                return self.command_auto_leveling("")
            else:
                log_event("controle Orca inconnu ignore : %s.%s"
                          % (namespace or "?", command or "?"))
                return -7010
        except Exception:
            return -1
        return 0

    # -- envois / impressions --------------------------------------------------
    def _job(self, params, update_fn, cancel_fn, start):
        host = self.host or effective_host()
        path = str(getattr(params, "filename", "") or "")
        if not host or not path or not os.path.isfile(path):
            return -1
        name = str(getattr(params, "project_name", "") or "") \
            or os.path.basename(path)
        if name == "verify_job":
            try:
                _http_json(host, "/printer/info", timeout=6)
                return 0
            except Exception:
                return -1
        if not re.search(r"\.(gcode|gco|g)$", name, re.IGNORECASE):
            name += ".gcode"

        def progress(sent, total):
            if update_fn is not None:
                try:
                    update_fn(1, int(sent * 100 / max(1, total)),
                              "Envoi vers la U1...")
                except Exception:
                    pass

        def cancelled():
            try:
                return bool(cancel_fn is not None and cancel_fn())
            except Exception:
                return False

        try:
            if update_fn is not None:
                update_fn(0, 0, "Preparation...")
            upload_gcode(host, path, name, start=start,
                         progress=progress, cancel=cancelled)
        except Exception as exc:  # noqa: BLE001
            log_event("agent : envoi impossible (%s)" % exc)
            return -1
        if update_fn is not None:
            try:
                update_fn(2, 100, "Envoye a la U1")
            except Exception:
                pass
        return 0

    def start_send_gcode_to_sdcard(self, params, update_fn=None,
                                   cancel_fn=None, wait_fn=None):
        return self._job(params, update_fn, cancel_fn, start=False)

    def start_local_print(self, params, update_fn=None, cancel_fn=None):
        return self._job(params, update_fn, cancel_fn, start=True)

    def start_print(self, params, update_fn=None, cancel_fn=None,
                    wait_fn=None):
        return self._job(params, update_fn, cancel_fn, start=True)

    def start_local_print_with_record(self, params, update_fn=None,
                                      cancel_fn=None, wait_fn=None):
        return self._job(params, update_fn, cancel_fn, start=True)

    def start_sdcard_print(self, params, update_fn=None, cancel_fn=None):
        host = self.host or effective_host()
        name = str(getattr(params, "filename", "")
                   or getattr(params, "project_name", "") or "")
        if not host or not name:
            return -1
        try:
            _http_json(host, "/printer/print/start?filename="
                       + urllib.parse.quote(os.path.basename(name)),
                       method="POST")
        except Exception:
            return -1
        return 0

    # -- liaison / certificats : rien a faire sur la U1 -------------------------
    def bind_detect(self, dev_ip, sec_link, detect):
        host = normalize_host(dev_ip) or effective_host()
        detect.dev_id = host
        detect.dev_name = "Snapmaker U1 MultiACE"
        detect.model_id = "snapmaker-snapmaker-u1"
        detect.connect_type = "lan"
        detect.bind_state = "free"
        return 0

    def check_cert(self):
        return 0

    def ping_bind(self, ping_code):
        return 0

    def bind(self, dev_ip, dev_id, dev_model, sec_link, timezone,
             improved, update_fn):
        return 0

    def unbind(self, dev_id):
        return 0

    def request_bind_ticket(self):
        return (0, "")


def _permission_targets(hosts):
    """Cibles exactes Orca pour les adresses U1 deja connues.

    Docs officielles Orca (Registry / Plugin Audit Hook) :
    network_http prend des URL, network_socket des adresses au
    format str(tuple). Une origine http://hote couvre les chemins
    multiACE/Moonraker de cette U1 ; le tuple couvre le socket
    HTTP sous-jacent. Aucun motif generique n'est promis par
    l'API : une nouvelle adresse doit etre declaree au prochain
    chargement, d'ou le redemarrage demande apres saisie.
    """
    http, sockets = [], []
    for value in hosts or []:
        host = normalize_host(value)
        if not host:
            continue
        origin = origin_of(host)
        if origin not in http:
            http.append(origin)
        parts = urllib.parse.urlsplit(origin)
        target = str((parts.hostname or "", parts.port or 80))
        if target not in sockets:
            sockets.append(target)
    return http, sockets


def _fs_permission_targets():
    """Arbres fichiers etroits : reglages Sync + notre bundle.

    Orca n'autorise les chemins fichiers que declares ici, en
    cibles exactes ou arbres <dossier>/*. On ne demande ni tout
    le dossier Orca ni les presets utilisateur : seulement
    multiace_u1_sync et user/<compte>/_local/multiace-u1-sync.
    """
    targets = []
    try:
        root = data_dir()
    except Exception:
        return targets
    targets.append(os.path.join(root, "multiace_u1_sync", "*"))
    folders = []
    try:
        folders = [x for x in sorted(os.listdir(
            os.path.join(root, "user")))
            if os.path.isdir(os.path.join(root, "user", x))]
    except Exception:
        folders = []
    if "default" not in folders:
        folders.append("default")
    for folder in folders:
        targets.append(os.path.join(
            root, "user", folder, "_local", DIRECT_BUNDLE_ID, "*"))
    return targets


def _declare_permissions_at_registration():
    """Declaration unique, pendant register_capabilities seulement.

    C'est le seul contexte autorise par Orca ("plugin discovery
    context") : l'appeler depuis connect_printer,
    fetch_filament_info, l'onglet ou un thread leve ValueError
    (capture utilisateur 2026-12-25 20h14). On declare donc ici
    toutes les adresses deja connues avant decouverte : reglages
    de ce plugin, MultiACE U1 Pro, Bridge et profil Orca.
    Reseau U1 + threading + fichiers etroits (reglages Sync et
    bundle local MultiACE seulement), aucune permission
    process. Pas de permission tools : orca.host.tools
    n'existe pas dans Orca 2.5.4 (capture 21h09).
    """
    try:
        hosts = candidate_hosts()
    except Exception:
        hosts = []
    http, sockets = _permission_targets(hosts)
    fs = _fs_permission_targets()
    attempts = [
        {"threading": True, "network_http": http,
         "network_socket": sockets,
         "fs_read": fs, "fs_readwrite": fs},
        {"threading": True, "network_http": http,
         "network_socket": sockets},
        {"threading": True, "network_http": http},
        {"threading": True},
    ]
    for kwargs in attempts:
        try:
            orca.request_permissions(**kwargs)
        except TypeError:
            continue
        except Exception as exc:  # noqa: BLE001
            note_event("déclaration permission réseau refusée "
                       "au chargement : %s" % exc)
            return False
        _DECLARED_HOSTS.clear()
        _DECLARED_HOSTS.update(
            h for h in (normalize_host(x) for x in hosts) if h)
        if http:
            note_event("permission réseau déclarée au chargement "
                       "pour %d adresse(s) U1 connue(s)" % len(http))
        else:
            note_event("aucune adresse U1 connue : entre-la dans l'onglet")
        return True
    note_event("déclaration permission réseau impossible au "
               "chargement : vérifie Plugins → Permissions")
    return False


def _restart_note_for_host(host):
    host = normalize_host(host)
    if host and host not in _DECLARED_HOSTS:
        return " Nouvelle adresse enregistrée."
    return ""


# ------------------------------------------------- onglet d'aide / test
# Petit onglet seulement pour l'adresse, les etapes et prouver la
# lecture ACE. La synchronisation elle-meme se fait dans la fenetre
# native d'Orca, comme dans la video de utilisateur.

PAGE = r"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<style>
:root{color-scheme:dark!important}
*{box-sizing:border-box}
html,body{background:#06281f!important;color:#ffffff!important}
body{font-family:system-ui,sans-serif;margin:0;padding:18px;font-size:15px;line-height:1.5}
h1,h2,h3,p,li,div,span,b,strong,label{color:#ffffff!important}
h1{font-size:20px;margin:0 0 6px}
.card{background:#0b3d2e!important;color:#ffffff!important;border:1px solid #34d399;border-radius:14px;padding:14px;margin:12px 0}
ol{margin:6px 0;padding-left:22px;line-height:1.55}
a{color:#a7f3d0!important}
input:not([type=color]):not([type=checkbox]):not([type=radio]){width:260px;max-width:100%;padding:9px;border-radius:9px;border:1px solid #34d399;background:#021a13!important;color:#ffffff!important;font-size:15px}
input::placeholder{color:#d1fae5!important;opacity:1!important}
button{background:#10b981!important;color:#021a13!important;border:0;border-radius:999px;padding:10px 18px;font-weight:800;cursor:pointer;font-size:15px}
button:hover,button:focus-visible{outline:3px solid #a7f3d0;outline-offset:2px}
button:disabled{opacity:.78!important;cursor:default}
.lanes{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.lane{background:#06281f!important;color:#ffffff!important;border:1px solid #a7f3d0;border-radius:10px;padding:8px 10px;min-width:118px}
.dot{display:inline-block;width:14px;height:14px;border-radius:50%;border:1px solid #fff;vertical-align:-2px;margin-right:6px}
#msg,#setup{color:#ffffff!important;white-space:pre-wrap;line-height:1.5}
.small{color:#eafff3!important;opacity:1!important;font-size:13.5px}
::selection{background:#2563eb!important;color:#ffffff!important}
</style></head><body>
<h1>MultiACE U1 — synchronisation native</h1>
<div style="font-size:22px;font-weight:800;color:#7CFC9B">Version 0.3.15-test</div>
<div class="small">Plugin intégré à MultiACE U1 Slicer, rien à installer.</div>
<div class="small">Les ACE arrivent dans la fenêtre d'Orca
« Synchroniser les informations de filament AMS », comme dans ta vidéo.
Plus d'assistant, plus de fermeture d'Orca, plus de copie de projet.</div>
<div class="card"><b>État de ton profil Orca</b>
<div id="setup" style="margin-top:8px;line-height:1.5;white-space:pre-wrap">Lecture…</div></div>
<div class="card"><b>Couleurs ACE + têtes origine dans Préparer</b>
<div class="small">Dans <b>Préparer</b>, clique l’icône <b>synchronisation</b> à côté de <b>Filament</b> : toutes les couleurs disponibles selon ton installation arrivent aux vraies couleurs, badges et objet compris. Pas besoin de fermer le logiciel, pas besoin d’ajouter les filaments à la main.</div>
<button onclick="diag()">Actualiser l’état</button></div>
<div class="card"><b>Adresse de la U1</b><br><br>
<input id="host" placeholder="192.168.1.50">
<button onclick="read()">Tester la lecture ACE + têtes origine</button>
<div id="msg" style="margin-top:10px">Lecture…</div>
<div class="lanes" id="lanes"></div></div>
<script>
function send(o){window.orca.postMessage(JSON.stringify(o));}
function diag(){send({type:'diag',host:document.getElementById('host').value});}
function read(){send({type:'read',host:document.getElementById('host').value});}
window.orca.onMessage(function(raw){
  var d=typeof raw==='string'?JSON.parse(raw):raw;
  if(d.host)document.getElementById('host').value=d.host;
  document.getElementById('msg').textContent=d.message||'';
  if(d.setup)document.getElementById('setup').textContent=
    ('Version du plugin : '+(d.setup.version||'?')+'\n')+
    (d.setup.duplicate_warning?(d.setup.duplicate_warning+'\n'):'')+
    (d.setup.message||'');
  var box=document.getElementById('lanes');box.innerHTML='';
  (d.lanes||[]).forEach(function(l){
    var div=document.createElement('div');div.className='lane';
    div.innerHTML='<span class="dot" style="background:'+
      (l.color||'transparent')+'"></span><b>'+l.label+'</b><br>'+
      (l.empty?'vide':(l.material||'')+' '+(l.brand||''));
    box.appendChild(div);});
});
send({type:'init'});
</script></body></html>"""


class MultiAceSyncPage(orca.pages.PagesPluginCapabilityBase):
    """Onglet d'aide : etapes + preuve de lecture ACE."""

    def on_load(self):
        _STOP.clear()
        _capture_host_diag()

    def on_unload(self):
        _STOP.set()

    def get_name(self):
        return TAB_NAME

    def get_icon(self):
        try:
            folder = storage_dir()
            name = "multiace_sync_%s.svg" % hashlib.sha1(
                ICON_SVG.encode("utf-8")).hexdigest()[:10]
            path = os.path.join(folder, name)
            if not os.path.isfile(path):
                with open(path, "w", encoding="utf-8") as f:
                    f.write(ICON_SVG)
            return path
        except Exception:
            return ""

    def get_default_config(self):
        return {}

    def get_ui(self):
        return PAGE

    def on_message(self, data):
        _capture_host_diag()
        try:
            if isinstance(data, str):
                data = json.loads(data)
        except ValueError:
            return
        if not isinstance(data, dict):
            return
        host = normalize_host(data.get("host")) or effective_host()
        if normalize_host(data.get("host")):
            try:
                save_own_host(host)
            except Exception:
                pass
        def worker():
            if data.get("type") == "diag":
                try:
                    self.post_message({
                        "setup": setup_status(), "host": host,
                        "message": "État actualisé.",
                        "lanes": []})
                except Exception:
                    pass
                return
            if data.get("type") == "direct":
                try:
                    raise SyncError("Bouton retiré : utilise l’icône synchronisation dans Préparer.")
                    result = None
                    payload = {
                        "setup": result["setup"],
                        "host": result["host"],
                        "message": result["message"],
                        "lanes": [dict(lane, label=lane_label(lane))
                                  for lane in result["lanes"]]}
                except Exception as exc:  # noqa: BLE001
                    payload = {"setup": setup_status(),
                               "host": host, "lanes": [],
                               "message": "%s" % exc}
                try:
                    self.post_message(payload)
                except Exception:
                    pass
                return
            if data.get("type") == "activate":
                try:
                    result = activate_sync(host)
                    payload = {
                        "setup": result["setup"],
                        "host": result["host"],
                        "message": result["message"] + _restart_note_for_host(result["host"]),
                        "lanes": [dict(lane, label=lane_label(lane))
                                  for lane in result["lanes"]]}
                except Exception as exc:  # noqa: BLE001
                    payload = {"setup": setup_status(),
                               "host": host, "lanes": [],
                               "message": "%s" % exc}
                try:
                    self.post_message(payload)
                except Exception:
                    pass
                return
            try:
                state = fetch_state(host)
                lanes = sync_lanes(state)
                payload = {
                    "setup": setup_status(),
                    "host": host,
                    "message": "%d filaments lus (mode %s : "
                               "%d ACE + %d tête(s) origine). "
                               "Maintenant : Préparer → icône de "
                               "synchronisation à côté de Filament."
                               % (len(lanes),
                                  mode_of(state) or "?",
                                  sum(1 for x in lanes
                                      if x.get("source") == "ace"),
                                  sum(1 for x in lanes
                                      if x.get("source") == "feeder"))
                               + _restart_note_for_host(host),
                    "lanes": [dict(lane, label=lane_label(lane))
                              for lane in lanes]}
            except Exception as exc:  # noqa: BLE001
                payload = {"setup": setup_status(),
                           "host": host, "lanes": [],
                           "message": "Lecture impossible : %s" % exc}
            try:
                self.post_message(payload)
            except Exception:
                pass

        threading.Thread(target=worker, daemon=True,
                         name="multiace-u1-sync-read").start()


@orca.plugin
class MultiAceU1SyncOrca(orca.base):
    def register_capabilities(self):
        _capture_host_diag()
        if _detect_duplicate_registration():
            # Doublon reel (capture 21h09 : meme version x2) :
            # deux exemplaires = deux agents/pages, le fetch
            # peut arriver sur l'autre copie et le diagnostic
            # de cette page ne le voit pas. Le premier garde
            # la main ; celui-ci n'enregistre rien. Fermer
            # Orca, supprimer les copies en trop dans
            # Plugins, rouvrir : un seul enregistrement.
            note_event("doublon Sync : cet exemplaire "
                       "n'enregistre rien, le premier garde la main")
            return
        note_event("plugin Sync %s chargé" % VERSION)
        # Seul moment autorise pour declarer les permissions.
        _declare_permissions_at_registration()
        orca.register_capability(MultiAceSyncPage)
        # v2.5.7: no Python printer agent. The native agent resolves the
        # legacy "multiace_u1" profile id and reads IP/multiace itself on
        # the Prepare sync click. This page is read-only diagnostic only.
        _AGENT_LIVE["registered"] = False
        note_event("synchro native Préparer, aucun agent plugin")
