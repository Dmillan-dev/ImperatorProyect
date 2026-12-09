"""Check full Trivy inventories against the exact newly built Docker images."""
import json
from pathlib import Path
import sys


def check(report, image):
    metadata = report.get("Metadata", {})
    if metadata.get("ImageID") != image["Id"] or metadata.get("DiffIDs") != image["RootFS"]["Layers"]:
        raise ValueError("Scanner report does not identify the built image and layers")
    if report.get("SchemaVersion") != 2 or not isinstance(report.get("Results"), list) or not any(r.get("Class") == "os-pkgs" for r in report["Results"]):
        raise ValueError("Complete scanner results are required")
    vulnerabilities = [v for r in report["Results"] for v in r.get("Vulnerabilities", [])]
    secrets = sum(len(r.get("Secrets", [])) for r in report["Results"])
    fixable = sum(1 for v in vulnerabilities if v.get("Severity") in ("HIGH", "CRITICAL") and v.get("FixedVersion"))
    if fixable or secrets:
        raise ValueError("Publication blocked: fixable H/C or secrets detected; inspect private runner output")
    return {"imageId": image["Id"], "fixableHighCritical": fixable, "secrets": secrets,
            "residualHighCritical": sum(v.get("Severity") in ("HIGH", "CRITICAL") for v in vulnerabilities),
            "createdAt": report.get("CreatedAt"), "scanner": report.get("SchemaVersion")}


def main():
    directory = Path(sys.argv[1])
    summaries = {}
    for name in ("backend", "frontend", "migration", "database-admin"):
        report = json.loads((directory/(name+".json")).read_text())
        image = json.loads((directory/(name+"-image.json")).read_text())[0]
        summaries[name] = check(report, image)
    (directory/"gate.json").write_text(json.dumps({"technicalGate": "PASS", "images": summaries,
        "awsResidualRiskAccepted": False, "scope": "Exact build publication gate; not risk acceptance or runtime certification"}, indent=2)+"\n")


if __name__ == "__main__":
    main()
