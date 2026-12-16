"""Generate the Total NES Disassembly guides and navigation from archive manifests."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "atlas/nes"


def profile(value):
    """Only publish short, single-line plain text from the batch agent."""
    result = {}
    for key, limit in (("title", 160), ("description", 650)):
        field = value.get(key) if isinstance(value, dict) else None
        if (not isinstance(field, str) or not 0 < len(field.strip()) <= limit
                or not field.isprintable() or re.search(r"[<>\[\]`|\\]", field)):
            raise ValueError(f"invalid NES game {key}")
        result[key] = field.strip()
    return result


def guide(directory, slug, game, *, standalone=False):
    title = game["title"]
    notes = ""
    if (directory / "commentary/uncertainties.md").is_file():
        notes = " See the [remaining uncertainties](commentary/uncertainties.md) for details."
    setup = "install and build ROMAtlas" if standalone else "[install and build ROMAtlas](../../../README.md#setup)"
    location = '"/path/to/this/archive"' if standalone else f"atlas/nes/{slug}"
    sentence_end = "" if title.endswith(("!", "?", ".")) else "."
    content = f"""# {title} (NES)

{game["description"]}

This directory contains the reverse-engineered metadata needed to reconstruct a complete, annotated 6502 assembly source code listing for {title}{sentence_end}

## Generating the source code

Supply your own iNES or NES 2.0 file for the same game revision. ROMAtlas accepts different headers when the remaining bytes and cartridge layout match. **This repository does not contain ROMs or extracted game assets.**

First, {setup}. Run this command from the repository root with a new output directory outside the repository.

```sh
python3 scripts/archive.py restore \\
  {location} \\
  --rom "/path/to/game.nes" \\
  --out /tmp/{slug}-restored
```

ROMAtlas verifies the archived source, then checks that the assembly reproduces your file byte for byte, including your header. The original file stays untouched. Maps and hardware notes describe the archived configuration.

- **`reading-after.asm`** is a single annotated listing for reading and searching.
- **`source/`** contains the buildable assembly source tree and reconstructed game assets.

## What's in this directory?

| File or directory | Contents |
|---|---|
| [maps/](maps/) | Memory maps identifying code and data in the ROM. |
| [editorial.json](editorial.json) | Symbol names, comments and other edits used to reconstruct the annotated source. |
| [analysis/](analysis/) | Gameplay research, investigation notes and reverse-engineering findings. |
| [commentary/](commentary/) | Review records, verification results and remaining questions. |
| [archive.json](archive.json) | ROM identity, review status and file checksums. |

Some routines and data structures may still be only partially understood.{notes}

"""
    if standalone:
        return content.rstrip() + "\n"
    return content + """## Total NES Disassembly

[Browse all NES games](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
"""


def write(path, content):
    if path.exists() and path.read_text() == content:
        return
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as stream:
        stream.write(content)
    temporary = Path(stream.name)
    temporary.chmod(0o644)
    temporary.replace(path)


def refresh(root=ROOT, *, regenerate=False):
    # Lock the directory itself so two runners never publish stale snapshots.
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        games = {}
        for path in sorted(root.glob("*/archive.json")):
            directory = path.parent
            slug = directory.name
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or path.resolve() != path.absolute():
                raise ValueError(f"invalid NES archive path {path}")
            manifest = json.loads(path.read_text())
            if manifest["platform"] != "nes" or manifest["name"] != slug:
                raise ValueError(f"unexpected NES archive path {path}")
            game = profile(manifest["game"])
            games[slug] = game
            if regenerate:
                readme = directory / "README.md"
                content = guide(directory, slug, game)
                write(readme, content)
                manifest["artifacts"]["README.md"] = hashlib.sha256(content.encode()).hexdigest()
                write(path, json.dumps(manifest, indent=2) + "\n")
        navigation(root, games)
    finally:
        os.close(fd)


def navigation(root, games):
    groups = {}

    def sort_key(slug):
        return re.sub(r"^(the|an|a) ", "", games[slug]["title"].casefold())

    for slug in sorted(games, key=sort_key):
        title = games[slug]["title"]
        letter = sort_key(slug)[0].upper()
        group = letter if letter.isalpha() else "0–9"
        groups.setdefault(group, []).append(f"- [{title}]({slug}/README.md)")
    sections = []
    for group, rows in groups.items():
        sections.append(f"## {group}\n\n" + "\n".join(rows))
    jumps = " · ".join(f"[{group}](#{group.lower().replace('–', '')})" for group in groups)
    write(root / "README.md", f"""# Total NES Disassembly

ROMAtlas aims to reverse engineer every Nintendo Entertainment System game released in the United States. Games which have an existing disassembly elsewhere on the internet are skipped so as not to duplicate effort.

Use your own iNES or NES 2.0 image. The 16-byte header can differ as long as the game data after it and the cartridge layout match.

**{len(games)} games**

Each archive contains reverse-engineered metadata for generating a complete, annotated 6502 assembly listing. ROMAtlas verifies that the source rebuilds the original ROM byte for byte. Individual routines and data structures may still have open questions.

## Find a game

1. [Install and build ROMAtlas](../../README.md#setup). Supply your own ROM image. This repository contains no ROMs.
2. Select a title for its restore command.
3. Run the guide’s command from the repository root. Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

Titles are sorted without leading articles.

{jumps}

""" + "\n\n".join(sections) + "\n\n[Browse all platforms](../README.md) · [ROMAtlas home](../../README.md)\n")


if __name__ == "__main__":
    refresh(regenerate=True)
