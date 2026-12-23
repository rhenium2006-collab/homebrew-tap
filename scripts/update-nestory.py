"""Update the local Nestory cask from a published GitHub release."""
import argparse
import json
from pathlib import Path
import re
from urllib.request import urlopen
from urllib.error import URLError

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("tag", help="Release tag, e.g. v0.2.0-beta.2")
tag = parser.parse_args().tag
if not re.fullmatch(r"v[0-9]+(?:\.[0-9]+){2}(?:-[A-Za-z0-9.-]+)?", tag):
    parser.error("Expected a release tag such as v0.2.0-beta.2")

repo = "rhenium2006-collab/Nestory"
asset_url = f"https://github.com/{repo}/releases/download/{tag}/Nestory-arm64.dmg"
try:
    with urlopen(f"https://api.github.com/repos/{repo}/releases/tags/{tag}", timeout=30) as response:
        release = json.load(response)
except (URLError, TimeoutError, ValueError) as exc:
    parser.error(f"Cannot read the release: {exc}")

if release.get("draft") or release.get("tag_name") != tag:
    parser.error("Expected a published release matching the requested tag")
asset = next((a for a in release["assets"] if a["browser_download_url"] == asset_url), None)
if not asset or asset.get("state") != "uploaded":
    parser.error(f"Missing release asset: {asset_url}")
digest = asset.get("digest") or ""
if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
    parser.error("GitHub did not provide a valid SHA-256 digest")

path = Path(__file__).resolve().parents[1] / "Casks" / "nestory.rb"
original = path.read_text(encoding="utf-8")
updated = original
for key, value in (("version", tag[1:]), ("sha256", digest[7:])):
    updated, count = re.subn(rf'^  {key} "[^"]+"$', f'  {key} "{value}"', updated, flags=re.M)
    if count != 1:
        parser.error(f"Expected exactly one {key} field")
if updated != original:
    path.write_text(updated, encoding="utf-8")
    print(f"Updated Nestory to {tag}. Review with git diff.")
else:
    print("Cask already matches this release.")
