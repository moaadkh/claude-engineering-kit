"""Exercise the real structural checker in a disposable copy of the kit."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


def new_fixture(lessons):
    directory = Path(tempfile.mkdtemp(dir=lessons))
    return directory / "fixture.md"


class LessonDiscovery(unittest.TestCase):
    def test_fixture_leaves_external_marker_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / "marker"
            marker.write_bytes(b"unchanged")
            source = Path(tmp) / "source"
            (source / "nested").mkdir(parents=True)
            try:
                (source / "nested" / "fixture.md").symlink_to(marker)
            except (OSError, NotImplementedError) as error:
                self.skipTest(f"Symlinks unavailable: {error}")
            lessons = Path(tmp) / "lessons"
            shutil.copytree(source, lessons, symlinks=True)
            new_fixture(lessons).write_bytes(b"test lesson")
            self.assertEqual(marker.read_bytes(), b"unchanged")

    def test_header(self):
        cases = [
            ("# Test\nUse when: reading.", True),
            ("# Test\nUse when: reading.\n\nText.", True),
            ("# Test\n\nUse when: reading.", True),
            ("# בדיקה\r\n\r\nUse when: reading.", True),
            ("# Test\n   \nUse when: reading.", True),
            ("# Test\nUse when: reading.\n## Example", True),
            ("", False),
            ("# Test", False),
            ("Title\n\nUse when: reading.", False),
            ("#  \n\nUse when: reading.", False),
            ("# Test\n\nUse when:  ", False),
            ("# Test\nUse when: A\nUse when: B", False),
            ("# Test\nUse when: A\n  Use when: B", False),
            ("# Test\n\nUse when: A\nUse when: B", False),
            ("# Test\n\nUse when: A\nText.", True),
            ("# Test\n\nUse when: A\n```\nUse when: example\n```", True),
            ("# Test\n\n\nUse when: reading.", False),
            ("# Test\nOther\nUse when: reading.", False),
        ]
        base = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("README.md", "CLAUDE.md", "CONTRIBUTING.md", "LICENSE",
                         "tests/check.py", ".claude/skills/engineering-review/SKILL.md"):
                (root / name).parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(base / name, root / name)
            for folder in ("lessons", "docs"):
                shutil.copytree(base / folder, root / folder, symlinks=True)
            sample = new_fixture(root / "lessons")
            for header, expected in cases:
                with self.subTest(header=header):
                    sample.write_bytes(header.encode("utf-8"))
                    result = subprocess.run(
                        [sys.executable, "-I", "-B", "tests/check.py"], cwd=root,
                        capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0 if expected else 1, result.stderr)
                    if not expected:
                        self.assertIn("fixture.md", result.stderr)
                        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
