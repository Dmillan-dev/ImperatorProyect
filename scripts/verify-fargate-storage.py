"""Local Docker storage probes only; no pull, AWS, MVP startup or certification.

Temporary derivatives of the retained images exercise only the proposed /tmp
VOLUME metadata and permissions. This is not a full candidate build or Fargate
acceptance. All temporary images/containers/anonymous volumes are removed.
"""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]


def identity(image):
    # Docker updates volatile usage metadata during builds; it is not content.
    data = {key: image[key] for key in ("Id", "Created", "RootFS", "Config", "Os", "Architecture")}
    data.update(RepoTags=sorted(image.get("RepoTags") or []), RepoDigests=sorted(image.get("RepoDigests") or []))
    return data


def docker(*args):
    return subprocess.check_output(["docker", *args], text=True, stderr=subprocess.STDOUT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=ROOT/"build/aws-readiness/storage-probes.json")
    args = parser.parse_args()
    images = json.loads((ROOT/"docs/operations/local-certification.json").read_text(encoding="utf-8"))["images"]
    users = {"candidate-backend": "10001:10001", "candidate-frontend": "1000:1000",
             "candidate-migration": "10001:10001", "candidate-postgres": "999:999"}
    if len(images) != 4 or {item["component"] for item in images} != set(users):
        raise RuntimeError("Exactly four known retained components are required")
    before = {item["id"]: json.loads(docker("image", "inspect", item["id"]))[0] for item in images}
    results = []
    for item in images:
        user = users[item["component"]]
        tag = "imperator-fargate-storage-probe:" + uuid.uuid4().hex
        created = False
        try:
            with tempfile.TemporaryDirectory(prefix="imperator-volume-") as directory:
                context = Path(directory)
                # Only a previously inspected local tag is used; --pull=false.
                tags = before[item["id"]].get("RepoTags") or []
                if not tags:
                    raise RuntimeError("A retained local image tag is required; no retag/pull attempted")
                (context/"Dockerfile").write_text(
                    "FROM " + tags[0] + "\nUSER 0:0\nRUN chown " + user +
                    " /tmp && chmod 0700 /tmp\nVOLUME [\"/tmp\"]\nUSER " + user + "\n", encoding="utf-8")
                docker("build", "--pull=false", "--network=none", "--tag", tag, str(context))
                created = True
                probe = json.loads(docker("image", "inspect", tag))[0]
                if probe["RootFS"]["Layers"][:-1] != before[item["id"]]["RootFS"]["Layers"]:
                    raise RuntimeError("Probe base layers differ from the inspected retained image")
                check = ("test \"$(id -u):$(id -g)\" = '" + user + "'; "
                         "test \"$(stat -c '%u:%g:%a' /tmp)\" = '" + user + ":700'; "
                         "touch /tmp/imperator-probe; rm /tmp/imperator-probe; "
                         "awk '$2==\"/\" && $4 ~ /(^|,)ro(,|$)/ {found=1} END{exit !found}' /proc/mounts; "
                         "if touch /imperator-readonly-probe 2>/dev/null; then exit 1; fi; printf 'PASS\\n'")
                output = docker("run", "--rm", "--pull=never", "--network=none", "--read-only",
                                "--cap-drop=ALL", "--security-opt=no-new-privileges:true", "--user", user,
                                "--entrypoint", "/bin/sh", tag, "-ec", check)
                results.append({"component": item["component"], "baseId": item["id"],
                                "user": user, "rootReadOnly": True, "tmpMode": "0700",
                                "tmpWritable": True, "result": output.strip()})
        finally:
            if created:
                docker("image", "rm", "--no-prune", tag)
    for image_id, original in before.items():
        current = json.loads(docker("image", "inspect", image_id))[0]
        if identity(current) != identity(original):
            raise RuntimeError("Retained image metadata changed")
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps({"scope": "LOCAL STORAGE PROBES ONLY", "awsExecuted": False,
        "fullCandidateBuild": False, "retainedImagesUnchanged": True, "probes": results}, indent=2)+"\n", encoding="utf-8")
    print("4/4 local storage probes PASS; temporary images removed; retained images unchanged")


if __name__ == "__main__":
    main()
