# -*- coding: utf-8 -*-

import xbmc
import xbmcgui
import xbmcaddon
import xbmcvfs

import json
import os
import copy
import hashlib
import io
import urllib.request
import zipfile
import xml.etree.ElementTree as ET


# =========================================
# BALKANHOOD 0.2.6 DEVELOPMENT
# =========================================

ADDON = xbmcaddon.Addon()
ADDON_PATH = ADDON.getAddonInfo("path")
ADDON_ID = ADDON.getAddonInfo("id")

PROFILE_PATH = xbmcvfs.translatePath(
    ADDON.getAddonInfo("profile")
)

PREFERENCES_FILE = os.path.join(
    PROFILE_PATH,
    "preferences.json"
)

BACKUP_FOLDER = os.path.join(
    PROFILE_PATH,
    "backups"
)

BACKUP_FILE = os.path.join(
    BACKUP_FOLDER,
    "balkanhood_backup.json"
)

DOWNLOAD_FOLDER = os.path.join(
    PROFILE_PATH,
    "repository_downloads"
)

ELEMENTUM_ID = "plugin.video.elementum"
ELEMENTUM_REPOSITORY_ID = "repository.elementumorg"

BEE_ID = "plugin.video.playlistbee"

ELEMENTUM_REPOSITORY_VERSION = "0.0.9"

ELEMENTUM_REPOSITORY_URL = (
    "https://github.com/ElementumOrg/"
    "repository.elementumorg/releases/download/"
    "v0.0.9/repository.elementumorg-0.0.9.zip"
)

ELEMENTUM_REPOSITORY_SHA256 = (
    "3e2103a64b8c689b93ab95d25a2014e9a0f063559b2311c0a55fbf50b4224c14"
)


# =========================================
# DEFAULT PREFERENCES
# =========================================

DEFAULT_PREFERENCES = {
    "language": "en",
    "theme": "purple",
    "home_addons": [ELEMENTUM_ID],
    "selected_addons": [ELEMENTUM_ID],
    "wizard_completed": False
}


# =========================================
# TRANSLATIONS
# =========================================

TRANSLATIONS = {

    "en": {
        "main": {
            100: "HOME",
            101: "DISCOVER ADDONS",
            102: "INSTALLED ADDONS",
            103: "REPOSITORIES",
            104: "UPDATES",
            105: "SETTINGS",
            106: "SETUP WIZARD"
        },
        "titles": {
            ELEMENTUM_ID: "ELEMENTUM",
            "pvr.iptvsimple": "IPTV SIMPLE CLIENT",
            "service.subtitles.opensubtitles-com": "OPENSUBTITLES",
            "script.radioparadise": "RADIO PARADISE",
            BEE_ID: "BEE"
        },
        "descriptions": {
            ELEMENTUM_ID: "Watch your favourite content",
            "pvr.iptvsimple": "Manage your IPTV channels",
            "service.subtitles.opensubtitles-com": "Find subtitles for your content",
            "script.radioparadise": "Listen to Radio Paradise",
            BEE_ID: "Bee add-on"
        },
        "buttons": {
            ELEMENTUM_ID: "OPEN ELEMENTUM",
            "pvr.iptvsimple": "OPEN IPTV",
            "service.subtitles.opensubtitles-com": "OPEN SUBTITLES",
            "script.radioparadise": "OPEN RADIO",
            BEE_ID: "OPEN BEE"
        },
        "install_elementum_repo": "INSTALL ELEMENTUM REPO",
        "elementum_repo_ready": "OPEN REPOSITORIES",
        "install_bee": "INSTALL BEE",
        "not_installed": "NOT INSTALLED"
    },

    "bs": {
        "main": {
            100: "POČETNA",
            101: "OTKRIJ DODATKE",
            102: "INSTALIRANI DODACI",
            103: "REPOZITORIJI",
            104: "AŽURIRANJA",
            105: "POSTAVKE",
            106: "ČAROBNJAK"
        },
        "titles": {
            ELEMENTUM_ID: "ELEMENTUM",
            "pvr.iptvsimple": "IPTV SIMPLE CLIENT",
            "service.subtitles.opensubtitles-com": "OPENSUBTITLES",
            "script.radioparadise": "RADIO PARADISE",
            BEE_ID: "BEE"
        },
        "descriptions": {
            ELEMENTUM_ID: "Pokreni Elementum dodatak",
            "pvr.iptvsimple": "Upravljaj IPTV kanalima",
            "service.subtitles.opensubtitles-com": "Pronađi titlove",
            "script.radioparadise": "Slušaj Radio Paradise",
            BEE_ID: "Bee dodatak"
        },
        "buttons": {
            ELEMENTUM_ID: "OTVORI ELEMENTUM",
            "pvr.iptvsimple": "OTVORI IPTV",
            "service.subtitles.opensubtitles-com": "OTVORI TITLOVE",
            "script.radioparadise": "OTVORI RADIO",
            BEE_ID: "OTVORI BEE"
        },
        "install_elementum_repo": "INSTALIRAJ ELEMENTUM REPO",
        "elementum_repo_ready": "OTVORI REPOZITORIJE",
        "install_bee": "INSTALIRAJ BEE",
        "not_installed": "NIJE INSTALIRAN"
    },

    "hr": {
        "main": {
            100: "POČETNA",
            101: "OTKRIJ DODATKE",
            102: "INSTALIRANI DODACI",
            103: "REPOZITORIJI",
            104: "AŽURIRANJA",
            105: "POSTAVKE",
            106: "ČAROBNJAK"
        },
        "titles": {
            ELEMENTUM_ID: "ELEMENTUM",
            "pvr.iptvsimple": "IPTV SIMPLE CLIENT",
            "service.subtitles.opensubtitles-com": "OPENSUBTITLES",
            "script.radioparadise": "RADIO PARADISE",
            BEE_ID: "BEE"
        },
        "descriptions": {
            ELEMENTUM_ID: "Pokreni Elementum dodatak",
            "pvr.iptvsimple": "Upravljaj IPTV kanalima",
            "service.subtitles.opensubtitles-com": "Pronađi titlove",
            "script.radioparadise": "Slušaj Radio Paradise",
            BEE_ID: "Bee dodatak"
        },
        "buttons": {
            ELEMENTUM_ID: "OTVORI ELEMENTUM",
            "pvr.iptvsimple": "OTVORI IPTV",
            "service.subtitles.opensubtitles-com": "OTVORI TITLOVE",
            "script.radioparadise": "OTVORI RADIO",
            BEE_ID: "OTVORI BEE"
        },
        "install_elementum_repo": "INSTALIRAJ ELEMENTUM REPO",
        "elementum_repo_ready": "OTVORI REPOZITORIJE",
        "install_bee": "INSTALIRAJ BEE",
        "not_installed": "NIJE INSTALIRAN"
    },

    "sr": {
        "main": {
            100: "ПОЧЕТНА",
            101: "ОТКРИЈ ДОДАТКЕ",
            102: "ИНСТАЛИРАНИ ДОДАЦИ",
            103: "РЕПОЗИТОРИЈУМИ",
            104: "АЖУРИРАЊА",
            105: "ПОДЕШАВАЊА",
            106: "ЧАРОБЊАК"
        },
        "titles": {
            ELEMENTUM_ID: "ELEMENTUM",
            "pvr.iptvsimple": "IPTV SIMPLE CLIENT",
            "service.subtitles.opensubtitles-com": "OPENSUBTITLES",
            "script.radioparadise": "RADIO PARADISE",
            BEE_ID: "BEE"
        },
        "descriptions": {
            ELEMENTUM_ID: "Pokreni Elementum dodatak",
            "pvr.iptvsimple": "Upravljaj IPTV kanalima",
            "service.subtitles.opensubtitles-com": "Pronađi titlove",
            "script.radioparadise": "Slušaj Radio Paradise",
            BEE_ID: "Bee dodatak"
        },
        "buttons": {
            ELEMENTUM_ID: "ОТВОРИ ELEMENTUM",
            "pvr.iptvsimple": "OTVORI IPTV",
            "service.subtitles.opensubtitles-com": "OTVORI TITLOVE",
            "script.radioparadise": "OTVORI RADIO",
            BEE_ID: "ОТВОРИ BEE"
        },
        "install_elementum_repo": "ИНСТАЛИРАЈ ELEMENTUM REPO",
        "elementum_repo_ready": "ОТВОРИ РЕПОЗИТОРИЈУМЕ",
        "install_bee": "ИНСТАЛИРАЈ BEE",
        "not_installed": "НИЈЕ ИНСТАЛИРАН"
    }
}


# =========================================
# HOME CARDS
# =========================================

HOME_CARDS = {

    ELEMENTUM_ID: {
        "image": 910,
        "title": 920,
        "description": 921,
        "button": 110,
        "offsets": {
            910: (0, 0),
            920: (25, 15),
            921: (25, 55),
            110: (25, 95)
        }
    },

    "pvr.iptvsimple": {
        "image": 911,
        "title": 922,
        "description": 923,
        "button": 111,
        "offsets": {
            911: (0, 0),
            922: (25, 15),
            923: (25, 55),
            111: (25, 95)
        }
    },

    BEE_ID: {
        "image": 914,
        "title": 928,
        "description": 929,
        "button": 114,
        "offsets": {
            914: (0, 0),
            928: (25, 15),
            929: (25, 55),
            114: (25, 95)
        }
    },

    "service.subtitles.opensubtitles-com": {
        "image": 912,
        "title": 924,
        "description": 925,
        "button": 112,
        "offsets": {
            912: (0, 0),
            924: (25, 15),
            925: (25, 55),
            112: (25, 95)
        }
    },

    "script.radioparadise": {
        "image": 913,
        "title": 926,
        "description": 927,
        "button": 113,
        "offsets": {
            913: (0, 0),
            926: (25, 15),
            927: (25, 55),
            113: (25, 95)
        }
    }
}


# =========================================
# HOME CARD POSITIONS
# =========================================

CARD_SLOTS = [
    (355, 180),
    (755, 180),
    (355, 345),
    (755, 345),
    (355, 510)
]

CARD_WIDTH = 375
CARD_HEIGHT = 150


# =========================================
# ADDON CATALOG
# =========================================

CATALOG = {

    201: {
        "id": ELEMENTUM_ID,
        "name": "Elementum"
    },

    202: {
        "id": "pvr.iptvsimple",
        "name": "IPTV Simple Client"
    },

    203: {
        "id": "service.subtitles.opensubtitles-com",
        "name": "OpenSubtitles"
    },

    204: {
        "id": "script.radioparadise",
        "name": "Radio Paradise"
    }
}


# =========================================
# PREFERENCES
# =========================================

def validate_preferences(data):

    if not isinstance(data, dict):
        data = {}

    language = data.get("language", "en")
    theme = data.get("theme", "purple")

    if language not in TRANSLATIONS:
        language = "en"

    if theme not in [
        "purple",
        "blue",
        "red",
        "green",
        "dark"
    ]:
        theme = "purple"

    home = data.get(
        "home_addons",
        [ELEMENTUM_ID]
    )

    if not isinstance(home, list):
        home = [ELEMENTUM_ID]

    clean_home = []

    for item in home:

        if (
            isinstance(item, str)
            and item in HOME_CARDS
            and item not in clean_home
        ):
            clean_home.append(item)

    if not clean_home:
        clean_home = [ELEMENTUM_ID]

    selected = data.get(
        "selected_addons",
        [ELEMENTUM_ID]
    )

    if not isinstance(selected, list):
        selected = [ELEMENTUM_ID]

    clean_selected = []

    for item in selected:

        if (
            isinstance(item, str)
            and item in HOME_CARDS
            and item not in clean_selected
        ):
            clean_selected.append(item)

    if not clean_selected:
        clean_selected = [ELEMENTUM_ID]

    return {
        "language": language,
        "theme": theme,
        "home_addons": clean_home,
        "selected_addons": clean_selected,
        "wizard_completed": bool(
            data.get("wizard_completed", False)
        )
    }


def save_preferences(preferences):

    try:

        xbmcvfs.mkdirs(PROFILE_PATH)

        preferences = validate_preferences(
            preferences
        )

        if BEE_ID not in preferences["home_addons"]:
            preferences["home_addons"].append(BEE_ID)

        with open(
            PREFERENCES_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                preferences,
                file,
                indent=4
            )

        return True

    except Exception as error:

        xbmc.log(
            "BalkanHood Save Preferences Error: {}".format(error),
            xbmc.LOGERROR
        )

        return False


def load_preferences():

    preferences = copy.deepcopy(
        DEFAULT_PREFERENCES
    )

    try:

        if xbmcvfs.exists(PREFERENCES_FILE):

            with open(
                PREFERENCES_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                stored = json.load(file)

                if isinstance(stored, dict):
                    preferences.update(stored)

    except Exception as error:

        xbmc.log(
            "BalkanHood Load Preferences Error: {}".format(error),
            xbmc.LOGERROR
        )

    preferences = validate_preferences(preferences)

    if BEE_ID not in preferences["home_addons"]:
        preferences["home_addons"].append(BEE_ID)

    save_preferences(preferences)

    return preferences


# =========================================
# ADDON HELPERS
# =========================================

def is_addon_installed(addon_id):

    try:

        xbmcaddon.Addon(addon_id)

        return True

    except Exception:

        return False


def launch_addon(addon_id, name):

    if not is_addon_installed(addon_id):

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "{} is not installed.".format(name)
        )

        return

    xbmc.executebuiltin(
        "RunAddon({})".format(addon_id)
    )


def install_addon(addon_id, name):

    try:

        xbmc.executebuiltin(
            "InstallAddon({})".format(addon_id)
        )

    except Exception as error:

        xbmc.log(
            "BalkanHood Install Error: {}".format(error),
            xbmc.LOGERROR
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Could not start installation of {}.".format(name)
        )


# =========================================
# ELEMENTUM REPOSITORY INSTALLER
# =========================================

def install_elementum_repository():

    if is_addon_installed(ELEMENTUM_REPOSITORY_ID):

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Elementum repository is already installed."
        )

        return

    zip_name = (
        "repository.elementumorg-"
        + ELEMENTUM_REPOSITORY_VERSION
        + ".zip"
    )

    zip_path = os.path.join(
        DOWNLOAD_FOLDER,
        zip_name
    )

    temporary_path = zip_path + ".tmp"

    try:

        xbmcvfs.mkdirs(DOWNLOAD_FOLDER)

        xbmcgui.Dialog().notification(
            "BalkanHood",
            "Downloading Elementum repository...",
            xbmcgui.NOTIFICATION_INFO,
            4000
        )

        request = urllib.request.Request(
            ELEMENTUM_REPOSITORY_URL,
            headers={
                "User-Agent": "BalkanHood-Kodi-Addon"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=40
        ) as response:

            data = response.read(2 * 1024 * 1024 + 1)

        if not data:

            raise ValueError(
                "The downloaded file is empty."
            )

        if len(data) > 2 * 1024 * 1024:

            raise ValueError(
                "The downloaded file is unexpectedly large."
            )

        # Verify the official SHA-256 checksum.

        actual_hash = hashlib.sha256(
            data
        ).hexdigest()

        if actual_hash.lower() != ELEMENTUM_REPOSITORY_SHA256.lower():

            raise ValueError(
                "The repository checksum did not match."
            )

        # Verify that the ZIP is valid and contains
        # the expected repository add-on ID.

        with zipfile.ZipFile(
            io.BytesIO(data),
            "r"
        ) as archive:

            broken_file = archive.testzip()

            if broken_file:

                raise ValueError(
                    "The ZIP archive is damaged."
                )

            repository_found = False

            for member in archive.namelist():

                if not member.endswith("addon.xml"):
                    continue

                try:

                    addon_xml = ET.fromstring(
                        archive.read(member)
                    )

                    if (
                        addon_xml.tag == "addon"
                        and addon_xml.get("id")
                        == ELEMENTUM_REPOSITORY_ID
                    ):

                        repository_found = True
                        break

                except Exception:
                    continue

            if not repository_found:

                raise ValueError(
                    "The expected repository ID was not found."
                )

        # Save the verified ZIP locally.

        with open(
            temporary_path,
            "wb"
        ) as file:

            file.write(data)

        if os.path.exists(zip_path):
            os.remove(zip_path)

        os.rename(
            temporary_path,
            zip_path
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Elementum repository downloaded and verified.\n\n"
            "Kodi will now open Install from ZIP.\n\n"
            "Choose:\n"
            "Home folder\n"
            "userdata\n"
            "addon_data\n"
            + ADDON_ID
            + "\nrepository_downloads\n"
            + zip_name
            + "\n\n"
            "Select the ZIP to finish installing the repository."
        )

        # Kodi's supported ZIP installation interface.

        xbmc.executebuiltin(
            "InstallFromZip"
        )

    except Exception as error:

        try:

            if os.path.exists(temporary_path):
                os.remove(temporary_path)

        except Exception:
            pass

        xbmc.log(
            "BalkanHood Elementum Repository Error: {}".format(error),
            xbmc.LOGERROR
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Could not prepare the Elementum repository.\n\n"
            + str(error)
        )


# =========================================
# BACKUP HELPERS
# =========================================

def create_backup(show_dialog=True):

    try:

        xbmcvfs.mkdirs(BACKUP_FOLDER)

        preferences = load_preferences()

        with open(
            BACKUP_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                preferences,
                file,
                indent=4
            )

        if show_dialog:

            xbmcgui.Dialog().ok(
                "BalkanHood",
                "Backup created successfully."
            )

        return True

    except Exception as error:

        xbmc.log(
            "BalkanHood Backup Error: {}".format(error),
            xbmc.LOGERROR
        )

        if show_dialog:

            xbmcgui.Dialog().ok(
                "BalkanHood",
                "Backup failed: {}".format(error)
            )

        return False


def export_backup():

    try:

        folder = xbmcgui.Dialog().browse(
            1,
            "Choose export folder",
            "files"
        )

        if not folder:
            return

        xbmcvfs.mkdirs(folder)

        destination = os.path.join(
            folder,
            "balkanhood_backup.json"
        )

        with xbmcvfs.File(destination, "w") as file:

            file.write(
                json.dumps(
                    load_preferences(),
                    indent=4
                )
            )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Backup exported successfully."
        )

    except Exception as error:

        xbmc.log(
            "BalkanHood Export Error: {}".format(error),
            xbmc.LOGERROR
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Export failed: {}".format(error)
        )


def restore_backup():

    try:

        if not xbmcvfs.exists(BACKUP_FILE):

            xbmcgui.Dialog().ok(
                "BalkanHood",
                "No backup found."
            )

            return

        with open(
            BACKUP_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            preferences = json.load(file)

        preferences = validate_preferences(
            preferences
        )

        save_preferences(preferences)

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Backup restored successfully."
        )

    except Exception as error:

        xbmc.log(
            "BalkanHood Restore Error: {}".format(error),
            xbmc.LOGERROR
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Restore failed: {}".format(error)
        )


# =========================================
# THEME
# =========================================

def apply_theme(window, preferences):

    theme = preferences.get(
        "theme",
        "purple"
    )

    themes = {
        "purple": "FF8B5CF6",
        "blue": "FF3B82F6",
        "red": "FFEF4444",
        "green": "FF22C55E",
        "dark": "FF50545E"
    }

    color = themes.get(
        theme,
        themes["purple"]
    )

    image_ids = [
        900, 901, 902, 903, 904,
        905, 906, 907, 908, 909,
        910, 911, 912, 913, 914
    ]

    title_ids = [
        920, 922, 924, 926, 928
    ]

    for control_id in image_ids:

        try:

            window.getControl(
                control_id
            ).setColorDiffuse(color)

        except Exception:
            pass

    for control_id in title_ids:

        try:

            window.getControl(
                control_id
            ).setTextColor(color)

        except Exception:
            pass


# =========================================
# LANGUAGE
# =========================================

def apply_main_language(window, preferences):

    language = preferences.get(
        "language",
        "en"
    )

    translations = TRANSLATIONS.get(
        language,
        TRANSLATIONS["en"]
    )

    for control_id, label in translations["main"].items():

        try:

            window.getControl(
                control_id
            ).setLabel(label)

        except Exception:
            pass

    for addon_id, card in HOME_CARDS.items():

        try:

            window.getControl(
                card["title"]
            ).setLabel(
                translations["titles"].get(
                    addon_id,
                    addon_id
                )
            )

            window.getControl(
                card["description"]
            ).setLabel(
                translations["descriptions"].get(
                    addon_id,
                    ""
                )
            )

        except Exception:
            pass


# =========================================
# HOME CARDS
# =========================================

def apply_home_cards(window, preferences):

    selected = preferences.get(
        "home_addons",
        []
    )

    visible_addons = [
        addon_id
        for addon_id in HOME_CARDS
        if addon_id in selected
    ]

    if not visible_addons:
        visible_addons = [ELEMENTUM_ID]

    if BEE_ID not in visible_addons:
        visible_addons.append(BEE_ID)

    translations = TRANSLATIONS.get(
        preferences.get("language", "en"),
        TRANSLATIONS["en"]
    )

    addon_order = list(HOME_CARDS.keys())

    for addon_id, card in HOME_CARDS.items():

        visible = addon_id in visible_addons

        control_ids = [
            card["image"],
            card["title"],
            card["description"],
            card["button"]
        ]

        for control_id in control_ids:

            try:

                window.getControl(
                    control_id
                ).setVisible(visible)

            except Exception:
                pass

    for addon_id in visible_addons:

        card = HOME_CARDS[addon_id]

        slot_index = addon_order.index(addon_id)

        base_x, base_y = CARD_SLOTS[slot_index]

        for control_id, offset in card["offsets"].items():

            try:

                control = window.getControl(
                    control_id
                )

                control.setPosition(
                    base_x + offset[0],
                    base_y + offset[1]
                )

                if control_id == card["image"]:

                    control.setWidth(CARD_WIDTH)
                    control.setHeight(CARD_HEIGHT)

            except Exception as error:

                xbmc.log(
                    "BalkanHood Card Layout Error: {}".format(error),
                    xbmc.LOGERROR
                )

        try:

            button = window.getControl(
                card["button"]
            )

            if addon_id == ELEMENTUM_ID:

                if is_addon_installed(ELEMENTUM_ID):

                    label = translations["buttons"][ELEMENTUM_ID]

                elif is_addon_installed(ELEMENTUM_REPOSITORY_ID):

                    label = translations["elementum_repo_ready"]

                else:

                    label = translations["install_elementum_repo"]

            elif addon_id == BEE_ID:

                if is_addon_installed(BEE_ID):

                    label = translations["buttons"][BEE_ID]

                else:

                    label = translations["install_bee"]

            elif is_addon_installed(addon_id):

                label = translations["buttons"].get(
                    addon_id,
                    "OPEN"
                )

            else:

                label = translations["not_installed"]

            button.setLabel(label)

        except Exception:
            pass


# =========================================
# HOME NAVIGATION
# =========================================

def get_home_button_position(addon_id):

    addon_order = list(HOME_CARDS.keys())

    slot_index = addon_order.index(addon_id)

    base_x, base_y = CARD_SLOTS[slot_index]

    card = HOME_CARDS[addon_id]

    button_id = card["button"]

    offset = card["offsets"].get(
        button_id,
        (0, 0)
    )

    return (
        base_x + offset[0],
        base_y + offset[1]
    )


def find_home_neighbour(
    current_addon,
    direction,
    visible_addons,
    positions
):

    current_x, current_y = positions[current_addon]

    candidates = []

    for addon_id in visible_addons:

        if addon_id == current_addon:
            continue

        candidate_x, candidate_y = positions[addon_id]

        if direction == "up":

            if candidate_y >= current_y:
                continue

            main_distance = current_y - candidate_y
            side_distance = abs(candidate_x - current_x)

        elif direction == "down":

            if candidate_y <= current_y:
                continue

            main_distance = candidate_y - current_y
            side_distance = abs(candidate_x - current_x)

        elif direction == "left":

            if candidate_x >= current_x:
                continue

            main_distance = current_x - candidate_x
            side_distance = abs(candidate_y - current_y)

        elif direction == "right":

            if candidate_x <= current_x:
                continue

            main_distance = candidate_x - current_x
            side_distance = abs(candidate_y - current_y)

        else:
            continue

        score = main_distance + (side_distance * 1.25)

        candidates.append(
            (score, addon_id)
        )

    if not candidates:
        return None

    return min(
        candidates,
        key=lambda item: item[0]
    )[1]


def apply_home_navigation(window, preferences):

    visible_addons = [
        addon_id
        for addon_id in HOME_CARDS
        if addon_id in preferences.get("home_addons", [])
    ]

    if not visible_addons:
        visible_addons = [ELEMENTUM_ID]

    if BEE_ID not in visible_addons:
        visible_addons.append(BEE_ID)

    positions = {}

    for addon_id in visible_addons:

        positions[addon_id] = get_home_button_position(
            addon_id
        )

    for addon_id in visible_addons:

        control_id = HOME_CARDS[addon_id]["button"]

        try:

            control = window.getControl(control_id)

            neighbours = {}

            for direction in [
                "up",
                "down",
                "left",
                "right"
            ]:

                neighbour = find_home_neighbour(
                    addon_id,
                    direction,
                    visible_addons,
                    positions
                )

                neighbours[direction] = neighbour

            up_control = window.getControl(
                HOME_CARDS[neighbours["up"]]["button"]
                if neighbours["up"] else control_id
            )

            down_control = window.getControl(
                HOME_CARDS[neighbours["down"]]["button"]
                if neighbours["down"] else control_id
            )

            left_control = window.getControl(
                HOME_CARDS[neighbours["left"]]["button"]
                if neighbours["left"] else control_id
            )

            right_control = window.getControl(
                HOME_CARDS[neighbours["right"]]["button"]
                if neighbours["right"] else control_id
            )

            if addon_id == visible_addons[0] and not neighbours["left"]:

                left_control = window.getControl(100)

            control.setNavigation(
                up_control,
                down_control,
                left_control,
                right_control
            )

        except Exception as error:

            xbmc.log(
                "BalkanHood Navigation Error: {}".format(error),
                xbmc.LOGERROR
            )

    try:

        first_button = HOME_CARDS[
            visible_addons[0]
        ]["button"]

        window.setFocus(
            window.getControl(first_button)
        )

    except Exception:
        pass


# =========================================
# REFRESH HOME
# =========================================

def refresh_home_screen(window, preferences):

    apply_theme(
        window,
        preferences
    )

    apply_main_language(
        window,
        preferences
    )

    apply_home_cards(
        window,
        preferences
    )

    apply_home_navigation(
        window,
        preferences
    )


# =========================================
# MAIN WINDOW
# =========================================

class BalkanHoodWindow(xbmcgui.WindowXML):

    def __init__(self, *args, **kwargs):

        self.preferences = load_preferences()

        super().__init__(*args, **kwargs)

    def onInit(self):

        refresh_home_screen(
            self,
            self.preferences
        )

    def onClick(self, controlId):

        if controlId == 110:

            # Elementum already installed: open it.

            if is_addon_installed(ELEMENTUM_ID):

                self.close()

                launch_addon(
                    ELEMENTUM_ID,
                    "Elementum"
                )

            # Repository installed: open Kodi repositories.

            elif is_addon_installed(ELEMENTUM_REPOSITORY_ID):

                xbmc.executebuiltin(
                    "UpdateAddonRepos"
                )

                xbmc.executebuiltin(
                    "ActivateWindow(AddonBrowser,addons://repos/,return)"
                )

            # Neither installed: download the official repository.

            else:

                install_elementum_repository()

        elif controlId == 111:

            xbmc.executebuiltin(
                "Addon.OpenSettings(pvr.iptvsimple)"
            )

        elif controlId == 112:

            xbmc.executebuiltin(
                "Addon.OpenSettings(service.subtitles.opensubtitles-com)"
            )

        elif controlId == 113:

            self.close()

            launch_addon(
                "script.radioparadise",
                "Radio Paradise"
            )

        elif controlId == 114:

            if is_addon_installed(BEE_ID):

                self.close()

                launch_addon(
                    BEE_ID,
                    "Bee"
                )

            else:

                install_addon(
                    BEE_ID,
                    "Bee"
                )

        elif controlId == 101:

            self.close()

            open_discover_window()

        elif controlId == 102:

            self.close()

            xbmc.executebuiltin(
                "ActivateWindow(AddonBrowser,addons://user/,return)"
            )

        elif controlId == 103:

            self.close()

            xbmc.executebuiltin(
                "ActivateWindow(AddonBrowser,addons://repos/,return)"
            )

        elif controlId == 104:

            xbmc.executebuiltin(
                "UpdateAddonRepos"
            )

            xbmcgui.Dialog().ok(
                "BalkanHood",
                "Repository update started."
            )

        elif controlId == 105:

            self.close()

            open_settings_window()

        elif controlId == 106:

            self.close()

            open_wizard_window()

    def onAction(self, action):

        if action.getId() in [
            xbmcgui.ACTION_NAV_BACK,
            xbmcgui.ACTION_PREVIOUS_MENU
        ]:

            self.close()


# =========================================
# DISCOVER WINDOW
# =========================================

class DiscoverWindow(xbmcgui.WindowXML):

    def onInit(self):

        pass

    def onClick(self, controlId):

        if controlId == 299:

            self.close()

            open_main_window()

        elif controlId == 205:

            xbmc.executebuiltin(
                "ActivateWindow(AddonBrowser,addons://search/,return)"
            )

        elif controlId in CATALOG:

            addon = CATALOG[controlId]

            addon_id = addon["id"]
            name = addon["name"]

            if is_addon_installed(addon_id):

                if addon_id in [
                    ELEMENTUM_ID,
                    "script.radioparadise"
                ]:

                    self.close()

                    launch_addon(
                        addon_id,
                        name
                    )

                else:

                    xbmcgui.Dialog().ok(
                        "BalkanHood",
                        "{} is already installed.".format(name)
                    )

            else:

                install_addon(
                    addon_id,
                    name
                )

    def onAction(self, action):

        if action.getId() in [
            xbmcgui.ACTION_NAV_BACK,
            xbmcgui.ACTION_PREVIOUS_MENU
        ]:

            self.close()

            open_main_window()


# =========================================
# SETTINGS WINDOW
# =========================================

class SettingsWindow(xbmcgui.WindowXML):

    def __init__(self, *args, **kwargs):

        self.preferences = load_preferences()

        super().__init__(*args, **kwargs)

    def onInit(self):

        self.refresh()

    def refresh(self):

        language = self.preferences.get(
            "language",
            "en"
        )

        theme = self.preferences.get(
            "theme",
            "purple"
        )

        try:

            self.getControl(381).setLabel(
                "CHANGE LANGUAGE: {}".format(
                    language.upper()
                )
            )

            self.getControl(382).setLabel(
                "CHANGE THEME: {}".format(
                    theme.upper()
                )
            )

        except Exception:
            pass

    def onClick(self, controlId):

        if controlId == 385:

            self.close()

            open_main_window()

        elif controlId == 381:

            choices = [
                "English",
                "Bosanski",
                "Hrvatski",
                "Srpski"
            ]

            languages = [
                "en",
                "bs",
                "hr",
                "sr"
            ]

            selected = xbmcgui.Dialog().select(
                "Choose language",
                choices
            )

            if selected >= 0:

                self.preferences["language"] = languages[selected]

                save_preferences(self.preferences)

                self.refresh()

        elif controlId == 382:

            choices = [
                "Purple",
                "Blue",
                "Red",
                "Green",
                "Dark"
            ]

            themes = [
                "purple",
                "blue",
                "red",
                "green",
                "dark"
            ]

            selected = xbmcgui.Dialog().select(
                "Choose theme",
                choices
            )

            if selected >= 0:

                self.preferences["theme"] = themes[selected]

                save_preferences(self.preferences)

                self.refresh()

        elif controlId == 383:

            self.close()

            open_backup_window()

        elif controlId == 384:

            self.close()

            open_wizard_window()

    def onAction(self, action):

        if action.getId() in [
            xbmcgui.ACTION_NAV_BACK,
            xbmcgui.ACTION_PREVIOUS_MENU
        ]:

            self.close()

            open_main_window()


# =========================================
# BACKUP WINDOW
# =========================================

class BackupWindow(xbmcgui.WindowXML):

    def onInit(self):

        pass

    def onClick(self, controlId):

        if controlId == 374:

            self.close()

            open_settings_window()

        elif controlId == 371:

            create_backup()

        elif controlId == 372:

            export_backup()

        elif controlId == 373:

            restore_backup()

    def onAction(self, action):

        if action.getId() in [
            xbmcgui.ACTION_NAV_BACK,
            xbmcgui.ACTION_PREVIOUS_MENU
        ]:

            self.close()

            open_settings_window()


# =========================================
# WIZARD PAGE WINDOW
# =========================================

class WizardPageWindow(xbmcgui.WindowXML):

    def onInit(self):

        self.refresh_choices()

    def save(self):

        self.preferences = validate_preferences(
            self.preferences
        )

        save_preferences(
            self.preferences
        )

    def refresh_choices(self):

        page = getattr(
            self,
            "page",
            "welcome"
        )

        preferences = self.preferences

        if page == "language":

            choices = {
                311: ("English", "en"),
                312: ("Bosanski", "bs"),
                313: ("Hrvatski", "hr"),
                314: ("Srpski", "sr")
            }

            for control_id, data in choices.items():

                label, value = data

                if preferences["language"] == value:
                    label += " - SELECTED"

                try:

                    self.getControl(
                        control_id
                    ).setLabel(label)

                except Exception:
                    pass

        elif page == "theme":

            choices = {
                321: ("PURPLE - BALKANHOOD CLASSIC", "purple"),
                322: ("BLUE - OCEAN", "blue"),
                323: ("DARK - MINIMAL", "dark")
            }

            for control_id, data in choices.items():

                label, value = data

                if preferences["theme"] == value:
                    label += " - SELECTED"

                try:

                    self.getControl(
                        control_id
                    ).setLabel(label)

                except Exception:
                    pass

        elif page == "home":

            choices = {
                331: (ELEMENTUM_ID, "ELEMENTUM"),
                332: ("pvr.iptvsimple", "IPTV SIMPLE CLIENT"),
                333: (
                    "service.subtitles.opensubtitles-com",
                    "OPENSUBTITLES"
                ),
                334: ("script.radioparadise", "RADIO PARADISE")
            }

            selected = preferences["home_addons"]

            for control_id, data in choices.items():

                addon_id, name = data

                label = name

                if addon_id in selected:
                    label += " - SELECTED"
                else:
                    label += " - NOT SELECTED"

                try:

                    self.getControl(
                        control_id
                    ).setLabel(label)

                except Exception:
                    pass

        elif page == "addons":

            choices = {
                341: (ELEMENTUM_ID, "ELEMENTUM"),
                342: ("pvr.iptvsimple", "IPTV SIMPLE CLIENT"),
                343: (
                    "service.subtitles.opensubtitles-com",
                    "OPENSUBTITLES"
                ),
                344: ("script.radioparadise", "RADIO PARADISE")
            }

            selected = preferences["selected_addons"]

            for control_id, data in choices.items():

                addon_id, name = data

                label = name

                if addon_id in selected:
                    label += " - SELECTED"
                else:
                    label += " - OPTIONAL"

                try:

                    self.getControl(
                        control_id
                    ).setLabel(label)

                except Exception:
                    pass

    def toggle_addon(self, preference_key, addon_id):

        selected = list(
            self.preferences.get(
                preference_key,
                []
            )
        )

        if addon_id in selected:

            selected.remove(addon_id)

        else:

            selected.append(addon_id)

        self.preferences[preference_key] = selected

        self.save()

        self.refresh_choices()

    def open_page(self, page):

        self.close()

        open_wizard_page(page)

    def onClick(self, controlId):

        page = getattr(
            self,
            "page",
            "welcome"
        )

        if page == "welcome":

            if controlId == 301:

                self.open_page("language")

            elif controlId == 302:

                self.close()

                open_main_window()

        elif page == "language":

            language_choices = {
                311: "en",
                312: "bs",
                313: "hr",
                314: "sr"
            }

            if controlId in language_choices:

                self.preferences["language"] = (
                    language_choices[controlId]
                )

                self.save()

                self.refresh_choices()

            elif controlId == 315:

                self.open_page("theme")

            elif controlId == 316:

                self.open_page("welcome")

        elif page == "theme":

            theme_choices = {
                321: "purple",
                322: "blue",
                323: "dark"
            }

            if controlId in theme_choices:

                self.preferences["theme"] = (
                    theme_choices[controlId]
                )

                self.save()

                self.refresh_choices()

            elif controlId == 324:

                self.open_page("language")

            elif controlId == 325:

                self.open_page("home")

        elif page == "home":

            home_choices = {
                331: ELEMENTUM_ID,
                332: "pvr.iptvsimple",
                333: "service.subtitles.opensubtitles-com",
                334: "script.radioparadise"
            }

            if controlId in home_choices:

                self.toggle_addon(
                    "home_addons",
                    home_choices[controlId]
                )

            elif controlId == 335:

                self.open_page("theme")

            elif controlId == 336:

                self.open_page("addons")

        elif page == "addons":

            addon_choices = {
                341: ELEMENTUM_ID,
                342: "pvr.iptvsimple",
                343: "service.subtitles.opensubtitles-com",
                344: "script.radioparadise"
            }

            if controlId in addon_choices:

                self.toggle_addon(
                    "selected_addons",
                    addon_choices[controlId]
                )

            elif controlId == 345:

                self.open_page("home")

            elif controlId == 346:

                self.open_page("backup")

        elif page == "backup":

            if controlId == 351:

                create_backup()

            elif controlId == 352:

                pass

            elif controlId == 353:

                self.open_page("addons")

            elif controlId == 354:

                self.open_page("finish")

        elif page == "finish":

            if controlId == 361:

                self.preferences["wizard_completed"] = True

                self.save()

                self.close()

                open_main_window()

            elif controlId == 362:

                self.preferences["wizard_completed"] = False

                self.save()

                self.open_page("welcome")

    def onAction(self, action):

        if action.getId() not in [
            xbmcgui.ACTION_NAV_BACK,
            xbmcgui.ACTION_PREVIOUS_MENU
        ]:

            return

        page = getattr(
            self,
            "page",
            "welcome"
        )

        previous_pages = {
            "welcome": None,
            "language": "welcome",
            "theme": "language",
            "home": "theme",
            "addons": "home",
            "backup": "addons",
            "finish": "backup"
        }

        previous = previous_pages.get(page)

        self.close()

        if previous:

            open_wizard_page(previous)

        elif page == "welcome":

            open_main_window()


# =========================================
# OPEN WINDOWS
# =========================================

def open_main_window():

    window = BalkanHoodWindow(
        "main.xml",
        ADDON_PATH,
        "Default",
        "720p"
    )

    window.doModal()

    del window


def open_discover_window():

    window = DiscoverWindow(
        "discover.xml",
        ADDON_PATH,
        "Default",
        "720p"
    )

    window.doModal()

    del window


def open_settings_window():

    window = SettingsWindow(
        "settings.xml",
        ADDON_PATH,
        "Default",
        "720p"
    )

    window.doModal()

    del window


def open_backup_window():

    window = BackupWindow(
        "backup.xml",
        ADDON_PATH,
        "Default",
        "720p"
    )

    window.doModal()

    del window


def open_wizard_page(page):

    wizard_files = {
        "welcome": "wizard.xml",
        "language": "wizard_language.xml",
        "theme": "wizard_theme.xml",
        "home": "wizard_home.xml",
        "addons": "wizard_addons.xml",
        "backup": "wizard_backup.xml",
        "finish": "finish.xml"
    }

    xml_file = wizard_files.get(page)

    if not xml_file:

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Wizard page not found."
        )

        return

    window = WizardPageWindow(
        xml_file,
        ADDON_PATH,
        "Default",
        "720p"
    )

    window.page = page
    window.preferences = load_preferences()

    window.doModal()

    del window


def open_wizard_window():

    open_wizard_page("welcome")


# =========================================
# START BALKANHOOD
# =========================================

if __name__ == "__main__":

    try:

        xbmcvfs.mkdirs(PROFILE_PATH)
        xbmcvfs.mkdirs(BACKUP_FOLDER)
        xbmcvfs.mkdirs(DOWNLOAD_FOLDER)

        open_main_window()

    except Exception as error:

        xbmc.log(
            "BalkanHood Main Error: {}".format(error),
            xbmc.LOGERROR
        )

        xbmcgui.Dialog().ok(
            "BalkanHood",
            "Something went wrong.\n"
            "Please check the Kodi log."
        )