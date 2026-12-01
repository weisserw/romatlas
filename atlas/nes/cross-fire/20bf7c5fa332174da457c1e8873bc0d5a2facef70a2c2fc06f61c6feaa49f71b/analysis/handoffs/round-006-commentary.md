# Round 6 commentary + final editorial acceptance handoff

Status: **complete**. Current-source readability is complete on checkpoint pass-006 and the final editorial audit
PASSES. Classification is reported separately (below).

## Scope and checkpoint
- Input: pass-006 (maps/current.json == analysis/state.json, sha256 9b15f027...29ca). It differed from the frozen
  round-5 commentary baseline (pass-005, 5a370167...63b9) only at physical 20094 (PRG bank 2, CPU $8E6E): now a 1-byte
  Data region, provenance Manual, no label (user-authorized fallback, not evidence-backed).
- The entire round-5 commentary was preserved by moving it intact to `analysis/round-5/commentary/` (46 files,
  sha256-checked after the move; destination was absent beforehand). `commentary.py prepare` then built a fresh,
  byte-identical baseline (1349-entry scaffold; region-1709 replaces unknown-004e7e).
- Names/comments carried by physical range via commentary/annotations (copied from round 5); the rebuilt source differs
  from round 5 only at $8E6E. Review credit carried by identical (offset, length, kind) from the round-5 review.json:
  1186 round 1, 59 round 2, 98 round 3, 5 round 4; the $8E6E entry (kind changed) re-reviewed as round 6.
  1349/1349 entries reviewed, 855 routine units (1334 units incl. code-fragment units).

## What changed
- Bank 2 $8E6E source note (commentary/annotations/b02.txt): generic data byte of unknown meaning; Data only by the
  Manual user-authorized fallback, not an observed or statically proven role; the byte ($60) decodes as RTS after
  SpawnForNewColumns' RTS; no reference, fetch or consumer; other RTS-RTS pairs are branch targets, this one is not
  (L-RD4-001 rejected in round 5); code vs data remains evidentially unresolved. Emitted as `.incbin` data, no label.
- commentary/tools/review.py: carries credit from the round-5 review; preserves editorial_audit.
- commentary/uncertainties.md: L-R2-001 closed by manual fallback, still evidentially unresolved (Round 6 section).
- commentary/progress.md, commentary/RESUME.md updated; review.json editorial_audit = reviewed with notes.

## Final acceptance checks
Valid reviews reused; no whole-source reread. Mechanical scans of source/game.asm: no address-only `region_` labels,
no raw-address jsr/jmp/branch operands, no TODO/FIXME, no duplicate labels, no two RAM symbols on one address, one
deliberate raw RAM operand ($D0, role unknown, documented). Stale "unknown byte / only unclassified byte" wording removed
from source, annotations and commentary docs.

## Verification and audit
- `commentary.py audit`: **PASS** — ok, byte_identical=true, reviewed_regions 1349, reviewed_units 1334,
  editorial_audit=true. Output: commentary/audit.json (also refreshed commentary/verification.json and
  commentary/reading-after.asm).
- Source sha256 (commentary/source/game.asm): 21e917fb475da759fe4c09c947b42a8bc334366694f072e928d49291bd5007c1.
- input/game.nes, maps/, analysis/state.json and the toolkit were not modified.

## Classification (separate from readability)
Map coverage 262160/262160 bytes (0 unknown): 262159 evidence-backed, 1 byte (physical 20094) Manual generic-Data
fallback, reported separately and not claimed as evidence.

## Unresolved meanings (commentary/uncertainties.md)
$8E6E code-vs-data (L-R2-001, closed by fallback only); inferred game meaning of boss movement scripts; unused
StateTable entry-17 words; SndCmd_Halt purpose; static-only routines without callers (L-C2-001); RAM $D0;
PaletteFlashTables+48; small generic data owners; natural reachability of the brake/round-3 end (L-R2-002) and of the
artificial-state Observed regions.

## Remaining gaps
None in current-source readability or editorial acceptance. Toolkit: no new issues.
