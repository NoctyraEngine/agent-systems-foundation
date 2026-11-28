import tempfile
import unittest
from pathlib import Path

from scripts.validate_systems import contains_personal_data, scan_personal_data


class PersonalDataScanTests(unittest.TestCase):
    def test_detects_common_windows_and_unix_home_paths(self) -> None:
        # Split fixtures so the repository scan does not flag its own tests.
        examples = (
            "C:" + "\\" + "Users" + "\\" + "alice" + "\\project",
            "/" + "home" + "/" + "alice/project",
            "/" + "Users" + "/" + "alice/project",
            "/" + "root" + "/private",
        )
        for example in examples:
            with self.subTest(example=example):
                self.assertTrue(contains_personal_data(example))

    def test_reports_unreadable_or_non_utf8_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "unreadable.txt").write_bytes(b"\xff")
            errors: list[str] = []

            scan_personal_data(root, errors)

            self.assertEqual(
                errors,
                ["cannot scan unreadable.txt: unreadable or non-UTF-8 file"],
            )

    def test_reports_personal_path_in_scanned_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            private_path = "/" + "home" + "/" + "alice/private"
            (root / "notes.md").write_text(private_path, encoding="utf-8")
            errors: list[str] = []

            scan_personal_data(root, errors)

            self.assertEqual(
                errors,
                ["possible machine-specific personal data in notes.md"],
            )


if __name__ == "__main__":
    unittest.main()
