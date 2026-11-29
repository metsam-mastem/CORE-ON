import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_corpus import validate_manifest


class ManifestValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "data/manifests").mkdir(parents=True)
        (self.root / "data/corpus").mkdir(parents=True)
        self.payload = b"sample corpus fixture"
        (self.root / "data/corpus/sample.txt").write_bytes(self.payload)
        self.manifest_path = self.root / "data/manifests/sample.json"
        self.manifest = {
            "id": "fixture-en-001",
            "title": "Fixture dataset",
            "language": "en",
            "resource_type": "translation",
            "source": {
                "provider": "fixture",
                "canonical_url": "https://example.org/dataset",
                "retrieved_at": "2026-11-30T00:00:00Z"
            },
            "edition": {"version": "1.0", "title": "Fixture", "creator": "Test"},
            "rights": {
                "status": "approved_for_redistribution",
                "license": "CC0-1.0",
                "attribution": "Fixture"
            },
            "coverage": {"status": "complete", "declared_units": 1, "present_units": 1},
            "files": [{
                "path": "data/corpus/sample.txt",
                "sha256": hashlib.sha256(self.payload).hexdigest()
            }]
        }

    def tearDown(self):
        self.temp.cleanup()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_valid_manifest_passes(self):
        self.write_manifest()
        self.assertEqual(validate_manifest(self.manifest_path, self.root), [])

    def test_rights_pending_fails(self):
        self.manifest["rights"]["status"] = "rights_pending"
        self.write_manifest()
        self.assertTrue(any("cannot be distributed" in e for e in validate_manifest(self.manifest_path, self.root)))

    def test_checksum_mismatch_fails(self):
        self.manifest["files"][0]["sha256"] = "0" * 64
        self.write_manifest()
        self.assertTrue(any("sha256 mismatch" in e for e in validate_manifest(self.manifest_path, self.root)))

    def test_complete_coverage_must_match_counts(self):
        self.manifest["coverage"]["present_units"] = 0
        self.write_manifest()
        self.assertTrue(any("cannot be complete" in e for e in validate_manifest(self.manifest_path, self.root)))

    def test_path_traversal_fails(self):
        self.manifest["files"][0]["path"] = "../outside.txt"
        self.write_manifest()
        self.assertTrue(any("escapes repository root" in e for e in validate_manifest(self.manifest_path, self.root)))


if __name__ == "__main__":
    unittest.main()
