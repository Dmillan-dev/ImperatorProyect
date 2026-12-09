"""Bind a private, versioned Terraform plan to one reviewed workflow execution.

Only the explicit store/fetch CLI commands invoke AWS. Imports and unit tests
do not. Binary plans may contain secrets: never upload them to GitHub artifacts.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def binding(env):
    source = env["SOURCE_SHA"]
    if not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("Full source SHA required")
    if not re.fullmatch(r"[0-9a-f]{40}", env["GITHUB_SHA"]):
        raise ValueError("Full infrastructure/workflow SHA required")
    for key in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT"):
        if not re.fullmatch(r"[1-9][0-9]*", env[key]):
            raise ValueError("Invalid workflow execution identity")
    if env["PLAN_PHASE"] not in ("inactive", "activate"):
        raise ValueError("Invalid plan phase")
    images = {name: env["TF_VAR_" + name + "_image_uri"] for name in
              ("backend", "frontend", "migration", "database_admin")}
    for image in images.values():
        if not re.fullmatch(r"[0-9]{12}\.dkr\.ecr\.[a-z0-9-]+\.amazonaws\.com/imperator/pilot/[a-z-]+@sha256:[0-9a-f]{64}", image):
            raise ValueError("Exact pilot ECR image digests required")
    return {"sourceRevision": source, "infrastructureRevision": env["GITHUB_SHA"], "runId": env["GITHUB_RUN_ID"],
            "runAttempt": env["GITHUB_RUN_ATTEMPT"], "phase": env["PLAN_PHASE"],
            "repository": env["GITHUB_REPOSITORY"], "bucket": env["PLAN_BUCKET"],
            "region": env["AWS_REGION"], "kmsKey": env["PLAN_KMS_KEY_ARN"],
            "lockSha256": sha256("infra/aws/terraform/pilot/.terraform.lock.hcl"),
            "variablesSha256": hashlib.sha256(json.dumps({k: v for k, v in env.items()
                if k.startswith("TF_VAR_") and k != "TF_VAR_activate_services"}, sort_keys=True).encode()).hexdigest(),
            "images": images}


def object_key(expected):
    return ("approved-plans/pilot/" + expected["runId"] + "/" +
            expected["runAttempt"] + "/" + expected["phase"] + ".tfplan")


def validate(receipt, expected, now=None):
    if receipt.get("binding") != expected or receipt.get("key") != object_key(expected):
        raise ValueError("Reviewed plan binding mismatch")
    if not re.fullmatch(r"[0-9a-f]{64}", receipt.get("sha256", "")):
        raise ValueError("Invalid reviewed plan hash")
    if not isinstance(receipt.get("versionId"), str) or receipt["versionId"] in ("", "null", "None"):
        raise ValueError("A versioned private S3 plan is required")
    expiry = dt.datetime.fromisoformat(receipt["exclusiveExpiry"])
    created = dt.datetime.fromisoformat(receipt["createdAt"])
    now = now or dt.datetime.now(dt.timezone.utc)
    if expiry.tzinfo is None or created.tzinfo is None or not created <= now < expiry:
        raise ValueError("Plan expired or timestamps invalid; explicitly create/review another plan")
    if expiry - created > dt.timedelta(hours=6):
        raise ValueError("Plan approval window exceeds six hours")


def aws_json(*args):
    result = subprocess.run(["aws", *args, "--output", "json", "--no-cli-pager"],
                            check=True, capture_output=True, text=True)
    return json.loads(result.stdout)


def store(plan, receipt_path, env):
    expected = binding(env)
    key = object_key(expected)
    result = aws_json("s3api", "put-object", "--bucket", expected["bucket"],
                      "--key", key, "--body", str(plan),
                      "--server-side-encryption", "aws:kms",
                      "--ssekms-key-id", expected["kmsKey"])
    if result.get("ServerSideEncryption") != "aws:kms" or result.get("SSEKMSKeyId") != expected["kmsKey"]:
        raise ValueError("Private plan encryption identity mismatch")
    now = dt.datetime.now(dt.timezone.utc)
    receipt = {"schemaVersion": 1, "binding": expected, "key": key,
               "versionId": result.get("VersionId"), "sha256": sha256(plan),
               "createdAt": now.isoformat(),
               "exclusiveExpiry": (now + dt.timedelta(hours=6)).isoformat()}
    validate(receipt, expected, now)
    Path(receipt_path).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return sha256(receipt_path)


def fetch(plan, receipt_path, reviewed_receipt_sha, env):
    if not re.fullmatch(r"[0-9a-f]{64}", reviewed_receipt_sha) or sha256(receipt_path) != reviewed_receipt_sha:
        raise ValueError("Receipt differs from the pre-approval job output")
    receipt = json.loads(Path(receipt_path).read_text(encoding="utf-8"))
    expected = binding(env)
    validate(receipt, expected)
    result = aws_json("s3api", "get-object", "--bucket", expected["bucket"],
                      "--key", receipt["key"], "--version-id", receipt["versionId"], str(plan))
    if (result.get("VersionId") != receipt["versionId"] or
            result.get("ServerSideEncryption") != "aws:kms" or
            result.get("SSEKMSKeyId") != expected["kmsKey"] or sha256(plan) != receipt["sha256"]):
        raise ValueError("Downloaded plan identity or encryption mismatch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("store", "fetch"))
    parser.add_argument("--phase", required=True, choices=("inactive", "activate"))
    parser.add_argument("--receipt", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--receipt-sha", default="")
    args = parser.parse_args()
    env = dict(os.environ, PLAN_PHASE=args.phase)
    if args.mode == "store":
        digest = store(args.plan, args.receipt, env)
        with Path(env["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
            output.write("receipt_sha=" + digest + "\n")
        print("Private reviewed plan stored; receipt SHA256:", digest)
    else:
        fetch(args.plan, args.receipt, args.receipt_sha, env)
        print("Exact private reviewed plan verified; no replan performed")


if __name__ == "__main__":
    main()
