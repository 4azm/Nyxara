"""Which folder of a launcher each file of a mod belongs to.

Checked against the source code of the loaders (December 2026):
  VODKA      mods beside vodka.exe. Every .dll and .asi directly in it, nothing from the folders in there.
  larp       mods beside its bin folder, then bin/mods, then %LOCALAPPDATA%/larp/mods. The same rule.
  ViceHook   the .asi files beside ViceHook.dll, and scripts/<mod>/main.lua beside ViceMenu.asi.
  VISE       beside vodka.exe or larp.exe: plugins/*.asi and scripts/*.luau, nothing from the folders in there. Its vise-vfs.asi also
             reads mods/stream (single models and textures) and mods/common, mods/platform, mods/update (data files).
"""
from __future__ import annotations

if __name__ == "__main__":                       # opened by itself, for example with a double-click
    input("This file is only a part of Nyxara. To start Nyxara, open Nyxara.exe. Press Enter to close this window.")
    raise SystemExit

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

VISE_CORE = "vise_core.dll"
VISE_MARKS = (b"vise_plugin_init", b"shvi_plugin_load")  # what VISE looks for in a plugin: its own kind, and ScriptHook-VI's
HOOK_MARK = b"vicehook.dll"
STREAM = {".zft", ".zdr", ".ztd", ".zcd", ".zdd", ".zbn", ".zmap", ".ztyp", ".zmt", ".znv", ".zpt", ".zbft"}
MOUNTS = ("common/", "platform/", "update/")
# What VISE needs at run time. Its tools, samples for developers and installers stay out.
VISE_FILES = {"xinput1_4.dll", VISE_CORE, "vicehook.dll", "vise.ini", "vicehook.ini"}
VISE_FOLDERS = ("profiles/", "plugins/", "scripts/", "mods/", "licenses/")


@lru_cache(maxsize=1024)
def _marks(path: Path, _size: int, _date: int) -> str:
    data = path.read_bytes()
    if any(mark in data for mark in VISE_MARKS):
        return "vise"
    return "hook" if HOOK_MARK in data.lower() else "plain"


def plugin_kind(path: Path | None) -> str:
    """vise, hook (ViceHook) or plain. Empty when there is nothing to look at."""
    try:
        stat = path.stat() if path else None
        return _marks(path, stat.st_size, stat.st_mtime_ns) if stat and stat.st_size < 256 << 20 else ""
    except OSError:
        return ""


def is_vise(files) -> bool:
    """Whether this is VISE itself rather than a mod for it."""
    return any(rel.lower() == VISE_CORE for rel in files)


def part_of_vise(rel: str) -> bool:
    return rel.lower() in VISE_FILES or rel.lower().startswith(VISE_FOLDERS)


def _cut(rel: str, *starts: str) -> str:
    for start in starts:
        if start and rel.lower().startswith(start):
            rel = rel[len(start):]
    return rel


def _folder(files: list[str]) -> str:
    """The folder of the file that lies highest, with a / at its end."""
    top = min((rel.rpartition("/")[0] for rel in files), key=lambda folder: (folder.count("/") + bool(folder), folder), default="")
    return top + "/" if top else ""


@dataclass(frozen=True)
class Layout:
    """What has to be known about a whole mod before one of its files can be placed."""
    scripts: str | None = None                               # folder its .luau files lie in, to be cut off
    plugins: str | None = None                               # the same for the plugins that VISE loads
    hooked: str | None = None                                # and for those that go into the mods folder


def layout(files, source=lambda rel: None) -> Layout:
    """`files` are the places inside the mod, `source` gives the file on disk for one of them."""
    luau, vise, other = [], [], []
    for rel in files:
        low = rel.lower()
        if low.endswith(".luau"):
            luau.append(_cut(rel, "vise/", "scripts/"))
        elif low.endswith(".asi"):
            kind, rest = plugin_kind(source(rel)), _cut(rel, "vise/")
            # a plain plugin works in both. Its author's folder says which one was meant.
            (vise if kind == "vise" or kind in ("plain", "") and rest.lower().startswith("plugins/") else other).append(_cut(rest, "mods/", "plugins/"))
    return Layout(*(_folder(found) if found else None for found in (luau, vise, other)))


def needs_vise(rel: str, source: Path | None = None) -> bool:
    """Files that only VISE can load."""
    low = _cut(rel.lower(), "mods/")
    return low.endswith(".luau") or Path(low).suffix in STREAM or low.startswith(MOUNTS) or low.endswith(".asi") and plugin_kind(source) == "vise"


def in_vise(rel: str, mod: Layout, source: Path | None = None) -> str | None:
    """Place beside vise_core.dll, or None when the file belongs into the launcher's mods folder."""
    rest = _cut(rel, "vise/")
    inner, low = _cut(rest, "mods/"), rest.lower()
    if Path(low).suffix in STREAM:
        return "mods/stream/" + _cut(inner, "stream/")
    if inner.lower().startswith(MOUNTS):
        return "mods/" + inner
    if low.endswith(".asi"):
        if plugin_kind(source) == "hook" or mod.plugins is None:
            return None
        return "plugins/" + _cut(_cut(inner, "plugins/"), mod.plugins.lower())
    if low.startswith("scripts/") and mod.scripts is not None or low.endswith(".luau"):
        return "scripts/" + _cut(_cut(rest, "scripts/"), (mod.scripts or "").lower())
    if mod.plugins is not None and (low.startswith("plugins/") or mod.hooked is None):
        return "plugins/" + _cut(_cut(inner, "plugins/"), mod.plugins.lower())         # settings and pictures stay with their plugin
    if mod.scripts is not None and mod.hooked is None:
        return "scripts/" + _cut(inner, mod.scripts.lower())
    return None
