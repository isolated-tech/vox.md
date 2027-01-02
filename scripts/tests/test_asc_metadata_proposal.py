"""The App Store metadata proposal keeps the approved Fastlane descriptions."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/localization/prepare_asc_metadata.py"
PROPOSAL = ROOT / "artifacts/localization/metadata-proposal"
sys.path.insert(0, str(SCRIPT.parent))
import prepare_asc_metadata as prepare  # noqa: E402


class AscMetadataProposalTests(unittest.TestCase):
    def assert_approved_descriptions(self, proposal: Path) -> None:
        for locale in prepare.ASC_LOCALES:
            with self.subTest(locale=locale):
                approved = ROOT / "fastlane/metadata" / locale / "description.txt"
                proposed = proposal / "fastlane" / locale / "description.txt"
                self.assertEqual(
                    proposed.read_text(encoding="utf-8").rstrip(),
                    approved.read_text(encoding="utf-8").rstrip(),
                    "rerun scripts/localization/prepare_asc_metadata.py --reviewed-only",
                )

    def test_committed_proposal_matches_fastlane(self) -> None:
        self.assert_approved_descriptions(PROPOSAL)

    def test_reviewed_only_replaces_stale_descriptions(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "proposal"
            shutil.copytree(PROPOSAL, output)
            for locale in prepare.ASC_LOCALES:
                (output / "fastlane" / locale / "description.txt").write_text("stale\n")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--reviewed-only", "--output", str(output)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assert_approved_descriptions(output)

    def test_reviewed_overrides_hold_no_descriptions(self) -> None:
        for locale, fields in prepare.METADATA_REVIEWED.items():
            self.assertNotIn("description.txt", fields, locale)


if __name__ == "__main__":
    unittest.main()
