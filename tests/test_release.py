import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("release", ROOT / "scripts/release.py")
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "public"
        self.root.mkdir()
        for n in r.public_files(ROOT):
            dest = self.root / n
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / n, dest)

    def test_public_source_audit(self):
        self.assertEqual(r.audit(self.root)["findings"], [])

    def test_no_real_email_or_secret(self):
        self.assertTrue(r.content_findings("example", b"Contact: person@" + b"real-company.tld"))
        self.assertTrue(r.content_findings("example", ("ghp_" + "A" * 36).encode()))
        self.assertFalse(r.content_findings("example", b"Contact: alex@example.test"))
        private_path = "C:" + "\\Users\\RealCandidate\\Documents\\CV.pdf"
        self.assertTrue(r.content_findings("example", private_path.encode()))

    def test_private_files_excluded_from_archive(self):
        private = self.root / "tracker/private.json"
        private.parent.mkdir()
        private.write_text('{"private":true}', encoding="utf-8")
        result = r.build(Path(self.temp.name) / "release", self.root)
        with ZipFile(result["archive"]) as z:
            self.assertNotIn("job-search-workflow/tracker/private.json", z.namelist())
        r.verify(self.root)

    def test_archive_build_is_reproducible(self):
        a = r.build(Path(self.temp.name) / "release-a", self.root)
        b = r.build(Path(self.temp.name) / "release-b", self.root)
        self.assertEqual(a["sha256"], b["sha256"])

    def test_manifest_detects_modified_source(self):
        r.build(Path(self.temp.name) / "release", self.root)
        with (self.root / "README.md").open("a", encoding="utf-8") as f:
            f.write("\nSynthetic change\n")
        with self.assertRaisesRegex(ValueError, "Manifest"):
            r.verify(self.root)

    def test_sensitive_allowed_content_blocks_build(self):
        with (self.root / "README.md").open("a", encoding="utf-8") as f:
            f.write("\nContact: person@" + "real-company.tld\n")
        with self.assertRaises(ValueError):
            r.build(Path(self.temp.name) / "release", self.root)

    def test_bad_allowlist_path_rejected(self):
        (self.root / "release_files.json").write_text('["../private.json"]', encoding="utf-8")
        with self.assertRaises(ValueError):
            r.public_files(self.root)

    def test_ignore_rules_cover_private_paths(self):
        if not shutil.which("git"):
            self.skipTest("Git unavailable")
        subprocess.run(["git", "init", str(self.root)], check=True, capture_output=True)
        paths = ["profile/cv.pdf", "applications/current/cv.md", "tracker/tracker.json", ".env", "credentials.json", "emails/mail.eml", "browser/Default/Cookies", ".codex/auth.json", "scripts/new-unreviewed.py", "tests/fixtures/real_cv.json"]
        result = subprocess.run(["git", "-c", "safe.directory=" + str(self.root), "-C", str(self.root), "check-ignore", "-z", "--stdin"], input=("\x00".join(paths) + "\x00").encode(), capture_output=True, check=True)
        self.assertEqual(set(paths), set(result.stdout.decode().strip("\x00").split("\x00")))
        public = subprocess.run(["git", "-c", "safe.directory=" + str(self.root), "-C", str(self.root), "check-ignore", "README.md"], capture_output=True)
        self.assertEqual(public.returncode, 1)

    def test_forced_private_tracked_file_is_detected(self):
        if not shutil.which("git"):
            self.skipTest("Git unavailable")
        subprocess.run(["git", "init", str(self.root)], check=True, capture_output=True)
        private = self.root / "candidate.json"
        private.write_text("{}", encoding="utf-8")
        subprocess.run(["git", "-c", "safe.directory=" + str(self.root), "-C", str(self.root), "add", "-f", "candidate.json"], check=True, capture_output=True)
        with self.assertRaisesRegex(ValueError, "Unexpected tracked"):
            r.audit(self.root)

    def test_private_staged_version_of_allowed_file_is_detected(self):
        if not shutil.which("git"):
            self.skipTest("Git unavailable")
        subprocess.run(["git", "init", str(self.root)], check=True, capture_output=True)
        readme = self.root / "README.md"
        clean = readme.read_bytes()
        readme.write_bytes(clean + b"\nContact: person@" + b"real-company.tld\n")
        subprocess.run(["git", "-c", "safe.directory=" + str(self.root), "-C", str(self.root), "add", "README.md"], check=True, capture_output=True)
        readme.write_bytes(clean)
        with self.assertRaisesRegex(ValueError, "staged README.md"):
            r.audit(self.root)

    def test_allowlisted_symlink_is_rejected(self):
        p = self.root / "README.md"
        p.unlink()
        try:
            p.symlink_to(ROOT / "README.md")
        except OSError:
            self.skipTest("Symlink creation requires host permissions")
        with self.assertRaises(ValueError):
            r.audit(self.root)


if __name__ == "__main__":
    unittest.main()
