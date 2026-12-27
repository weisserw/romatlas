# Handoff: final editorial audit

Status: passed. The editorial audit is recorded in commentary/review.json, and `commentary.py audit` succeeds. The ROM classification stays incomplete by one byte (file 0x1C2E5), accepted as terminal.

## Scope
- Map: maps/pass-003.json = maps/current.json, SHA-256 e470f32128bd8c4185ea56a2b131d8fef9a77c493427784459aac84e9e13a65a. Map, state and ROM are unchanged.
- Source: commentary/source/game.asm, built from tools/commentary/. The builder reproduced the round 3 file exactly before any edit.

## Sample
- **Code:** all 640 code regions (12,132 instructions) were read once with their headers, notes and labels. The brief asked for at least 40. This was one reading pass without tracing; callers and consumers were followed where a statement depended on them.
- **Data, by eye:** about 55 tables compared with their headers and readers, and all 34 sound headers.
- **Data, by script (scratch/final-audit/data.py):** 13 packed screens, 128 metasprites, 122 room object lists, 11 street place lists, 6 searchlight paths, 3 searchlight sets, 25 body masks, 15 dissolve patterns, 5 enemy sets, 41 palettes, 15 fillers. No exception.
- **Whole file (mech.py, refs.py, chk.py in the same directory):** no address-like, duplicate or undefined names; no raw address operands; every region has a header or a series head; every code region is referenced or says it has no caller; all 2741 review records match the source line and header.

## Fixed
24 headers, 1 new note, 7 numeric operands, 61 RAM descriptions. No label changed.

**Wrong before:**

| Place | Was | Is |
| --- | --- | --- |
| 0:$826D | pause of about two seconds | three and a half seconds |
| 4:$84E2 | colours darken while the sniper is out of sight | in the last two visible steps |
| 4:$A775 | bullet mark shown for twelve frames | eleven frames |
| 6:$ACE9 | enemy forgotten after leaving or dying | also after turning back |
| ChEnvelopeRate | frames per envelope step | one less than that |

**Missing before:**
- 5:$9262: the three "no rescuer" tests compare A although the stage is in Y. Harmless, because 7:$DBE1 tests again. This is the most useful find for a port. It rests on reading only.
- 6:$AACB: falling and empty pictures cannot be hit.
- 4:$8D2C: a light at y $AC or more never exposes the sniper.
- 4:$873E: up together with the facing direction uses the doorway or wall instead of running.
- 5:$A6F8: the helicopter rope is let out to six tiles only; the full ten appear with the first man.
- 4:$8829: a return that is never reached.
- Eleven helpers and four tables are used only by routines without a caller; their headers now say so.
- 60 per-screen RAM names (searchlights, scope, silhouettes, demo) had no description.

The timing errors formed a pattern, so every comment with a time, count or distance in banks 5, 6 and 7 was listed and checked during the reading. No further error of that kind was found there.

## Records corrected
- commentary/uncertainties.md: the spare byte is 6:$AE16; both reviews of the unknown byte are linked; the kill rule and the 5:$9262 tests are stated.
- analysis/gameplay.md: a killed enemy is removed when his fall ends or when the player leaves the view; the shot limit includes the fatal shot; hits are counted in frames; there are 14, 18 and 16 searchlights by rank, so the number does not rise with every rank as the manual suggests.
- analysis/investigation.md: current tables now show INV-02 as 568 bytes and INV-03 and INV-05 as resolved. The round sections are unchanged.
- analysis/leads.json: pass r1-a1 named maps/current.json as its checkpoint; it now names maps/pass-001-final.json, which has the recorded hash.
- analysis/toolkit-issues.md: only the summary line. analysis/scenarios.json needed no change. All evidence paths in both JSON files exist.

## Results
- audit: ok, byte identical, 2101 regions, 640 units, editorial_audit true (commentary/audit.json).
- verify: ok, byte identical (commentary/verification.json).
- game.asm: 4b40f1548b37d332b69c9d7e6f13d486790dd8337504940056fe57fe952ad8b8
- reading-after.asm: 31a0556d7600f9551b97a794e4860508c063c805a1c1ec56d8f79a314c23f8dc
- review.json: 4c1485f01ee9e3f4a09ed954164ef6a9449e097c291c7610ebb365346cc44851

## Limits
- No gameplay was run. Statements about visible effects rest on code, data and earlier evidence.
- Music tracks, room pictures and graphics tiles were checked for format and use, not for meaning.
- About 1,650 immediates stay numeric: mostly coordinates, sizes and counts, but also a few states without a constant, such as $C0 for a removed enemy and the facing bits. Comments explain these.
- Open meanings are listed in commentary/uncertainties.md.
- No claim is made about full hardware or game compatibility.

## Change after the audit (coordinator)
A dry run of the archive recipe showed that scripts/archive.py rejects quoted ROM text. The 12 text regions of bank 2 are now written as hexadecimal bytes (menu names keep the text as a comment), and the ReportText_0 header summarises the four report texts. tools/commentary/build.py makes this permanent. No name, code or byte changed. The recipe then built, and rendering it gave the exact source back. The archive itself was not run.

Audit and verify were repeated and pass, byte identical. These hashes replace the ones above:
- game.asm: 7aea04869421d17f85824eb84c803b5ea5bd15a9f036f9a88474094217b2ace9
- reading-after.asm: 4c28fdc139650c1acbf643911c00710e20255529b7e38b14a5242366afc4b38b
- review.json: 852888a08b4e4567615ccc25875b67c4701803d19babca1a097ec8387ca8346a
