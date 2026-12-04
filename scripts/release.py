"""Audit and package only explicitly allow-listed public files. Never publish."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.0.0-rc.6"
GENERATED = ["package_manifest.json", "SHA256SUMS"]


def public_files(root=ROOT):
    names = json.loads((root / "release_files.json").read_text(encoding="utf-8"))
    if not isinstance(names, list) or not names or any(not isinstance(x, str) for x in names) or len(set(names)) != len(names):
        raise ValueError("Invalid public-file allow-list")
    for name in names:
        path = PurePosixPath(name)
        if not re.fullmatch(r"[A-Za-z0-9._/-]+", name) or path.is_absolute() or "\\" in name or ":" in name or any(x in {"..", ".", ""} for x in name.split("/")) or path.parts[0] in {".git", ".codex", ".env", "profile", "applications", "tracker", "browser", "credentials"}:
            raise ValueError("Unsafe public path: " + name)
    return sorted(names)


def ignore_text(root=ROOT):
    names = public_files(root) + GENERATED
    dirs = set()
    for name in names:
        for parent in PurePosixPath(name).parents:
            if str(parent) != ".":
                dirs.add(parent.as_posix())
    return "# Generated from release_files.json. Deny by default; review additions explicitly.\n*\n" + "".join("!/" + d + "/\n" for d in sorted(dirs)) + "".join("!/" + n + "\n" for n in sorted(names))


def raw_file(root, name):
    p = root
    for part in PurePosixPath(name).parts:
        p /= part
        if p.is_symlink() or (p.exists() and getattr(p.lstat(), "st_file_attributes", 0) & 0x400):
            raise ValueError("Public files must not traverse links/reparse points: " + name)
    if not p.is_file():
        raise ValueError("Missing public file: " + name)
    raw = p.read_bytes()
    if b"\x00" in raw or len(raw) > 1024 * 1024:
        raise ValueError("Unexpected binary or oversized public file: " + name)
    return raw


def content_findings(name, raw):
    text = raw.decode("utf-8")
    findings = []
    patterns = {
        "private key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "provider token": r"\b(?:ghp_|github_pat_|sk-)[A-Za-z0-9_\-]{20,}",
        "Google credential": r"\bAIza[0-9A-Za-z_\-]{30,}",
        "mailbox export": r"(?im)^Delivered-To:\s*\S+@",
        "browser cookie dump": r'"(?:encrypted_value|host_key)"\s*:',
        "private local path": r"(?i)(?:C:[\\]Users[\\](?!YourName\b)[^\s\\]+[\\]|[/]Users[/](?!yourname\b)[^/\s]+[/])",
    }
    for label, pattern in patterns.items():
        if re.search(pattern, text):
            findings.append(name + ": " + label)
    for email in re.findall(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        domain = email.rsplit("@", 1)[1].lower()
        if not (domain.endswith(".test") or domain.endswith(".invalid") or domain in {"example.com", "example.org", "example.net"}):
            findings.append(name + ": non-synthetic email address")
    return sorted(set(findings))


def audit(root=ROOT):
    root = Path(root).resolve()
    names = public_files(root)
    findings = []
    for name in names:
        findings.extend(content_findings(name, raw_file(root, name)))
    if (root / ".gitignore").read_text(encoding="utf-8") != ignore_text(root):
        findings.append(".gitignore is not the generated deny-by-default allow-list")
    # Only inspect an exact local repository, never search a containing home repo.
    if (root / ".git").exists():
        # Git matches safe.directory using forward slashes, including on Windows.
        git = ["git", "-c", "safe.directory=" + root.as_posix(), "-C", str(root)]
        result = subprocess.run(git + ["ls-files", "-z"], capture_output=True, check=True)
        tracked = set(result.stdout.decode("utf-8").split("\x00")) - {""}
        findings.extend("Unexpected tracked file: " + n for n in sorted(tracked - set(names) - set(GENERATED)))
        # A clean working file can still hide a previously staged private version.
        for n in sorted(tracked & (set(names) | set(GENERATED))):
            staged = subprocess.run(git + ["show", ":" + n], capture_output=True, check=True)
            findings.extend(content_findings("staged " + n, staged.stdout))
    if findings:
        raise ValueError("\n".join(findings))
    return {"public_source_files": len(names), "findings": [], "limitations": "Heuristic content scan, not proof of anonymity or a signed release."}


def manifest(root=ROOT):
    return {"name": "job-search-workflow", "version": VERSION, "tracker_schema": "1.1", "status": "release-candidate-unpublished", "runtime": "Python 3.10+ standard library; no runtime package dependencies", "files": {n: hashlib.sha256(raw_file(root, n)).hexdigest() for n in public_files(root)}}


def verify(root=ROOT):
    audit(root)
    expected = manifest(root)
    actual = json.loads((root / GENERATED[0]).read_text(encoding="utf-8"))
    if expected != actual:
        raise ValueError("Manifest does not match current source files")
    entries = public_files(root) + [GENERATED[0]]
    sums = "".join(hashlib.sha256(raw_file(root, n)).hexdigest() + "  " + n + "\n" for n in sorted(entries))
    if (root / GENERATED[1]).read_text(encoding="utf-8") != sums:
        raise ValueError("SHA256SUMS does not match current files")
    return {"verified_files": len(entries), "version": VERSION}


def build(output, root=ROOT):
    root = Path(root).resolve()
    output = Path(output).expanduser().resolve()
    if output == root or root in output.parents:
        raise ValueError("Release output must be outside the source repository")
    audit(root)
    output.mkdir(parents=True, exist_ok=True)
    metadata = manifest(root)
    (root / GENERATED[0]).write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8", newline="\n")
    names = public_files(root) + [GENERATED[0]]
    (root / GENERATED[1]).write_text("".join(hashlib.sha256(raw_file(root, n)).hexdigest() + "  " + n + "\n" for n in sorted(names)), encoding="utf-8", newline="\n")
    verify(root)
    archive = output / ("job-search-workflow-" + VERSION + ".zip")
    if archive.exists():
        raise FileExistsError("Release archive already exists; use a fresh output directory")
    with ZipFile(archive, "x", ZIP_DEFLATED) as z:
        for n in sorted(names + [GENERATED[1]]):
            info = ZipInfo("job-search-workflow/" + n, (2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, raw_file(root, n))
    with ZipFile(archive) as z:
        if z.testzip() is not None or len(z.namelist()) != len(names) + 1:
            raise ValueError("Archive verification failed")
        for n in names:
            if z.read("job-search-workflow/" + n) != raw_file(root, n):
                raise ValueError("Archive content mismatch: " + n)
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(checksum + "  " + archive.name + "\n", encoding="utf-8", newline="\n")
    return {"archive": str(archive), "sha256": checksum, "files": len(names) + 1, "published": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["ignore", "audit", "build", "verify"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "ignore":
            (ROOT / ".gitignore").write_text(ignore_text(), encoding="utf-8", newline="\n")
            result = {"generated": ".gitignore"}
        elif args.command == "build":
            if args.output is None:
                raise ValueError("build requires --output")
            result = build(args.output)
        elif args.command == "verify":
            result = verify()
        else:
            result = audit()
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
