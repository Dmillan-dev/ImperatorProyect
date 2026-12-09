"""Reject wrong artifacts, omitted results and secrets below High severity."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_pilot_security import check

IMAGE = {"Id": "sha256:exact", "RootFS": {"Layers": ["sha256:layer"]}}
REPORT = {"SchemaVersion": 2, "Metadata": {"ImageID": IMAGE["Id"], "DiffIDs": IMAGE["RootFS"]["Layers"]}, "Results": [{"Class": "os-pkgs"}]}


class ImageSecurityBindingTest(unittest.TestCase):
    def test_exact_clean_report_passes(self):
        self.assertEqual(0, check(REPORT, IMAGE)["secrets"])

    def test_other_image_or_layers_rejected(self):
        for key in ("ImageID", "DiffIDs"):
            report = copy.deepcopy(REPORT)
            report["Metadata"][key] = "different"
            with self.assertRaises(ValueError):
                check(report, IMAGE)

    def test_missing_inventory_rejected(self):
        report = copy.deepcopy(REPORT)
        del report["Results"]
        with self.assertRaises(ValueError):
            check(report, IMAGE)

    def test_low_secret_rejected(self):
        report = copy.deepcopy(REPORT)
        report["Results"][0]["Secrets"] = [{"Severity": "LOW"}]
        with self.assertRaises(ValueError):
            check(report, IMAGE)

    def test_fixable_high_rejected(self):
        report = copy.deepcopy(REPORT)
        report["Results"][0]["Vulnerabilities"] = [{"Severity": "HIGH", "FixedVersion": "fixed"}]
        with self.assertRaises(ValueError):
            check(report, IMAGE)

    def test_residual_is_reported_without_claiming_repair(self):
        report = copy.deepcopy(REPORT)
        report["Results"][0]["Vulnerabilities"] = [{"Severity": "CRITICAL"}]
        self.assertEqual(1, check(report, IMAGE)["residualHighCritical"])
