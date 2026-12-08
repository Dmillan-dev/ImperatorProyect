"""Probe Docker's actual ignore handling with inert canaries, never MVP images."""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ["runtime.env", "private.auto.tfvars.json", "release.tfplan.json",
           "terraform.tfstate", "local.dump", "local.sql.gz",
           "postgres-owner-password", "postgres-app-password"]


def images():
    return set(subprocess.check_output(["docker", "image", "ls", "--all", "--no-trunc", "--quiet"], text=True).splitlines())


def main():
    report = ROOT / "build/publication-contexts"
    report.mkdir(parents=True, exist_ok=True)
    before = images()
    profiles = [
        ("backend", ROOT, "backend-java", "infra/docker/backend/Dockerfile.dockerignore"),
        ("frontend", ROOT, "frontend", "infra/docker/frontend/Dockerfile.dockerignore"),
        ("migration", ROOT, "database/migrations", "infra/aws/images/migration/Dockerfile.dockerignore"),
        ("postgres", ROOT / "infra/docker/postgresql", "infra/docker/postgresql", "infra/docker/postgresql/Dockerfile.dockerignore"),
    ]
    results = []
    for label, context, parent, rules in profiles:
        probe = ROOT / parent / ".imperator-publication-audit"
        if probe.exists() or not probe.resolve().is_relative_to(ROOT):
            raise RuntimeError("Refuse to replace an existing/outside probe directory")
        probe.mkdir()
        try:
            for name in [*PRIVATE, "public.txt"]:
                (probe / name).write_text("Inert publication audit canary; no credential.\n", encoding="utf-8")
            with tempfile.TemporaryDirectory(prefix=label+"-", dir=report) as temporary:
                work = Path(temporary)
                dockerfile = work / "Dockerfile"
                dockerfile.write_text("FROM scratch\nCOPY . /context/\n", encoding="utf-8")
                shutil.copyfile(ROOT / rules, work / "Dockerfile.dockerignore")
                output = work / "export"
                command = ["docker", "build", "--network=none", "--pull=false", "--progress=plain",
                           "--file", str(dockerfile), "--output", "type=local,dest="+str(output), str(context)]
                with (report / (label+".log")).open("wb") as log:
                    result = subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, timeout=180)
                if result.returncode:
                    raise RuntimeError("Context export failed: "+label+"; inspect local log")
                exported = output / "context" / probe.relative_to(context)
                leaked = [name for name in PRIVATE if (exported / name).exists()]
                if leaked:
                    raise RuntimeError("Private canary entered context: "+label+" / "+", ".join(leaked))
                if label != "postgres" and not (exported / "public.txt").is_file():
                    raise RuntimeError("Public source unexpectedly excluded: "+label)
                if label == "postgres" and not (output / "context/supply-chain-lock.json").is_file():
                    raise RuntimeError("PostgreSQL public build input missing")
                results.append({"profile": label, "privateCanariesExcluded": len(PRIVATE), "publicInputsPresent": True})
        finally:
            # Only this newly created, fixed-name directory inside the workspace.
            if probe.resolve().is_relative_to(ROOT) and not probe.is_symlink():
                shutil.rmtree(probe)
    after = images()
    if after != before:
        raise RuntimeError("Image inventory changed during the audit; inspect before claiming identity preservation")
    result = {"result": "PASS", "profiles": results, "mvpImagesBuiltOrPulled": False,
              "dockerOperation": "FROM scratch / COPY file export only; network=none",
              "imageInventoryUnchanged": True, "canariesRemoved": True, "awsOperations": False}
    (report / "summary.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
