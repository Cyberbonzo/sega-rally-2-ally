"""Print the short upstream revision for the game's startup notification."""
import json
import re
import subprocess
import sys
from pathlib import Path


def main():
    manifest = Path(sys.argv[1])
    settings = manifest.parent / "game/save/settings.ini"
    if settings.exists():
        for line in settings.read_text().splitlines():
            if line.strip().startswith("["):
                break
            key, _, value = line.partition("=")
            if key.strip() == "check_updates" and value.strip() in ("0", "off", "false"):
                return
    installed = json.loads(manifest.read_text())["executable_commit"]
    if not re.fullmatch(r"[0-9a-f]{40}", installed):
        raise ValueError("Invalid installed revision")
    # A total time limit also covers DNS and TLS when the Ally is offline.
    result = subprocess.run(
        ["curl", "--fail", "--silent", "--show-error", "--max-time", "4",
         "-H", "Accept: application/vnd.github.sha",
         "https://api.github.com/repos/snicolast/SegaRally2Native/commits/main"],
        capture_output=True, text=True, check=True, timeout=5,
    )
    latest = result.stdout.strip()
    if not re.fullmatch(r"[0-9a-f]{40}", latest):
        raise ValueError("Unexpected GitHub response")
    if latest != installed:
        print(latest[:8])


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        print(f"Update check unavailable: {error}", file=sys.stderr)
