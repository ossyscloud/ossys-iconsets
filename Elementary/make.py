#!/usr/bin/env python3
# Copyright (c) 2026, Nick Brown. GPL-3.0-only.
#
# Makes the icon set Elementary from a copy of the elementary-add icon theme:
#
#     python3 make.py /path/to/elementary-add
#
# writes !Sprites/<sprite>.svg beside this script, one file for each of our
# sprite names that has a counterpart in the theme (the table below), and
# removes what it wrote before. Each picture is the theme's 48 px SVG, else
# its 64 px, else its 128 px one (else 32 or 24 px, which only some toolbar
# icons need; never @2x or symbolic); a PNG only where no
# SVG exists. The pictures are not redrawn. What is changed: editor metadata
# (<metadata>, and the sodipodi and inkscape elements and attributes) and
# comments are taken out, and a viewBox is added from width and height where
# a file has none, so that it scales. A file that refers to anything outside
# itself is left out. The artwork is GPL-3.0-only (see doc/COPYING); this script
# is OSSys's own, under the same licence.
#
# Then it copies in the pictures of own/ beside this script, which win over
# the theme's: OSSys's own drawings of applications whose only counterparts
# in the theme were icons of other products (!doom, !doom2, !mechanism,
# !clawsmail, !x2go, !pdf, !xplanet, !paint, !scribble, !patience, !chat, !angus, and the
# office applications !write, !sheets, !slides, !diagrams and !formula), and of
# the PDF file type (file_pdf, whose picture in the theme resembled another
# product's mark; ours is the page of !pdf). They are
# drawn in the theme's manner by the OSSys project and are under the
# set's licence (GPL-3.0-only; doc/SOURCE).

import os
import re
import sys
import xml.etree.ElementTree as ET

# Left out, as nothing in the theme stands for them (their own pictures stay):
# bar_sort, file_mechanism, !webdog (every browser here is the compass
# !browse has), !openttd, !lincity, !lincityx, !widelands.
#
# Our sprite name: the theme's icons that may stand for it, best first, each
# "<context>/<icon name>".
TABLE = {
    # The system's own sprites.
    "application": ["apps/application-default-icon", "categories/applications-other"],
    "apps": ["apps/gnome-panel-launcher", "categories/applications-other"],
    "bar_details": ["actions/format-justify-left"],
    "bar_help": ["actions/help-contents", "status/help-browser"],
    "bar_hidden": ["status/view-private"],
    "bar_home": ["actions/go-home", "places/user-home"],
    "bar_larger": ["actions/zoom-in"],
    "bar_smaller": ["actions/zoom-out"],
    "bar_refresh": ["actions/view-refresh"],
    "bar_up": ["actions/go-up"],
    "directory": ["places/folder"],
    "directory_open": ["places/folder-open"],
    "directory_sprites": ["places/folder-pictures"],
    "file_binary": ["mimes/application-octet-stream", "mimes/binary"],
    "file_c": ["mimes/text-x-csrc"],
    "file_css": ["mimes/text-css"],
    "file_h": ["mimes/text-x-chdr"],
    "file_html": ["mimes/text-html"],
    "file_js": ["mimes/application-javascript", "mimes/application-x-javascript"],
    "file_json": ["mimes/text-x-script", "mimes/text-x-source"],
    "file_md": ["mimes/text-x-readme"],
    "file_obey": ["mimes/application-x-shellscript"],
    "file_py": ["mimes/text-x-python"],
    "file_sh": ["mimes/application-x-shellscript"],
    "file_svg": ["mimes/image-x-svg+xml"],
    "file_txt": ["mimes/text-plain", "mimes/text-x-generic"],
    "file_wasm": ["mimes/application-x-object", "mimes/application-x-executable"],
    "file_xxx": ["mimes/unknown"],
    "file_zip": ["mimes/package-x-generic"],
    "harddisc": ["devices/drive-harddisk"],
    "host": ["devices/computer"],
    "program": ["mimes/application-x-executable", "mimes/exec"],
    "storage": ["places/folder-remote", "places/network-server"],
    "switcher": ["apps/utilities-system-monitor", "apps/gnome-system-monitor"],
    "terminal": ["apps/utilities-terminal"],
    "window": ["apps/gnome-window-manager", "apps/gnome-windows"],
    "!filer": ["apps/system-file-manager"],
    "!taskmanager": ["apps/utilities-system-monitor", "apps/gnome-system-monitor"],
    # File types.
    "file_draw": ["mimes/x-office-drawing"],
    "file_gif": ["mimes/image-x-generic"],
    "file_jpeg": ["mimes/image-x-generic"],
    "file_jpg": ["mimes/image-x-generic"],
    "file_png": ["mimes/image-png", "mimes/image-x-generic"],
    "file_webp": ["mimes/image-x-generic"],
    "file_abw": ["mimes/x-office-document"],
    "file_doc": ["mimes/application-msword"],
    "file_docx": ["mimes/application-vnd.openxmlformats-officedocument.wordprocessingml.document"],
    "file_odt": ["mimes/application-vnd.oasis.opendocument.text"],
    "file_rtf": ["mimes/application-rtf"],
    "file_gnumeric": ["mimes/application-x-gnumeric"],
    "file_ods": ["mimes/application-vnd.oasis.opendocument.spreadsheet"],
    "file_xls": ["mimes/application-vnd.ms-excel"],
    "file_xlsx": ["mimes/application-vnd.openxmlformats-officedocument.spreadsheetml.sheet"],
    "file_cbz": ["mimes/application-epub+zip"],
    "file_epub": ["mimes/application-epub+zip"],
    "file_eps": ["mimes/office-illustration"],
    "file_ps": ["mimes/document"],
    "file_xps": ["mimes/document"],
    "file_aac": ["mimes/audio-x-generic"],
    "file_flac": ["mimes/audio-x-generic"],
    "file_m4a": ["mimes/audio-x-generic"],
    "file_mp3": ["mimes/audio-mpeg", "mimes/audio-x-generic"],
    "file_oga": ["mimes/audio-x-generic"],
    "file_ogg": ["mimes/audio-x-generic"],
    "file_opus": ["mimes/audio-x-generic"],
    "file_wav": ["mimes/audio-x-generic"],
    "file_avi": ["mimes/video-x-generic"],
    "file_m4v": ["mimes/video-x-generic"],
    "file_mkv": ["mimes/application-x-matroska", "mimes/video-x-generic"],
    "file_mov": ["mimes/video-x-generic"],
    "file_mp4": ["mimes/video-x-generic"],
    "file_webm": ["mimes/video-x-generic"],
    "file_templates": ["mimes/text-x-generic-template"],
    "file_res": ["mimes/application-x-desktop"],
    # Applications.
    "!alarm": ["apps/alarm-clock"],
    "!chars": ["apps/gnome-characters", "categories/accessories-character-map"],
    "!clock": ["apps/gnome-clocks", "apps/cairo-clock"],
    "!configure": ["categories/preferences-system", "apps/preferences-system"],
    "!draw": ["categories/applications-graphics"],
    "!edit": ["apps/accessories-text-editor"],
    "!help": ["apps/gnome-help", "status/help-browser"],
    "!player": ["apps/multimedia-video-player", "apps/mpv"],
    "!scicalc": ["apps/accessories-calculator", "apps/gnome-calculator"],
    "!terminal": ["apps/utilities-terminal"],
    "!puzzle": ["mimes/extension", "categories/applications-games"],
    "!scrapyard": ["devices/input-gaming"],
    "!browse": ["apps/web-browser"],
    "!calendar": ["apps/office-calendar"],
    "!mail": ["apps/internet-mail"],
    "!abiword": ["mimes/x-office-document"],
    "!gnumeric": ["apps/gnumeric"],
    "!geany": ["apps/geany"],
    "!git": ["categories/applications-development"],
    "!mousepad": ["apps/notes"],
    "!resed": ["apps/gnome-desktop-item-edit"],
    "!wined": ["categories/applications-interfacedesign"],
    "!apps": ["apps/gnome-panel-launcher"],
    "!cpu": ["devices/processor"],
    "!pager": ["apps/gnome-panel-workspace-switcher", "apps/workspace-switcher-top-left"],
    "!storage": ["places/folder-remote"],
    "!tasklist": ["apps/gnome-panel-window-list"],
    "!tasks": ["apps/utilities-system-monitor", "apps/gnome-system-monitor"],
}

SIZES = (("48", "64", "128"), ("32", "24"))
DROP_NS = (
    "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd",
    "http://www.inkscape.org/namespaces/inkscape",
)
SVG_NS = "http://www.w3.org/2000/svg"
XLINK = "{http://www.w3.org/1999/xlink}href"


def find(theme, wanted):
    """The real path of the first picture of `wanted` the theme has."""
    for ext, sizes in ((e, g) for e in (".svg", ".png") for g in SIZES):
        for entry in wanted:
            context, name = entry.split("/", 1)
            for size in sizes:
                path = os.path.join(theme, context, size, name + ext)
                if os.path.exists(path):
                    real = os.path.realpath(path)
                    if real.startswith(os.path.realpath(theme) + os.sep):
                        return real, entry
    return None, None


def number(text):
    m = re.fullmatch(r"\s*([0-9.]+)\s*(px)?\s*", text or "")
    return m.group(1) if m else None


def clean(data):
    """The SVG with editor metadata taken out and a viewBox; None if it
    refers outside itself. The bytes as they were if it cannot be parsed."""
    spaces = {}
    try:
        for _, (prefix, uri) in ET.iterparse(__import__("io").BytesIO(data), events=("start-ns",)):
            spaces.setdefault(prefix, uri)
        root = ET.fromstring(data)
    except ET.ParseError:
        return data
    for prefix, uri in spaces.items():
        if uri not in DROP_NS:
            ET.register_namespace(prefix, uri)
    for el in root.iter():
        for key in ("href", XLINK):
            ref = el.get(key)
            if ref is not None and not (ref.startswith("#") or ref.startswith("data:")):
                return None
        if el.tag in ("{%s}script" % SVG_NS, "script"):
            return None
    dropped = lambda tag: tag == "{%s}metadata" % SVG_NS or any(tag.startswith("{%s}" % ns) for ns in DROP_NS)
    for parent in list(root.iter()):
        for child in list(parent):
            if not isinstance(child.tag, str) or dropped(child.tag):
                parent.remove(child)
    for el in root.iter():
        for key in list(el.attrib):
            if any(key.startswith("{%s}" % ns) for ns in DROP_NS):
                del el.attrib[key]
    if root.get("viewBox") is None:
        w, h = number(root.get("width")), number(root.get("height"))
        if not (w and h):
            return None
        root.set("viewBox", "0 0 %s %s" % (w, h))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: make.py <elementary-add theme directory>")
    theme = sys.argv[1]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "!Sprites")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        if name.endswith((".svg", ".png")):
            os.remove(os.path.join(out, name))
    missing, refused = [], []
    for sprite, wanted in TABLE.items():
        path, entry = find(theme, wanted)
        if path is None:
            missing.append(sprite)
            continue
        with open(path, "rb") as f:
            data = f.read()
        if path.endswith(".svg"):
            data = clean(data)
            if data is None:
                refused.append(sprite)
                continue
        with open(os.path.join(out, sprite + os.path.splitext(path)[1]), "wb") as f:
            f.write(data)
        print("%-16s %s" % (sprite, os.path.relpath(path, theme)))
    own = os.path.join(os.path.dirname(os.path.abspath(__file__)), "own")
    for name in sorted(os.listdir(own)):
        if name.endswith(".svg"):
            with open(os.path.join(own, name), "rb") as f:
                data = f.read()
            with open(os.path.join(out, name), "wb") as f:
                f.write(data)
            print("%-16s own/%s" % (os.path.splitext(name)[0], name))
    if missing:
        print("not in the theme:", " ".join(missing))
    if refused:
        print("left out (refers outside itself, or no size):", " ".join(refused))


if __name__ == "__main__":
    main()
