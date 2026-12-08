"""Exercise the public-file boundary in Git itself, isolated from local excludes."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class PublicationIgnoreTest(unittest.TestCase):
    def setUp(self):
        (ROOT / "build").mkdir(exist_ok=True)
        self.directory = tempfile.TemporaryDirectory(dir=ROOT / "build")
        self.addCleanup(self.directory.cleanup)
        self.repo = Path(self.directory.name)
        subprocess.run(["git", "init", "--quiet", str(self.repo)], check=True)
        shutil.copyfile(ROOT / ".gitignore", self.repo / ".gitignore")

    def ignored(self, paths):
        result = subprocess.run(
            ["git", "-c", "core.excludesFile=", "check-ignore", "--no-index", "--stdin", "-z"],
            input="\0".join(paths) + "\0", cwd=self.repo, capture_output=True, text=True,
        )
        self.assertIn(result.returncode, [0, 1], result.stderr)
        return {p for p in result.stdout.split("\0") if p}

    def test_private_runtime_and_infrastructure_material_stays_untracked(self):
        private = [
            ".env", "frontend/.env.local", "frontend/runtime.env", ".npmrc",
            ".aws/credentials", "infra/docker/secrets/postgres-owner-password",
            "backend-java/postgres-app-password", "build/run/private/fixture.key",
            "infra/aws/terraform/pilot/private.auto.tfvars.json",
            "infra/aws/terraform/pilot/terraform.tfstate.backup",
            "infra/aws/terraform/pilot/release.tfplan.json", "infra/aws/tfplan.json",
            "backups/customer.sql", "database/local.dump", "database/local.sql.gz",
            "output/tfg/raw/session.json", "output/pdf/private.pdf",
            "docs/rnd/logs/private-session.json",
        ]
        self.assertEqual(set(private), self.ignored(private))

    def test_public_sources_and_safe_examples_remain_visible(self):
        public = [
            ".env.example", "frontend/.env.example", "infra/aws/terraform/pilot/pilot.tfvars.example",
            "database/migrations/V1__functional_mvp.sql", "frontend/package-lock.json",
            "backend-java/domain/Decision.java", ".github/workflows/security.yml",
            "infra/docker/secrets/README.md", "docs/operations/r20-decision.json",
            "docs/tfg/evidence/2026-12-08-local-certification/rehearsal.json",
            "docs/rnd/logs/README.md",
        ]
        self.assertEqual(set(), self.ignored(public))


if __name__ == "__main__":
    unittest.main()
