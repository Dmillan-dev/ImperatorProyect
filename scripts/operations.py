"""Local-only operator entry. No AWS CLI, live plan, apply, image pull or deployment."""
from __future__ import annotations
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "docs/tfg/evidence/2026-12-07-security-closure"
IMAGES = EVIDENCE / "candidate-images.json"
CURRENT_DECISION = ROOT / "docs/operations/r20-decision.json"
DEFAULT_DECISION = CURRENT_DECISION if CURRENT_DECISION.is_file() else EVIDENCE / "R20_REVIEW_REQUIRED.json"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def decision_gate(decision: dict, images: list, now=None) -> list[str]:
    """Fail closed before creating secrets or containers; the operator approves risk."""
    errors = []
    if not isinstance(decision, dict):
        return ["R-20 decision must be a JSON object"]
    if decision.get("accepted") is not True:
        errors.append("R-20 requires explicit owner acceptance")
    if not decision.get("approvedBy") or not decision.get("approvedAt"):
        errors.append("R-20 has no recorded owner/time")
    try:
        approved = dt.datetime.fromisoformat(decision.get("approvedAt", "").replace("Z", "+00:00"))
        if approved.tzinfo is None or approved > (now or dt.datetime.now(dt.timezone.utc)):
            errors.append("R-20 approval time is invalid or in the future")
    except (TypeError, ValueError, AttributeError):
        errors.append("R-20 approval time needs an ISO timestamp with UTC offset")
    expiry = decision.get("exclusiveExpiry")
    try:
        parsed = dt.datetime.fromisoformat(expiry.replace("Z", "+00:00"))
        if parsed.tzinfo is None or parsed <= (now or dt.datetime.now(dt.timezone.utc)):
            errors.append("R-20 expired or timezone missing")
    except (TypeError, ValueError, AttributeError):
        errors.append("R-20 needs an exclusive expiry with UTC offset")
    if decision.get("timezone") != "Europe/Madrid":
        errors.append("R-20 timezone must be Europe/Madrid")
    expected = {(i["id"], i["platformManifest"]) for i in images}
    approved_images = decision.get("images", [])
    if not isinstance(approved_images, list) or not all(isinstance(i, dict) for i in approved_images):
        approved_images = []
    actual = {(i.get("id"), i.get("platformManifest")) for i in approved_images}
    if len(images) != 4 or len(expected) != 4 or len(approved_images) != 4 or actual != expected:
        errors.append("R-20 does not bind the exact four indices/platform manifests")
    raw_scope = decision.get("scope", [])
    raw_excluded = decision.get("excluded", [])
    scope = " ".join(raw_scope).lower() if isinstance(raw_scope, list) and all(isinstance(x, str) for x in raw_scope) else ""
    excluded = {str(x).lower() for x in raw_excluded} if isinstance(raw_excluded, list) else set()
    if "local" not in scope or "synthetic" not in scope or not {"aws", "production", "real data"} <= excluded:
        errors.append("R-20 must restrict use to local synthetic data and exclude AWS/production/real data")
    if decision.get("renewalAutomatic") is not False or decision.get("transferToFutureImages") is not False:
        errors.append("R-20 cannot renew or transfer automatically")
    return errors


def image_gate(images: list) -> tuple[list, list]:
    present, errors = [], []
    try:
        for image in images:
            result = subprocess.run(["docker", "image", "inspect", image["id"]], capture_output=True, text=True)
            if result.returncode:
                errors.append("Image unavailable: " + image["component"])
                continue
            actual = json.loads(result.stdout)[0]
            if actual["Id"] != image["id"] or actual["RootFS"]["Layers"] != image["rootfsDiffIds"]:
                errors.append("Image identity/layers differ: " + image["component"])
            else:
                present.append({"component": image["component"], "id": image["id"]})
    except (OSError, ValueError, KeyError) as error:
        errors.append("Docker inventory unavailable: " + type(error).__name__)
    return present, errors


def known_security_gate(images: list, record=None) -> list[str]:
    """A historical acceptance/cached scan cannot clear known fixable findings."""
    path = ROOT / "docs/operations/aws-readiness.json"
    if record is None:
        record = load(path) if path.is_file() else {}
    expected_ids = {image["id"] for image in images}
    affected = [row for row in record.get("knownSecurityFindings", {}).get("retainedImages", [])
                if row.get("imageId") in expected_ids and row.get("knownFixableHighCritical") is True]
    return ["Known fixable High/Critical findings affect retained " + row["component"] +
            "; historical R-20/cached DB results do not clear them" for row in affected]


def status(decision_path: Path) -> dict:
    images = load(IMAGES)
    decision = load(decision_path)
    present, image_errors = image_gate(images)
    errors = decision_gate(decision, images) + known_security_gate(images) + image_errors
    return {"scope": "LOCAL / OFFLINE", "imagesPresent": len(present), "images": present,
            "localRehearsalAuthorized": not errors, "blockers": errors,
            "awsDeploymentAuthorized": False, "awsBlockers": ["R-04 IAM scope", "R-05 reviewed-plan binding", "D101/D095 identity", "Account/region/cost/apply approval"],
            "decisionPath": str(decision_path), "next": "Rehearse exact local images after valid R-20; complete A-S4 before deployment gates"}


def scan_offline(images: list, report: Path) -> dict:
    """Use a locally stored scanner and DB only; never refresh or contact a registry."""
    known_errors = known_security_gate(images)
    if known_errors:
        raise RuntimeError("; ".join(known_errors))
    common = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, text=True).strip())
    if not common.is_absolute():
        common = (ROOT / common).resolve()
    repository = common.parent
    preferred = repository / "build/tools/trivy-cache"
    legacy = repository / "output/tfg/security-20261027/scan/trivy-cache"
    cache = Path(os.environ.get("IMPERATOR_TRIVY_CACHE", preferred if preferred.is_dir() else legacy)).resolve()
    if not (cache / "db/metadata.json").is_file() or not (cache / "java-db/metadata.json").is_file():
        raise RuntimeError("Stored Trivy databases missing; set IMPERATOR_TRIVY_CACHE; no download attempted")
    tool = "aquasec/trivy@sha256:62b1e65e8869bc4b4c6aa4fa2b21595256c7c2f6018a9d9ad61caf87187c1969"
    if subprocess.run(["docker", "image", "inspect", tool], capture_output=True).returncode:
        raise RuntimeError("Pinned Trivy image is not local; no pull attempted")
    scan = report / "image-scans"
    scan.mkdir(parents=True, exist_ok=True)
    (scan / "empty.yaml").write_text("{}\n", encoding="utf-8")
    (scan / "no-ignore").write_text("", encoding="utf-8")
    summary = []
    for image in images:
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", image["id"]):
            raise RuntimeError("Malformed image identity")
        name = image["component"].removeprefix("candidate-")
        command = ["docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--tmpfs", "/tmp", "--mount", "type=bind,source="+scan.as_posix()+",target=/work", "--mount", "type=bind,source="+cache.as_posix()+",target=/cache", "--mount", "type=bind,source=/var/run/docker.sock,target=/var/run/docker.sock", "--entrypoint", "trivy", tool, "--cache-dir", "/cache", "--config", "/work/empty.yaml", "image", "--skip-version-check", "--skip-db-update", "--skip-java-db-update", "--offline-scan", "--image-src", "docker", "--scanners", "vuln,secret", "--ignorefile", "/work/no-ignore", "--no-progress", "--format", "json", "--output", "/work/"+name+".json", image["id"]]
        with (scan / (name+".log")).open("wb") as log:
            process = subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
        if process.returncode:
            raise RuntimeError("Offline scan failed: "+name)
        data = load(scan / (name+".json"))
        if data["Metadata"]["ImageID"] != image["id"] or data["Metadata"]["DiffIDs"] != image["rootfsDiffIds"]:
            raise RuntimeError("Scan/image binding differs: "+name)
        vulnerabilities = [v for result in data.get("Results", []) for v in result.get("Vulnerabilities", [])]
        fixed_hc = [v for v in vulnerabilities if v.get("Severity") in ["HIGH", "CRITICAL"] and v.get("FixedVersion")]
        findings = [v for result in data.get("Results", []) for v in result.get("Secrets", [])]
        summary.append({"component": name, "id": image["id"], "fixableHighCritical": len(fixed_hc), "secrets": len(findings)})
        if fixed_hc or findings:
            raise RuntimeError("Security gate blocked: "+name+"; inspect complete local report")
    result = {"technicalGate": "PASS", "network": "none", "database": load(cache/"db/metadata.json"), "javaDatabase": load(cache/"java-db/metadata.json"), "images": summary, "scope": "Recorded cached databases; not proof of the latest online advisory state or full native binary coverage"}
    (scan/"summary.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    return result


def terraform_offline(report: Path) -> list:
    common = subprocess.check_output(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, text=True).strip()
    common_path = Path(common)
    if not common_path.is_absolute():
        common_path = (ROOT / common_path).resolve()
    tools = common_path.parent / "build/tools"
    executable = tools / "terraform-1.16.3/terraform.exe"
    if not executable.is_file():
        found = shutil.which("terraform")
        if not found:
            raise RuntimeError("Terraform1.16.3 must be available locally; no download attempted")
        executable = Path(found)
    mirror = Path(os.environ.get("IMPERATOR_TF_PROVIDER_MIRROR", tools / "terraform-plugin-cache")).resolve()
    provider = mirror / "registry.terraform.io/hashicorp/aws/6.65.0"
    if not provider.is_dir():
        raise RuntimeError("AWS6.65.0 provider mirror missing; offline mode never downloads it")
    report.mkdir(parents=True, exist_ok=True)
    config = report / "terraform-offline.tfrc"
    config.write_text('provider_installation {\n filesystem_mirror { path = "' + mirror.as_posix() + '" include = ["registry.terraform.io/hashicorp/aws"] }\n}\n', encoding="utf-8")
    empty = report / "empty-aws-config"
    empty.write_text("", encoding="utf-8")
    # Exclude inherited credentials, CLI arguments and provider overrides.
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("AWS_", "TF_"))}
    env.update(TF_CLI_CONFIG_FILE=str(config), TF_DATA_DIR=str(report / "tfdata"), TF_IN_AUTOMATION="true", TF_INPUT="false", CHECKPOINT_DISABLE="1",
               AWS_EC2_METADATA_DISABLED="true", AWS_SHARED_CREDENTIALS_FILE=str(empty), AWS_CONFIG_FILE=str(empty), AWS_ENDPOINT_URL="http://127.0.0.1:9")
    version = subprocess.check_output([str(executable), "version", "-json"], cwd=ROOT, env=env, text=True)
    if json.loads(version)["terraform_version"] != "1.16.3":
        raise RuntimeError("Offline verification requires Terraform1.16.3")
    results = []
    def run(label, args):
        with (report / (label + ".log")).open("wb") as log:
            process = subprocess.run([str(executable), *args], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
        results.append({"check": label, "exitCode": process.returncode, "command": [str(executable), *args]})
        if process.returncode:
            raise RuntimeError(label + " failed; inspect local report; no AWS fallback performed")
    run("format", ["fmt", "-check", "-recursive", "infra/aws/terraform"])
    for name in ["bootstrap", "pilot"]:
        directory = ROOT / "infra/aws/terraform" / name
        tests = list(directory.glob("*.tftest.hcl"))
        if not tests or any('mock_provider "aws"' not in p.read_text(encoding="utf-8") or re.search(r"command\s*=\s*apply", p.read_text(encoding="utf-8")) for p in tests):
            raise RuntimeError("Offline tests require mocked AWS providers and plan-only runs")
        prefix = "-chdir=" + str(directory)
        run(name + "-init", [prefix, "init", "-backend=false", "-lockfile=readonly", "-input=false"])
        run(name + "-validate", [prefix, "validate"])
        run(name + "-mock-tests", [prefix, "test", "-no-color"])
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["status", "offline"])
    parser.add_argument("--decision", type=Path, default=DEFAULT_DECISION)
    args = parser.parse_args()
    report = ROOT / "build/offline-operations"
    report.mkdir(parents=True, exist_ok=True)
    data = status(args.decision)
    if args.mode == "offline":
        if data["imagesPresent"] != 4:
            raise RuntimeError("All four exact local images are required; no build/pull attempted")
        data["securityChecks"] = scan_offline(load(IMAGES), report)
        data["terraformChecks"] = terraform_offline(report)
        data["offlineChecks"] = "PASS (mock/configuration only; not deployment authorization)"
    (report / "status.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("IMPERATOR | LOCAL / OFFLINE")
    print("Exact local images:", str(data["imagesPresent"]) + "/4")
    print("R-20 / local rehearsal:", "AUTHORIZED" if data["localRehearsalAuthorized"] else "BLOCKED")
    for blocker in data["blockers"]:
        print(" -", blocker)
    if "offlineChecks" in data:
        print(data["offlineChecks"])
    print("AWS deployment: NOT AUTHORIZED")
    print("Report:", report / "status.json")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError) as error:
        print("STOP:", str(error), file=sys.stderr)
        sys.exit(1)
