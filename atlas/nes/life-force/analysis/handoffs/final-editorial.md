# Handoff: final editorial acceptance

**State.** The commentary is accepted on the pass-002 baseline. The ROM is still incomplete by two bytes: file 82480 (5:8220) and file 126845 (7:EF6D). They stay unknown and are explained at `LoneRts5` and `LoneRts7`.

**Done**
- All banks, ram.inc, constants.inc and game.asm read against the code (bulk data only by heading and first rows).
- About 107 findings corrected through about 150 changed note entries. Kinds and examples: commentary/editorial-audit.md.
- All corrections of round-2-redirect.md checked and applied.
- uncertainties.md: six probable slips of the original code added, one wrong entry removed (6:A477, the dragon's tail picture is used).

**Checks**
- `commentary.py verify`: byte_identical true. `read`: reading-after.asm refreshed.
- `commentary.py audit`: ok, 1283 regions, 1412 units, editorial_audit true (commentary/audit.json). This command does not look at unknown bytes.
- ROM, maps/current.json, analysis/state.json and commentary/before have the same hashes as at the start. The toolkit was not touched.

**For anyone who edits later**
- Edit commentary/notes, then run `render.py build`, `fill_review.py --accept` after reading the changed units, and the toolkit commands again.
- A comment that begins with `|` in the notes loses that character, because `|` marks a verbatim line.

**Open.** No ready leads. One reader checked the text; some wrong details may remain. No new toolkit issues.
