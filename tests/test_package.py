import hashlib
import json
import os
from pathlib import Path
import sys
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
sdk = os.environ.get("KS_PLUGIN_SDK")
if not sdk:
    raise SystemExit("Set KS_PLUGIN_SDK to the Kiosk Satellite plugin SDK checkout")
sys.path.insert(0, str(Path(sdk) / "tools"))
sys.path.insert(0, str(ROOT / "tools"))
from community_plugins import validate_manifest, validate_package
from generate_template import TEMPLATE


class PackageTest(unittest.TestCase):
    def test_built_package_matches_valid_manifest(self):
        manifest = json.loads((ROOT / "kiosk-satellite-plugin.json").read_text(encoding="utf-8"))
        path = ROOT / "dist" / f"{manifest['id']}-{manifest['version']}.zip"
        data = path.read_bytes()
        validate_manifest(manifest)
        validate_package(data, manifest)
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            packaged = json.loads(archive.read("assets/cards/days-until.json"))
        self.assertEqual(packaged, TEMPLATE)
        expected = path.with_suffix(".zip.sha256").read_text(encoding="utf-8").split()[0]
        self.assertEqual(hashlib.sha256(data).hexdigest(), expected)

    def test_settings_match_the_template(self):
        manifest = json.loads((ROOT / "kiosk-satellite-plugin.json").read_text(encoding="utf-8"))
        (card,) = manifest["dashboard"]["cards"]
        settings = {s["key"]: s for s in card["settings"]}
        self.assertEqual(settings["entity"]["domains"], ["input_datetime"])
        self.assertEqual(settings["start_entity"]["domains"], ["input_datetime"])
        lets = TEMPLATE["let"]
        self.assertIn(f"?? '{settings['headline']['default']}'", lets["headline"])
        self.assertIn(f"?? '{settings['subtext']['default']}'", lets["subtext"])
        self.assertIn(f"?? {settings['window_days']['default']}", lets["window"])
        for option in settings["headline"]["options"]:
            self.assertIn(f"'{option['value']}'", lets["head_full"] + lets["headline"])
        for option in settings["subtext"]["options"]:
            self.assertIn(f"'{option['value']}'", lets["sub_full"] + lets["subtext"])


if __name__ == "__main__":
    unittest.main()
