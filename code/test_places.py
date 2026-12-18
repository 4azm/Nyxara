"""Checks code/places.py. Needs Python only: python code/test_places.py"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import places

HOOK, VISE, SHVI, PLAIN = b"MZ ViceHook.dll", b"MZ vise_plugin_init", b"MZ shvi_plugin_load", b"MZ plain"

# What a mod holds, and where each file has to be, counted from the folder with vise_core.dll.
# None: not beside VISE. Nyxara then puts it into the mods folder of the launcher.
# Add your case here, then change places.py until it passes.
CASES = {
    "a plugin for ViceHook": ({"radio.asi": HOOK, "radio.ini": b""}, {"radio.asi": None, "radio.ini": None}),
    "the same in a plugins folder": ({"plugins/radio.asi": HOOK}, {"plugins/radio.asi": None}),
    "a plain plugin": ({"fov.asi": PLAIN}, {"fov.asi": None}),
    "a plain plugin that its author packed for VISE": ({"plugins/fov.asi": PLAIN, "plugins/fov.ini": b""}, {
        "plugins/fov.asi": "plugins/fov.asi", "plugins/fov.ini": "plugins/fov.ini"}),
    "a plugin for VISE with its settings": ({"drift.asi": VISE, "drift.ini": b""}, {"drift.asi": "plugins/drift.asi", "drift.ini": "plugins/drift.ini"}),
    "one in a folder of its own": ({"plugins/Drift/drift.asi": VISE, "plugins/Drift/a.json": b""}, {
        "plugins/Drift/drift.asi": "plugins/drift.asi", "plugins/Drift/a.json": "plugins/a.json"}),
    "a plugin for ScriptHook-VI": ({"trainer.asi": SHVI}, {"trainer.asi": "plugins/trainer.asi"}),
    "a Luau script with a library": ({"scripts/sleep.luau": b"", "scripts/lib/help.luau": b""}, {
        "scripts/sleep.luau": "scripts/sleep.luau", "scripts/lib/help.luau": "scripts/lib/help.luau"}),
    "a Luau script in a folder": ({"scripts/Sleep/sleep.luau": b"", "scripts/Sleep/bed.wav": b""}, {
        "scripts/Sleep/sleep.luau": "scripts/sleep.luau", "scripts/Sleep/bed.wav": "scripts/bed.wav"}),
    "a Lua mod for ViceHook": ({"scripts/garage/main.lua": b""}, {"scripts/garage/main.lua": None}),
    "a model": ({"cheetah.zft": b""}, {"cheetah.zft": "mods/stream/cheetah.zft"}),
    "a data file": ({"mods/common/data/handling.meta": b""}, {"mods/common/data/handling.meta": "mods/common/data/handling.meta"}),
}


class Places(unittest.TestCase):
    def test_every_case(self):
        for name, (files, expected) in CASES.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as box:
                for rel, data in files.items():
                    (Path(box) / rel).parent.mkdir(parents=True, exist_ok=True)
                    (Path(box) / rel).write_bytes(data)
                mod = places.layout(files, lambda rel: Path(box) / rel)
                self.assertEqual({rel: places.in_vise(rel, mod, Path(box) / rel) for rel in files}, expected)

    def test_nothing_leaves_its_folder(self):
        for name, (files, _expected) in CASES.items():
            mod = places.layout(files)
            for rel in files:
                place = places.in_vise(rel, mod) or ""
                self.assertFalse(place.startswith("/") or ".." in place.split("/"), name)

    def test_vise_itself(self):
        self.assertTrue(places.is_vise(["vise_core.dll", "vise.ini"]))
        self.assertTrue(places.part_of_vise("plugins/vise-menu.asi"))
        self.assertFalse(places.part_of_vise("tools/vise-manage.py"))


if __name__ == "__main__":
    unittest.main()
