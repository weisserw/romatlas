# Disassembly progress

## Coordinator ledger
| Round | Phase | Input checkpoint | Output checkpoint | Outcome |
|---|---|---|---|---|
| 1 | disassembly | none (fresh workspace) | pass-001 | incomplete: 1 byte unknown; 2026-12-28 |
| 1 | commentary | pass-001 | commentary/source (verified; map unchanged) | complete current-source readability, 891/891 regions; leads L-002..L-006; handoffs/round-01-commentary.md |
| 1 | redirect (part a) | pass-001 + round-01 commentary | no map change; proposals L-002, L-004, L-007 | handoffs/round-01-redirect.md. Coordinator inspected redirect/round-01/review.md: reasoning sound on its premises, but its named reopening evidence (sibling build) exists locally |
| 1 | redirect (part b) | part a + sibling comparison | redirect/round-01b/map-proposals.json (33 edits) | complete; both $60 bytes judged unknown; coordinator inspected and accepts the review; handoffs/round-01b-redirect.md |
| 2 | disassembly | pass-001 + round-01b proposals | pass-003 (verified byte-identical) | 65550/65552 classified; files 12787 and 25491 unknown; 44 regions changed; handoffs/round-02-disassembly.md |
| 2 | commentary | pass-003 | commentary/source (verified byte-identical) | complete, 891/891 regions; handoffs/round-02-commentary.md |
| 2 | redirect | pass-003 + round-02 commentary | not launched | see the terminal decision below |
| 3 | disassembly | pass-003 + user-authorized fallback | pass-004 (verified byte-identical) | files 12787 and 25491 marked generic Data, Manual; L-009 applied; 0 unknown; handoffs/round-03-disassembly.md |
| 3 | commentary and final audit | pass-004 | commentary/source (verified byte-identical) | strict audit passed, 891/891 regions, 533/533 units; three comments corrected; handoffs/round-03-commentary.md |
| 3 | redirect | pass-004 + round-03 commentary | not launched | no unknown bytes, no ready lead; the user ruled out more open-ended research on the two bytes |

### Final handoff: every byte classified, two by authorized fallback (2026-12-28)
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
- Evidence-backed: 65550 bytes. Authorized fallback, not proven: 2 bytes.
- Fallback bytes: file 12787 (CPU $B1E3) and file 25491 (CPU $E383), one $60 byte each. Each could be a stray RTS or a dead constant. No reference was found, and code or data is still undecided.
- Authorization: the user allowed a batch exception to structural proof for these two bytes only. They are generic Data, Manual provenance, confidence 0, meaning unknown.
- The coordinator checked that the unknown complement was exactly these two bytes before the change and is empty after it, that pass-004 differs from pass-003 only in the three intended regions, and that the ROM hash is unchanged.
- Evidence for the open question stays in redirect/round-01/review.md and redirect/round-01b/review.md. Source, a listing, or a build that uses either byte would reopen it.
- Final checkpoint: maps/pass-004.json, generated/pass-004. Commentary: commentary/source, commentary/reading-after.asm, commentary/audit.json. Leads: leads.json.
- Limit of the final review: it checked the changed places and a sample. The sample turned up three inexact comments, now fixed, so a few similar ones may remain elsewhere.
- Archive selection: ../archive-options.json. Nothing was archived or published.

### Earlier terminal decision, superseded by the fallback above: justified incomplete (2026-12-28)
ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown). The percentage is rounded; the ROM is NOT complete.
- Unknown: file 12787 (CPU $B1E3) and file 25491 (CPU $E383), one $60 byte each. Code versus data is undecided.
- The coordinator inspected redirect/round-01/review.md and redirect/round-01b/review.md. The first was sent back because a sibling build was available locally. The second tested it: no reference to either byte appears in the relocation differences, and dead code and dead data both persist there. A same-position $60 in a related game is proven data, so position plus value does not prove code.
- Premises have not changed since that review and no ready structural lead remains, so a round 2 redirect would only repeat it. Reopen with source, a listing, or a build that uses either byte.
- L-009 (map label AnimateLetterFromPole, called AnimateLetterToSlot in the source) is deferred: wording only, no classification effect, and the source already has the better name.
- Final checkpoint: maps/pass-003.json, generated/pass-003. Commentary: commentary/source, commentary/reading-after.asm. Leads: leads.json.
- Archive selection: ../archive-options.json. Nothing was archived or published.

Phase handoffs live in `analysis/handoffs/round-NN-<phase>.md`.

## Round 1 disassembly
ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

The rounded percentage is not completion: file offset 25491 remains unknown.

| Range (file) | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|
| Header 0-15 | 0 | 16 | 0 | 0 | 0 | 0 |
| PRG 0 | 3316 | 4658 | 0 | 0 | 218 | 0 |
| PRG 1 | 6366 | 1706 | 120 | 0 | 0 | 0 |
| PRG 2 | 2511 | 5614 | 67 | 0 | 0 | 0 |
| PRG 3 | 3905 | 2826 | 1280 | 0 | 180 | 1 |
| CHR 0-2 (8 KiB each) | 0 | 0 | 0 | 24576 | 0 | 0 |
| CHR 3 | 0 | 0 | 0 | 7152 | 1040 | 0 |

- 890 regions. Execution coverage (separate metric, sampled tracing): 5896 of 7993 decoded instructions.
- Verification: map valid; maps/pass-001.json generates generated/pass-001 and rebuilds byte-identically (analysis/pass-001-verification.json).
- Toolkit: TK-001 confirmed bug, TK-002 missing feature; no blockers. See analysis/toolkit-issues.md.
- Handoff: analysis/handoffs/round-01-disassembly.md

## Round 1 commentary
- Input: pass-001. All 891 regions and 534 units of the classified source are commented and reviewed; none are pending. No generated names are left.
- The byte at file offset 25491 is still unknown and is only described in the source. The map was not changed.
- Verification: the commented source rebuilds byte-identically (analysis/round-01-commentary-verification.json). commentary/reading-after.asm is current.
- Corrections to map names and to gameplay.md are recorded as leads L-002 to L-006. The final editorial audit has not been run.
- Handoff: analysis/handoffs/round-01-commentary.md

## Round 1 redirect
- Input: pass-001. Map, state and commentary source were not changed. Classification is still 65551 of 65552 bytes.
- $E383 cannot be classified on the evidence. $B1E3 has the same weakness and is proposed back to unknown, which would give 65550 bytes and two unknown ones (12787 and 25491).
- Ready for disassembly: L-007, L-002, L-004. Verified and closed: L-003, L-005, L-006. Blocked: L-001.
- Gameplay: full upper-case and lower-case rounds, every machine piece and character, and the ninth duck costume were seen. No ending screen exists in the code found.
- Handoff: analysis/handoffs/round-01-redirect.md

## Round 1 redirect, part b (sibling build)
- Input: pass-001, part a and the relinked build inside `Sesame Street 123 - ABC.nes`, read in place. Map, state, commentary and toolkit were not changed.
- $E383 and $B1E3 both persist in the sibling and have no reference in either build. Both are judged unknown. Accepting L-007 gives 65550 of 65552 bytes classified.
- $E110-$E111 is absent from the sibling and belongs to neither neighbor. It stays data; a label change is proposed.
- Ready for disassembly: L-007, L-004, L-002. Blocked: L-001.
- Handoff: analysis/handoffs/round-01b-redirect.md

## Round 2 disassembly
ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

The rounded percentage is not completion: file offsets 12787 ($B1E3) and 25491 ($E383) remain unknown.

| Range (file) | Code | Data | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|
| Header 0-15 | 0 | 16 | 0 | 0 | 0 | 0 |
| PRG 0 | 3316 | 4658 | 0 | 0 | 218 | 0 |
| PRG 1 | 6365 | 1706 | 120 | 0 | 0 | 1 |
| PRG 2 | 2511 | 5614 | 67 | 0 | 0 | 0 |
| PRG 3 | 3905 | 2826 | 1280 | 0 | 180 | 1 |
| CHR 0-2 (8 KiB each) | 0 | 0 | 0 | 24576 | 0 | 0 |
| CHR 3 | 0 | 0 | 0 | 7152 | 1040 | 0 |

- Input: pass-001 and the 33 proposals of redirect part b. All were checked against the code and applied; none was rejected. The evidence of region 502 was extended.
- The count is one byte lower than in pass-001 because $B1E3 went from code to unknown (L-007).
- Verification: map valid, rebuild byte-identical (analysis/pass-002-verification.json). Against pass-001 only the intended fields of 33 regions differ.
- Labels: 770, all unique and valid, none contains an address.
- Continuation (L-008, accepted by the coordinator): ten misleading names were checked against the code and corrected, giving **pass-003**, the current checkpoint. Eleven labels (one is a _Part label) and the evidence of region 499 changed; the byte counts did not. The map is valid, the rebuild is byte-identical (analysis/pass-003-verification.json), and nothing else differs from pass-002. Pass-002 is kept.
- Execution coverage (separate metric) is unchanged: 5896 of 7993 decoded instructions. No game run was made: every milestone in scenarios.json is visited except the ending, which was not found in the code, and running the game cannot decide the kind of the two unknown bytes.
- Toolkit: no new issue. Known: TK-001 (confirmed bug), TK-002 (missing feature), TK-003 (documentation mismatch); none blocks. See analysis/toolkit-issues.md.
- Handoff: analysis/handoffs/round-02-disassembly.md

## Round 2 commentary
- Input: pass-003. The baseline was prepared again; the round 1 commentary is preserved in analysis/round-2/commentary-round-1/ and was carried over by physical range.
- All 891 regions and 533 units are reviewed, none pending. 51 region records were revised: the two changed places of pass-003, the findings of the round 1 redirect, and eight comments that contradicted the code.
- File offsets 12787 and 25491 are still unknown and are only described. The map was not changed.
- Verification: byte-identical (analysis/round-02-commentary-verification.json). The reading copy is current. The final editorial audit has not been run.
- New lead: L-009 (one map name, optional).
- Handoff: analysis/handoffs/round-02-commentary.md

## Round 3 disassembly
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
Two of those bytes are the authorized fallback below, not proven.

| Count | Bytes |
|---|---|
| Evidence-backed | 65550 |
| Authorized fallback, not proven | 2 |
| Unknown | 0 |
| Total | 65552 |

| Range (file) | Code | Data, evidence-backed | Data, fallback | Text | Image | Padding | Unknown |
|---|---|---|---|---|---|---|---|
| Header 0-15 | 0 | 16 | 0 | 0 | 0 | 0 | 0 |
| PRG 0 | 3316 | 4658 | 0 | 0 | 0 | 218 | 0 |
| PRG 1 | 6365 | 1706 | 1 | 120 | 0 | 0 | 0 |
| PRG 2 | 2511 | 5614 | 0 | 67 | 0 | 0 | 0 |
| PRG 3 | 3905 | 2826 | 1 | 1280 | 0 | 180 | 0 |
| CHR 0-2 (8 KiB each) | 0 | 0 | 0 | 0 | 24576 | 0 | 0 |
| CHR 3 | 0 | 0 | 0 | 0 | 7152 | 1040 | 0 |

### Fallback record: two bytes classified by authorization, not by proof
- Ranges, one byte each:
  - file 12787-12787, CPU $B1E3, PRG bank 1 (region 399, UnknownByteAfterWheelFrameRotate)
  - file 25491-25491, CPU $E383, PRG bank 3 (region 891, UnknownByteAfterArrowPalette)
- Prior ambiguity: each is a lone $60. It could be an orphan RTS or a data byte. No reference was found, here or in the sibling build. Both were unknown in pass-003. The reviews stand: analysis/redirect/round-01/review.md and analysis/redirect/round-01b/review.md.
- Authorization: the user, 2026-12-28, as a batch exception to structural proof for these two bytes only. It reached this phase through the coordinator.
- Method: the unknown complement was confirmed through analysis.unknown as exactly these two bytes. Each was then set to generic Data with map.annotate. No new research was done.
- Provenance: Manual, confidence 0, no code view. These are the only two Manual regions in the map.
- Meaning: unknown. Code versus data is still undecided.

### Other results
- Input: pass-003. Output: **pass-004**, the current checkpoint. Earlier checkpoints are kept.
- L-009 is applied: region 355 ($ACF2) is now AnimateLetterToSlot. It has no _Part labels.
- Verification: map valid, rebuild byte-identical (analysis/pass-004-verification.json), ROM hash unchanged. Against pass-003 only regions 355, 399 and 891 (new) differ, plus the next_id counter. The map has 891 regions and 771 unique labels.
- analysis/tools/annotate.py and names.py reproduce pass-004 exactly; this was checked in a temporary store.
- Execution coverage (separate metric) is unchanged: 5896 of 7993 decoded instructions. No game run was made.
- Toolkit: no new issue.
- Handoff: analysis/handoffs/round-03-disassembly.md

## Round 3 commentary
- Input: pass-004. The baseline was prepared again; the round 2 commentary is preserved in analysis/round-3/commentary-round-2/ and was carried over by physical range.
- All 891 regions and 533 units are reviewed, none pending. 885 region records have the same text as in round 2 and 6 were revised.
- The notes on files 12787 and 25491 now say that they are data only by the user's authorization, that this is not proven, and that code or data is undecided.
- Three comments were corrected after a sample check against the code: `TaskFollowSongBeat`, `UpdateCookieMonster` and `RunMachine`. The map was not changed.
- Verification: the full audit passed and the rebuild is byte-identical (analysis/round-03-commentary-verification.json). The reading copy is current.
- Handoff: analysis/handoffs/round-03-commentary.md

## Archive repair (2026-12-28)
- Six text tables in the commentary source now use slices of the ROM image instead of quoted strings, which the archive script does not accept. The map and the classification were not changed.
- Verification: byte-identical rebuild, strict audit and a disposable test archive all passed.
- Details: commentary/archive-repair.md
