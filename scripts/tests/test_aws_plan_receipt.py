"""Adversarial plan identity checks; never contact AWS."""
import copy
import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import aws_plan_receipt as plans

NOW = dt.datetime(2026, 12, 9, 12, tzinfo=dt.timezone.utc)
EXPECTED = {"sourceRevision": "a"*40, "runId": "100", "runAttempt": "1",
            "phase": "inactive", "repository": "owner/repo", "bucket": "private-state",
            "region": "eu-west-1", "kmsKey": "exact-key", "lockSha256": "b"*64,
            "images": {"backend": "exact-digest"}}


def receipt():
    return {"binding": copy.deepcopy(EXPECTED), "key": plans.object_key(EXPECTED),
            "sha256": "c"*64, "versionId": "immutable-s3-version",
            "createdAt": (NOW-dt.timedelta(minutes=1)).isoformat(),
            "exclusiveExpiry": (NOW+dt.timedelta(hours=1)).isoformat()}


class ReviewedPlanTest(unittest.TestCase):
    def test_exact_receipt_is_valid(self):
        plans.validate(receipt(), EXPECTED, NOW)

    def test_changed_bindings_are_rejected(self):
        for field in EXPECTED:
            with self.subTest(field=field):
                data = receipt()
                data["binding"][field] = "changed"
                with self.assertRaises(ValueError):
                    plans.validate(data, EXPECTED, NOW)

    def test_changed_object_key_is_rejected(self):
        data = receipt()
        data["key"] += "-substitute"
        with self.assertRaises(ValueError):
            plans.validate(data, EXPECTED, NOW)

    def test_unversioned_plan_is_rejected(self):
        for version in (None, "", "null", "None"):
            data = receipt()
            data["versionId"] = version
            with self.assertRaises(ValueError):
                plans.validate(data, EXPECTED, NOW)

    def test_expiry_is_exclusive(self):
        data = receipt()
        data["exclusiveExpiry"] = NOW.isoformat()
        with self.assertRaises(ValueError):
            plans.validate(data, EXPECTED, NOW)

    def test_excessive_window_is_rejected(self):
        data = receipt()
        data["exclusiveExpiry"] = (NOW+dt.timedelta(days=1)).isoformat()
        with self.assertRaises(ValueError):
            plans.validate(data, EXPECTED, NOW)

    def test_future_and_naive_timestamps_are_rejected(self):
        for timestamp in ((NOW+dt.timedelta(minutes=1)).isoformat(), "2026-12-09T12:00:00"):
            data = receipt()
            data["createdAt"] = timestamp
            with self.assertRaises(ValueError):
                plans.validate(data, EXPECTED, NOW)

    def test_tampered_receipt_never_contacts_aws(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/"receipt.json"
            path.write_text(json.dumps(receipt()), encoding="utf-8")
            with patch.object(plans, "aws_json") as aws:
                with self.assertRaises(ValueError):
                    plans.fetch(Path(directory)/"plan", path, "d"*64, {})
                aws.assert_not_called()

    def test_download_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/"receipt.json"
            plan = Path(directory)/"plan"
            plan.write_bytes(b"substituted binary")
            data = receipt()
            data["createdAt"] = dt.datetime.now(dt.timezone.utc).isoformat()
            data["exclusiveExpiry"] = (dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=1)).isoformat()
            path.write_text(json.dumps(data), encoding="utf-8")
            response = {"VersionId": data["versionId"], "ServerSideEncryption": "aws:kms", "SSEKMSKeyId": EXPECTED["kmsKey"]}
            with patch.object(plans, "binding", return_value=EXPECTED), patch.object(plans, "aws_json", return_value=response):
                with self.assertRaises(ValueError):
                    plans.fetch(plan, path, plans.sha256(path), {})


if __name__ == "__main__":
    unittest.main()
