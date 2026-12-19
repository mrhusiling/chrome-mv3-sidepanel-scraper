import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image

from export_to_excel import dedupe_and_export


class TestMV3ExtensionBundle(unittest.TestCase):
    def test_manifest_v3_and_icons_valid(self):
        ext_dir = Path(__file__).resolve().parent.parent / "extension"
        manifest = json.loads((ext_dir / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["manifest_version"], 3)
        self.assertIn("sidePanel", manifest["permissions"])
        self.assertNotIn("default_popup", manifest.get("action", {}))
        for size_str, rel_path in manifest["icons"].items():
            icon_path = ext_dir / rel_path
            self.assertTrue(icon_path.exists(), f"Missing icon {icon_path}")
            with Image.open(icon_path) as img:
                self.assertEqual(img.size, (int(size_str), int(size_str)))

        # Verify no unsafe eval or innerHTML sinks exist in extension JS
        for js_name in ("background.js", "content.js", "sidepanel.js"):
            src = (ext_dir / js_name).read_text(encoding="utf-8")
            self.assertNotIn("eval(", src)
            self.assertNotIn("innerHTML", src)
            self.assertNotIn("openPanelOnActionIconClick", src)

    def test_python_dedupe_and_excel_export(self):
        sample = [
            {"refId": "LST-01**", "entity": "Ac** Co.", "category": "A", "dateStr": "2026-12-01"},
            {"refId": "LST-01**", "entity": "Ac** Co.", "category": "A", "dateStr": "2026-12-01"},
            {"refId": "LST-02**", "entity": "Ha**** St****", "category": "B", "dateStr": "2026-12-02"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            clean = dedupe_and_export(sample, out_dir)
            self.assertEqual(len(clean), 2)
            self.assertTrue((out_dir / "sidepanel_records.xlsx").exists())
            self.assertTrue((out_dir / "sidepanel_records.csv").exists())


if __name__ == "__main__":
    unittest.main()
