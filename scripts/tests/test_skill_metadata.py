import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skill_metadata import read_description


class DiscoveryMetadataTests(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example" / "SKILL.md"
            path.parent.mkdir()
            path.write_text(text, encoding="utf-8")
            return read_description(path)

    def test_body_cannot_supply_required_fields(self):
        with self.assertRaisesRegex(ValueError, "name must match"):
            self.read("---\ntitle: Example\n---\nname: example\ndescription: in the body\n")

    def test_name_matches_install_directory(self):
        with self.assertRaisesRegex(ValueError, "name must match"):
            self.read("---\nname: Different\ndescription: Example\n---\n")

    def test_empty_and_duplicate_descriptions_fail(self):
        for fields in ("description: ''", "description: One\ndescription: Two"):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                self.read(f"---\nname: example\n{fields}\n---\n")

    def test_folded_yaml_ignores_body_example(self):
        text = "---\nname: example\ndescription: >-\n  Read one\n  or two.\n---\ndescription: Ignore\n"
        self.assertEqual(self.read(text), "Read one or two.")
