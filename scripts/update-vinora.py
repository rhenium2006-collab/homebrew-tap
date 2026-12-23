"""Update the local Vinora cask from a stable GitHub release."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile
from urllib.request import urlopen

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("tag", help="Published stable tag, e.g. v1.0.0")
tag = parser.parse_args().tag
if not re.fullmatch(r"v\d+\.\d+\.\d+", tag, re.ASCII):
    parser.error("Expected a stable release tag such as v1.0.0")

repo = "rhenium2006-collab/Vinora"
version = tag[1:]
name = f"Vinora-{version}-arm64.dmg"
url = f"https://github.com/{repo}/releases/download/{tag}/{name}"
try:
    with urlopen(f"https://api.github.com/repos/{repo}/releases/tags/{tag}", timeout=30) as response:
        release = json.load(response)
    if release.get("draft") or release.get("prerelease") or release.get("tag_name") != tag:
        parser.error("Expected a published stable release matching the tag")
    matches = [a for a in release["assets"] if a.get("name") == name
               and a.get("browser_download_url") == url and a.get("state") == "uploaded"]
    if len(matches) != 1 or not matches[0].get("size"):
        parser.error(f"Missing or ambiguous asset: {name}")
    asset = matches[0]
    digest = asset.get("digest")
    if not digest:
        checksum = hashlib.sha256()
        size = 0
        with urlopen(url, timeout=90) as response:
            while chunk := response.read(1024 * 1024):
                checksum.update(chunk)
                size += len(chunk)
        if size != asset["size"]:
            parser.error("Incomplete DMG download")
        digest = "sha256:" + checksum.hexdigest()
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        parser.error("Invalid SHA-256 digest")
except (OSError, ValueError, KeyError) as exc:
    parser.error(f"Cannot read release metadata or DMG: {exc}")

path = Path(__file__).resolve().parents[1] / "Casks" / "vinora.rb"
original = path.read_text(encoding="utf-8")
updated = original
for key, value in (("version", version), ("sha256", digest[7:])):
    updated, count = re.subn(rf'^  {key} "[^"]+"$', f'  {key} "{value}"', updated, flags=re.M)
    if count != 1:
        parser.error(f"Expected one {key} field")
if f'  url "{url}"' not in updated.replace("#{version}", version):
    parser.error("Cask URL does not match the published DMG")
if version != "1.0.0":
    updated = re.sub(r"\n  caveats <<~EOS\n    Vinora 1\.0\.0 .*?\n  EOS\n", "", updated, flags=re.S)
if updated != original:
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as tmp:
        tmp.write(updated)
    candidate = Path(tmp.name)
    candidate.chmod(path.stat().st_mode & 0o777)
    candidate.replace(path)
    print(f"Updated Vinora to {tag}. Review with git diff.")
else:
    print("Cask already matches this release.")
