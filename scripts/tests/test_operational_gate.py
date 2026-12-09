"""Adversarial tests for the owner decision gate; no Docker/AWS operations."""
import copy
import datetime as dt
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from operations import decision_gate, known_security_gate

NOW = dt.datetime(2026, 12, 8, 12, tzinfo=dt.timezone.utc)
IMAGES = [{"id": "sha256:" + str(i)*64, "platformManifest": "sha256:" + str(i+4)*64} for i in range(4)]


def approved():
    return {"accepted": True, "approvedBy": "Academic owner", "approvedAt": "2026-12-08T10:00:00+00:00", "exclusiveExpiry": "2026-12-15T00:00:00+01:00", "timezone": "Europe/Madrid", "images": copy.deepcopy(IMAGES), "scope": ["Local only", "Synthetic data only"], "excluded": ["AWS", "Production", "Real data"], "renewalAutomatic": False, "transferToFutureImages": False}


class DecisionGateTest(unittest.TestCase):
    def test_exact_owner_approval_is_valid(self):
        self.assertEqual([], decision_gate(approved(), IMAGES, NOW))

    def reject(self, key, value):
        data = approved()
        data[key] = value
        self.assertTrue(decision_gate(data, IMAGES, NOW))

    def test_pending_decision_is_rejected(self):
        self.reject("accepted", False)

    def test_missing_owner_is_rejected(self):
        self.reject("approvedBy", None)

    def test_future_approval_is_rejected(self):
        self.reject("approvedAt", "2026-12-10T00:00:00+01:00")

    def test_invalid_approval_time_is_rejected(self):
        self.reject("approvedAt", "not-a-date")

    def test_expired_decision_is_rejected(self):
        self.reject("exclusiveExpiry", "2026-12-08T00:00:00+01:00")

    def test_exclusive_boundary_is_rejected(self):
        self.reject("exclusiveExpiry", NOW.isoformat())

    def test_naive_expiry_is_rejected(self):
        self.reject("exclusiveExpiry", "2026-12-15T00:00:00")

    def test_changed_index_is_rejected(self):
        data = approved()
        data["images"][0]["id"] = "sha256:" + "f"*64
        self.assertTrue(decision_gate(data, IMAGES, NOW))

    def test_changed_platform_is_rejected(self):
        data = approved()
        data["images"][0]["platformManifest"] = "sha256:" + "f"*64
        self.assertTrue(decision_gate(data, IMAGES, NOW))

    def test_extra_duplicate_image_is_rejected(self):
        data = approved()
        data["images"].append(data["images"][0])
        self.assertTrue(decision_gate(data, IMAGES, NOW))

    def test_cloud_scope_is_rejected(self):
        self.reject("excluded", ["Production", "Real data"])

    def test_real_data_scope_is_rejected(self):
        self.reject("scope", ["Local only"])

    def test_automatic_transfer_is_rejected(self):
        self.reject("transferToFutureImages", True)

    def test_automatic_renewal_is_rejected(self):
        self.reject("renewalAutomatic", True)

    def test_pending_rehearsal_stops_before_docker_or_keys(self):
        spec = importlib.util.spec_from_file_location("local_rehearsal", ROOT / "scripts/tfg/rehearse-local.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        data = approved()
        data["accepted"] = False
        (ROOT / "build").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT/"build") as directory:
            path = Path(directory)/"decision.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with patch.object(module, "image_gate") as docker, patch("builtins.print"):
                self.assertEqual(2, module.main(["--decision", str(path)]))
                docker.assert_not_called()

    def test_known_fixable_findings_block_only_the_affected_ids(self):
        record = {"knownSecurityFindings": {"retainedImages": [
            {"imageId": IMAGES[0]["id"], "component": "frontend", "knownFixableHighCritical": True}
        ]}}
        self.assertTrue(known_security_gate(IMAGES, record))
        self.assertEqual([], known_security_gate([dict(IMAGES[0], id="different")], record))

    def test_known_findings_stop_rehearsal_before_docker_or_keys(self):
        spec = importlib.util.spec_from_file_location("local_rehearsal_hold", ROOT / "scripts/tfg/rehearse-local.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        (ROOT / "build").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT/"build") as directory:
            path = Path(directory)/"decision.json"
            path.write_text(json.dumps(approved()), encoding="utf-8")
            with patch.object(module, "decision_gate", return_value=[]), patch.object(module, "known_security_gate", return_value=["Known fixable finding"]), patch.object(module, "image_gate") as docker, patch("builtins.print"):
                self.assertEqual(2, module.main(["--decision", str(path)]))
                docker.assert_not_called()


if __name__ == "__main__":
    unittest.main()
