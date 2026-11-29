"""Package the original template files from the handoff ZIP."""
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent
DEST = HERE.parent / "dist" / "media"
CATALOG = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
HANDOFF = "agent-video-templates-handoff/"


def collect(source, template_id):
    prefix = f"{HANDOFF}templates/{template_id}/"
    files = {name[len(prefix):]: source.read(name) for name in source.namelist()
             if name.startswith(prefix) and not name.endswith("/")}

    media_prefix = f"{HANDOFF}media/templates/{template_id}/"
    for name in source.namelist():
        if name.startswith(media_prefix) and not name.endswith("/"):
            filename = name[len(media_prefix):]
            if template_id == "talk-layout" and filename.startswith("out-"):
                filename = "out/" + filename[len("out-"):]
            files["examples/" + filename] = source.read(name)

    if template_id not in {"color-reboot", "zone-light"}:
        files["music/synth.m4a"] = source.read(f"{HANDOFF}media/music/synth.m4a")
    if template_id == "talk-layout":
        files["examples/assets/原片.mp4"] = source.read(f"{HANDOFF}media/templates/color-reboot/sample.mp4")
        files["examples/assets/成片.mp4"] = source.read(f"{HANDOFF}media/templates/color-reboot/after.mp4")
    return files


def write_bundle(archive, prefix, files):
    for name, contents in files.items():
        archive.writestr(f"{prefix}/{name}", contents)


def main(handoff):
    packs = DEST / "packs"
    packs.mkdir(parents=True, exist_ok=True)
    with ZipFile(handoff) as source, ZipFile(DEST / "clipcraft-mcp.zip", "w", ZIP_DEFLATED) as mcp:
        for name in ("server.py", "catalog.json", "README.md"):
            mcp.write(HERE / name, f"clipcraft-mcp/{name}")
        for template_id in CATALOG:
            files = collect(source, template_id)
            if template_id != "time-tunnel":  # The site already has the existing full tunnel ZIP.
                with ZipFile(packs / f"{template_id}.zip", "w", ZIP_DEFLATED) as archive:
                    write_bundle(archive, template_id, files)
            # The combined bundle is for your own video. Individual packs also include examples.
            runtime = {name: data for name, data in files.items() if not name.endswith(".mp4")}
            write_bundle(mcp, f"clipcraft-mcp/templates/{template_id}", runtime)


if __name__ == "__main__":
    main(sys.argv[1])
