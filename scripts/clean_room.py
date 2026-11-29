"""Copy public source only; run an offline fictional journey with a scrubbed environment."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    spec = importlib.util.spec_from_file_location("release", ROOT / "scripts/release.py")
    release = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(release)
    with tempfile.TemporaryDirectory(prefix="job-workflow-clean-") as name:
        base = Path(name)
        repo, workspace, home = base / "public", base / "private", base / "empty-home"
        home.mkdir()
        for n in release.public_files():
            dest = repo / n
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(release.raw_file(ROOT, n))
        # A synthetic canary outside all allowed scenario roots demonstrates denied reads.
        canary = base / "private-access-canary.txt"
        canary.write_text("FICTIONAL CANARY; no actual profile or history", encoding="utf-8")
        env = {k: os.environ[k] for k in ["SYSTEMROOT", "WINDIR"] if k in os.environ}
        env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / "codex"), TEMP=str(home), TMP=str(home), TMPDIR=str(home), PYTHONNOUSERSITE="1")
        result = subprocess.run([sys.executable, "-I", "-B", str(repo / "tests/scenario.py"), str(workspace), str(canary)], cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8")
        if result.returncode:
            print(result.stderr, file=sys.stderr)
            return result.returncode
        report = json.loads(result.stdout)
        report["public_files_copied"] = len(release.public_files())
        report["environment"] = "Temporary public copy, empty HOME/CODEX_HOME, no supplied account credentials"
        print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
