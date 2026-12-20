import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import airl

ROOT = airl.ROOT


class Draft(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(ROOT / "airl.py"), *args],
                                capture_output=True, text=True, cwd=self.d)
        self.assertEqual(result.returncode, 0 if ok else 2, result.stderr)
        return result.stdout if ok else result.stderr

    def install(self, *args, ok=True):
        return self.cli("apply", ".", "--year", "2026", "--holder", "Example Authors",
                        *args, ok=ok)

    def test_repository(self):
        self.assertIn("OK  AIRL-Open-1.0-draft.2", self.cli("check", str(ROOT)))

    def test_four_templates_policies_and_badges(self):
        sections = set()
        for v in airl.VARIANTS:
            key = airl.identifier(v)
            template = (ROOT / "licenses" / (key + ".txt")).read_text("utf-8")
            self.assertIn("LicenseRef-" + key, template)
            self.assertEqual(template.count("[RIGHTS HOLDER]"), 1)
            sections.add((template.split("1. Scope")[1].split("\n3. ")[0],
                          template.split("\n4. Other rights")[1]))
            policy = json.loads((ROOT / "policies" / (key + ".json")).read_bytes())
            self.assertEqual(policy, airl.policy(v))
            self.assertEqual(policy["publicModel"], v == "open")
            self.assertEqual(policy["publicCredit"], v in {"open", "attribution"})
            self.assertEqual(ET.parse(ROOT / "badges" / (key + ".svg")).getroot()
                             .attrib["aria-label"], key)
        self.assertEqual(len(sections), 1)

    def test_site_catalog(self):
        from build_site import bundle
        self.assertEqual((ROOT / "docs/catalog.js").read_text("utf-8"), bundle())

    def test_local_links(self):
        for path in ROOT.rglob("*.md"):
            if ".venv" in path.parts or "node_modules" in path.parts:
                continue
            doc = re.sub(r"```.*?```", "", path.read_text("utf-8"), flags=re.S)
            for target in re.findall(r'\]\(([^)]+)\)', doc):
                if not target.startswith(("https://", "#")):
                    self.assertTrue((path.parent / target.split("#")[0]).exists(), target)

    def test_demos_and_roundtrip(self):
        for v in airl.VARIANTS:
            self.assertIn(airl.identifier(v), self.cli("demo", "--variant", v))
            self.install("--variant", v, "--write", "--confirm-rights")
            self.assertIn(airl.identifier(v), self.cli("check", "."))
            for name in airl.FIELDS:
                (self.d / name).unlink()

    def test_required_variant(self):
        self.install("--variant", "commercial", "--write", "--confirm-rights")
        self.cli("check", ".", "--variant", "open", ok=False)
        self.cli("check", ".", "--variant", "commercial")

    def test_open_schedule(self):
        schedule = airl.policy("open")["publication"]
        self.assertEqual(schedule["checkpointIntervalDays"], 90)
        self.assertEqual(schedule["finalWithinDays"], 30)
        self.assertTrue(schedule["finalByNextCheckpointDeadline"])
        self.assertEqual(schedule["minimumYears"], 3)
        self.assertNotIn("checkpointIntervalDays", airl.policy("attribution")["publication"])

    def test_preview_and_missing_confirmation(self):
        self.assertIn("Preview only", self.install())
        self.install("--write", ok=False)
        self.assertEqual(list(self.d.iterdir()), [])

    def test_invalid_notice(self):
        self.cli("apply", ".", "--year", "2026", "--holder", "A\nNew terms", ok=False)
        self.cli("apply", ".", "--year", "88", "--holder", "Someone", ok=False)

    def test_mixed_rights_and_existing_policy(self):
        for n in ("LICENSE", "LICENSE.md", "COPYING", "airl.json", "LICENSES"):
            file = self.d / n
            file.write_text("Third-party rights", "utf-8")
            self.install("--write", "--confirm-rights", ok=False)
            self.assertEqual(file.read_text("utf-8"), "Third-party rights")
            file.unlink()

    def test_symlink_refused(self):
        try:
            (self.d / "LICENSE").symlink_to(self.d / "other")
        except OSError:
            self.skipTest("Symlinks unavailable")
        self.install("--write", "--confirm-rights", ok=False)
        self.assertFalse((self.d / "other").exists())

    def test_policy_drift(self):
        self.install("--write", "--confirm-rights")
        (self.d / "airl.json").write_text("{}", "utf-8")
        self.cli("check", ".", ok=False)

    def test_license_drift(self):
        self.install("--write", "--confirm-rights")
        with (self.d / "LICENSE").open("a") as f:
            f.write("Different terms.")
        self.cli("check", ".", ok=False)

    def test_rollback(self):
        with patch.object(airl.os, "link", side_effect=OSError("cannot link")):
            with self.assertRaises(OSError):
                airl.write_pair(self.d, {}, {"LICENSE": "text", "airl.json": "{}"})
        self.assertEqual(list(self.d.iterdir()), [])

    def test_replacement_needs_clean_root(self):
        with self.assertRaises((ValueError, subprocess.CalledProcessError)):
            airl.tracked(self.d)

    def test_template_fingerprint_and_copyright(self):
        license_text = "Copyright (c) 2025 Original Author\n\nExample terms."
        fingerprint = airl.hashlib.sha256(b"COPYRIGHT Example terms.").hexdigest()
        with patch.dict(airl.KNOWN, {fingerprint: "Example"}):
            self.assertEqual(airl.identify(license_text), ("Example", license_text.splitlines()[0]))
            for tail in ["\nNew terms", "\nCopyright (c) 2025 Another"]:
                with self.assertRaises(ValueError):
                    airl.identify(license_text + tail)


if __name__ == "__main__":
    unittest.main()
