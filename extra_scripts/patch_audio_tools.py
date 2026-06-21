#!/usr/bin/env python3

Import("env")
from pathlib import Path

project_dir = Path(env["PROJECT_DIR"])
target_file = project_dir / ".pio" / "libdeps" / env["PIOENV"] / "audio-tools" / "src" / "AudioTools" / "Communication" / "HTTP" / "URLStream.h"

if target_file.exists():
    text = target_file.read_text(encoding="utf-8")

    patched = text.replace(
        "client_secure->setConnectionTimeout(client_timeout);",
        "client_secure->setTimeout(client_timeout);"
    ).replace(
        "client_insecure->setConnectionTimeout(client_timeout);",
        "client_insecure->setTimeout(client_timeout);"
    )

    if patched != text:
        target_file.write_text(patched, encoding="utf-8")
        print("Patched audio-tools URLStream.h timeout methods")
    else:
        print("audio-tools URLStream.h already patched")
else:
    print(f"audio-tools URLStream.h not found yet: {target_file}")