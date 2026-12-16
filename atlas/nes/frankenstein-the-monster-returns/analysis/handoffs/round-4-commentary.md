# Round 4 commentary handoff: COMPLETE (current-source readability)

- Input: checkpoint round3-disasm, 262,160 / 262,160 bytes classified, 0 unknown. Classification,
  maps/, input/ and the toolkit were not changed.
- Output: commentary/source/ and the reading copy commentary/reading-after.asm.
- Verification: `commentary.py verify` ok, byte_identical true. Copy:
  analysis/round4-commentary-verification.json. `commentary.py read` ok.
- review.json: 2205/2205 regions reviewed, 2,063 units. editorial_audit is pending; the coordinator
  runs it.
- Old and new text of each edit: commentary/annotations/round4-changes.json (328 entries).

## What was done
- RD3-L01: all 27 entries applied and the lead set to verified. Bytes, tables, RAM accesses and code
  were checked first; no statement was found wrong.
- RAM symbols: access lists made for all 287. 63 entries changed. Renamed: Var20 to ItemSelfSlot,
  PlayerHeadBump to PlayerLandingDelay (it delays the landing probes; it is not a ceiling bump).
- Constants: mode, fade and palette values agree with their tables and users. Two MMC1 mirroring
  names added.
- Long code runs: 151 block comments. Runs of more than 40 instructions without a comment fell from
  100 to 21. The rest are compare chains or already have inline notes.
- The 235 data regions without text: 126 are far-call words explained on their own line, 109 were
  dispatch tables, which now have a selector line and entry numbers. The iNES header, not in that
  count, got a line too.
- Inline notes: all read next to their instruction, 39 changed.

## Correction to earlier rounds
PlaySound returns with Y + 1. Two calls in a row therefore start two consecutive sounds, not the same
one twice. 33 docs said "twice", "double" or "three times" ($5B, $57, $70, $72, $74 and others) and
were corrected. PlayEffect5BTwice is now PlayEffect5B5C, PlayEffect57Thrice is PlayEffect57To59.

## Not checked, or checked only in part
- The busiest RAM symbols (NmiMode, PlayerX, Obj* fields, Temp00-Temp16, OamBuffer) were compared with
  a writer and reader summary, partly cut off, not with every access.
- Taken over from the redirect phase without a new check: appearance statements, the runtime
  KeyItemFlag result, and the claims that some types or screens have no creator or caller.
- Code docs outside the edited places were not read again in full this round.
- Nothing was run in the emulator.

## Open
See commentary/uncertainties.md. No address range is left to do.
