"""Install the UIX (UI eXtension) custom integration into /config/custom_components.

Runs from the demo compose entrypoint before Home Assistant starts.
Downloads the pinned UIX release and extracts only the prebuilt
``custom_components/uix`` folder. Idempotent: skips the download when the
installed version already matches.
"""

import json
import os
import shutil
import sys
import urllib.request
import zipfile

VERSION = "9.2.1"
ZIP_URL = f"https://github.com/Lint-Free-Technology/uix/archive/refs/tags/v{VERSION}.zip"
ZIP_PATH = "/tmp/uix.zip"
TARGET_DIR = "/config/custom_components/uix"


def already_installed() -> bool:
    manifest = os.path.join(TARGET_DIR, "manifest.json")
    if not os.path.isfile(manifest):
        return False
    try:
        with open(manifest, encoding="utf-8") as f:
            return json.load(f).get("version") == VERSION
    except (OSError, ValueError):
        return False


def main() -> None:
    if already_installed():
        print(f"UIX {VERSION} already installed, skipping download")
        return

    print(f"Downloading UIX {VERSION}...")
    urllib.request.urlretrieve(ZIP_URL, ZIP_PATH)

    prefix = f"uix-{VERSION}/custom_components/uix/"
    os.makedirs(TARGET_DIR, exist_ok=True)
    with zipfile.ZipFile(ZIP_PATH) as archive:
        for info in archive.infolist():
            if info.is_dir() or not info.filename.startswith(prefix):
                continue
            dest = os.path.join(TARGET_DIR, info.filename[len(prefix):])
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with archive.open(info) as src, open(dest, "wb") as dst:
                shutil.copyfileobj(src, dst)

    os.remove(ZIP_PATH)
    print(f"UIX {VERSION} installed to {TARGET_DIR}")


if __name__ == "__main__":
    sys.exit(main())