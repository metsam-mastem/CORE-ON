#!/usr/bin/env python3
"""Validate CORE-ON edition manifests and optional corpus file checksums.

This validator deliberately does not judge Qur'anic correctness or grant
redistribution rights. It checks metadata completeness, explicit rights
approval, safe paths, declared coverage, and byte-level SHA-256 integrity.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED = (
    "id", "title", "language", "resource_type", "source",
    "edition", "rights", "coverage", "files",
)
ALLOWED_TYPES = {"quran_text", "translation", "tafsir", "audio", "image", "book", "linguistic_dataset"}
APPROVED_RIGHTS = {"approved_for_redistribution", "public_domain_verified"}
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
LANG_RE = re.compile(r"^[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$")


class ValidationError(ValueError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"{path}: cannot read valid UTF-8 JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValidationError(f"{path}: top-level JSON value must be an object")
    return value


def validate_manifest(path: Path, root: Path) -> list[str]:
    errors: list[str] = []
    try:
        item = load_json(path)
        missing = [key for key in REQUIRED if key not in item]
        if missing:
            raise ValidationError(f"missing required fields: {', '.join(missing)}")

        if not isinstance(item["id"], str) or not item["id"].strip():
            errors.append("id must be a non-empty string")
        if item["resource_type"] not in ALLOWED_TYPES:
            errors.append(f"resource_type must be one of {sorted(ALLOWED_TYPES)}")
        if not isinstance(item["language"], str) or not LANG_RE.match(item["language"]):
            errors.append("language must be a BCP-47-like language tag (for example ar, fa, en)")
        if not isinstance(item["source"], dict):
            errors.append("source must be an object")
        else:
            for key in ("canonical_url", "retrieved_at", "provider"):
                if not item["source"].get(key):
                    errors.append(f"source.{key} is required")
        if not isinstance(item["edition"], dict):
            errors.append("edition must be an object")
        else:
            for key in ("version", "title", "creator"):
                if not item["edition"].get(key):
                    errors.append(f"edition.{key} is required")
        if not isinstance(item["rights"], dict):
            errors.append("rights must be an object")
        else:
            status = item["rights"].get("status", "rights_pending")
            if status not in APPROVED_RIGHTS:
                errors.append(
                    f"rights.status={status!r}: corpus files cannot be distributed; "
                    "only explicitly approved redistribution/public-domain statuses pass"
                )
            if not item["rights"].get("license"):
                errors.append("rights.license is required")
            if not item["rights"].get("attribution"):
                errors.append("rights.attribution is required (use an explicit value such as 'Not required' only when verified)")
        if not isinstance(item["coverage"], dict):
            errors.append("coverage must be an object")
        else:
            for key in ("status", "declared_units", "present_units"):
                if key not in item["coverage"]:
                    errors.append(f"coverage.{key} is required")
            declared = item["coverage"].get("declared_units")
            present = item["coverage"].get("present_units")
            if isinstance(declared, int) and isinstance(present, int):
                if declared < 0 or present < 0 or present > declared:
                    errors.append("coverage counts must satisfy 0 <= present_units <= declared_units")
                if item["coverage"].get("status") == "complete" and present != declared:
                    errors.append("coverage cannot be complete unless present_units equals declared_units")
        if not isinstance(item["files"], list) or not item["files"]:
            errors.append("files must be a non-empty array")
        else:
            for index, record in enumerate(item["files"]):
                label = f"files[{index}]"
                if not isinstance(record, dict):
                    errors.append(f"{label} must be an object")
                    continue
                rel = record.get("path")
                digest = record.get("sha256")
                if not isinstance(rel, str) or not rel:
                    errors.append(f"{label}.path is required")
                    continue
                candidate = (root / rel).resolve()
                try:
                    candidate.relative_to(root.resolve())
                except ValueError:
                    errors.append(f"{label}.path escapes repository root")
                    continue
                if not candidate.is_file():
                    errors.append(f"{label}.path does not exist: {rel}")
                    continue
                if not isinstance(digest, str) or not SHA256_RE.match(digest):
                    errors.append(f"{label}.sha256 must be a 64-character lowercase SHA-256 digest")
                    continue
                actual = hashlib.sha256(candidate.read_bytes()).hexdigest()
                if actual != digest:
                    errors.append(f"{label}.sha256 mismatch for {rel}: expected {digest}, got {actual}")
    except ValidationError as exc:
        errors.append(str(exc))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifests-dir", default="data/manifests")
    args = parser.parse_args()
    root = Path.cwd()
    directory = Path(args.manifests_dir)
    manifests = sorted(directory.glob("*.json")) if directory.exists() else []
    if not manifests:
        print(f"INFO: no edition manifests found in {directory}; nothing to validate yet.")
        return 0
    failed = False
    for manifest in manifests:
        errors = validate_manifest(manifest, root)
        if errors:
            failed = True
            for error in errors:
                print(f"FAIL {manifest}: {error}")
        else:
            print(f"PASS {manifest}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
