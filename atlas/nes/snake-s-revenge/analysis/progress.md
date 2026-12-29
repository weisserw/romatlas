# Disassembly progress

Coordinator log. Workspace initialized; no baseline or classification before round 1.

## Round 1
- Phase: disassembly (complete). Input: empty state, raw image. Leads consumed: none.
- Baseline verified (maps/baseline.json). Game: Snake's Revenge (Ultra/Konami, title screen confirms).
- analysis/tools/trace.py (static bank-aware tracer) + roots.py find ~60.3 KB code, no overlaps; gaps.py/anchors.py/ptrs.py list data.
- Warp recipe: with $18=4 and $35=0,$36=0 poke $40=0,$54=area(0-10),$55=room,$34=1; all 11 areas displayed.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0.
- Kinds: Code 60,429; Data 66,312; Text 4,159; Padding 188; Image (CHR) 131,072. Generic data 6 bytes; 3,872 bytes are tables known only by their reader.
- Code per bank 0-7: 4,594 13,911 1,415 5,642 11,365 3,552 7,914 12,036.
- Observed instruction starts 7,777, all on static code. Execution coverage is separate from classification.
- Checkpoint pass-001: byte_identical true (map sha256 d6aaeb55...f680). Leads consumed: none; added: none.
- Toolkit issues: NES-INPUT-1, NES-TRACE-1.
- Coordinator check: state.json independently re-summed; every byte covered exactly once, kinds as above. ROM classification printed to user: 100.00% (262160 / 262160; 0 unknown). Accepted.
- Phase: commentary (in progress). Input checkpoint pass-001.
- Commentary round 1 complete: all 1,600 code regions read and named, all tables named with formats; about 1,770 uniform records reviewed by format only. Verify byte_identical true, reading copy refreshed, classification untouched. Handoff: analysis/round-1-commentary-handoff.md; questions: commentary/uncertainties.md.
- Coordinator check of commentary: sampled blocks across banks, zero raw address operands, zero uncommented code blocks. Gate accepted.
- Phase: redirect (in progress). Input checkpoint pass-001 plus commentary handoff. Attempt directory analysis/redirect/r1/.
- Redirect round 1 complete (attempt r1): 22 ready leads, all boundary, label or comment corrections; no unknown bytes, no hidden code found. Password entry, Big Boss, Metal Gear and oxygen use reached (password by pad only, the rest from artificial starts). Handoff: analysis/round-1-redirect-handoff.md.

## Round 2
- Coordinator accepted round 1 redirect (22 ready leads). Phase: disassembly (complete). Input checkpoint pass-001.
- All 21 region leads verified and applied; r1-commentary-fixes left ready for commentary; new lead r2-cable-car-names.
- Regions 4,247 to 4,257. Reviewed commentary names carried into the map (4,110 labels changed); evidence and provenance of untouched regions unchanged.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0.
- Kinds: Code 60,429; Data 66,306; Text 4,159; Padding 194; Image (CHR) 131,072. Code per bank unchanged.
- Checkpoint pass-002: byte_identical true (map sha256 348058b9...7186). Execution coverage not re-measured.
- Cable car and train gangway completed by pad input from artificial starts; neither is a fight.
- Toolkit issues: NES-INPUT-1, NES-TRACE-1, NES-MAP-1. Handoff: analysis/round-2-disassembly-handoff.md.
- Coordinator check: every byte covered once in pass-002, map validates, byte-identical. ROM classification printed to user: 100.00% (262160 / 262160; 0 unknown). Accepted.
- Phase: commentary round 2 (in progress). Input checkpoint pass-002.
- Commentary round 2 complete on pass-002: previous commentary kept in analysis/round-1/commentary, both commentary leads applied, 4,257 of 4,257 regions reviewed, byte-identical verify. editorial_audit pending. Map labels that need the new names are listed in analysis/round-2-commentary-handoff.md.
- Coordinator accepted commentary round 2. Phase: redirect round 2 (in progress). Input checkpoint pass-002. Attempt directory analysis/redirect/r2/.
- Redirect round 2 complete (attempt r2): no kind or boundary change found. 75 commentary checks in the running game, 7 contradict the text; 3 ready leads (r2-comment-corrections, r2-object-names, r2-code-evidence-text). Pad-only play reached room $0F of area 0. The EmptyObjectList over-read does not occur on any path found. Handoff: analysis/round-2-redirect-handoff.md.
- Coordinator inspected the r2 rejection review (findings.json) and spot-checked 1:B4C0, 1:B9AB and the caller-less heads against source and ROM: sound, no overbroad rejection. No new classification question remains.

## Round 3 (final corrections)
- Reason: three ready leads (text, names, evidence wording) and 70 stale map labels. No byte is expected to change kind or bounds.
- Phase: disassembly (complete). Input checkpoint pass-002. Leads: r2-code-evidence-text verified; map half of r2-object-names done; added r3-side-patrol-cycle.
- 185 labels changed: 70 commentary names, 103 object names, 11 side patrol cycle names, 1 generic block. Evidence text changed in 1,736 regions, 1,713 of them only because an old table name was replaced by the present one. Six confidence values and two comments changed.
- Compared with pass-002: 4,257 regions, no change of id, bounds, kind, provenance or bank view. Every byte covered once.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0. Kinds unchanged: Code 60,429; Data 66,306; Text 4,159; Padding 194; Image 131,072.
- Checkpoint pass-003: byte_identical true (map sha256 c07e43ec...7acd). No gameplay was run, as planned.
- Toolkit issues: no new one; NES-MAP-1 workaround used again (analysis/toolkit-issues.md). Handoff: analysis/round-3-disassembly-handoff.md.
- Coordinator check: pass-003 has the same ranges, kinds and provenance as pass-002, byte-identical. ROM classification printed to user: 100.00% (262160 / 262160; 0 unknown). Accepted.
- generated/scratch: four disposable files (about 2 MB) remain; deletion was refused by the permission system. Left in place.
- Phase: commentary round 3 with final acceptance (in progress). Input checkpoint pass-003.
- Commentary round 3 complete, final editorial review done. All 2,668 hand-written comments of the program banks read beside the code; 243 corrected. Leads r2-comment-corrections, r2-object-names and r3-side-patrol-cycle verified and applied. Source names equal the map labels (0 differences). `verify`, `read` and `audit` pass, byte-identical. Map, state.json and ROM unchanged. New toolkit issue: COMMENTARY-AUDIT-1. Handoff: analysis/round-3-commentary-handoff.md.
- Coordinator accepted commentary round 3: audit, verify and read pass; independent sample of 16 routines plus the corrected ones agreed with the instructions.

## Round 4 (label-only)
- Reason: six labels the round 3 commentary review found misleading, and the $25/$26 slip. No byte changes kind or bounds.
- Phase: disassembly (in progress). Input checkpoint pass-003.
- Disassembly round 4 complete. Six labels changed: three as proposed and three with a more accurate name, reasons in analysis/disassembly-r4/label-changes.json. No evidence text named an old label or carried the $26 slip.
- Compared with pass-003: 4,257 regions, no change of id, bounds, kind, provenance, evidence or bank view. Every byte covered once.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0. Kinds unchanged: Code 60,429; Data 66,306; Text 4,159; Padding 194; Image 131,072.
- Checkpoint pass-004: byte_identical true (map sha256 b4d25140...e0d6). Lead r4-label-names is ready for commentary. No new toolkit issue. Handoff: analysis/round-4-disassembly-handoff.md.
- Coordinator accepted pass-004; percentage printed to user. Phase: commentary round 4 (in progress). Input checkpoint pass-004.
- Commentary round 4 complete on pass-004, final editorial review done. Previous commentary kept in analysis/round-3/commentary. Six names applied; lead r4-label-names verified. Second reading: 150 random comments, 2 wrong; the scene, picture, colour, door and text comments were read again and 37 more corrected or made more exact. New low-priority lead r4-scene-label-names (18 misleading labels, no bytes). `verify`, `read` and `audit` pass, byte-identical. Map, state.json and ROM unchanged. Handoff: analysis/round-4-commentary-handoff.md.
- Coordinator accepted commentary round 4 (audit passes).

## Round 5 (label-only, closes r4-scene-label-names)
- Reason: 18 labels misname the scene or picture they belong to. No byte changes kind or bounds.
- Phase: disassembly (in progress). Input checkpoint pass-004.
- Disassembly round 5 complete. 29 labels changed: the 18 of r4-scene-label-names (one with a more accurate name than proposed) and 11 more in the same scenes; three quoted texts corrected (METAL GEAR 1, OPERATION 747).
- Compared with pass-004: 4,257 regions, no change of id, bounds, kind, provenance, confidence, evidence or bank view. Every byte covered once, labels unique.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0. Kinds unchanged: Code 60,429; Data 66,306; Text 4,159; Padding 194; Image 131,072.
- Checkpoint pass-005: byte_identical true (map sha256 ad1ec98f...1699). r4-scene-label-names is ready for commentary. New ready lead r5-digit-names: digits in names and quoted texts are one too high (17 labels outside this pass). No new toolkit issue. Handoff: analysis/round-5-disassembly-handoff.md.
- Coordinator: digit offset found (r5-digit-names); disassembly round 5 resumed for pass-006.
- Disassembly round 5, second part (pass-006): 17 labels and 87 quoted texts corrected. Tile n is digit n-1 in all five font banks; the equipment page shows CARD1 to CARD8. Punctuation of the quoted texts read again from the tiles.
- Compared with pass-005 and pass-004: 4,257 regions, no change of id, bounds, kind, provenance, confidence, evidence or bank view. Every byte covered once, labels unique. From pass-004: 46 labels, 88 comments.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Unknown bytes per PRG bank 0-7: 0 0 0 0 0 0 0 0; CHR 0; header 0. Kinds unchanged.
- Checkpoint pass-006: byte_identical true (map sha256 04b26829...9224). r4-scene-label-names and r5-digit-names are ready for the commentary half. Combined list: analysis/disassembly-r5/combined-pass-004-to-006.json. No new toolkit issue.
- Coordinator accepted pass-006; percentage printed to user. Phase: commentary round 5 (in progress). Input checkpoint pass-006.
- Commentary round 5 complete on pass-006, final editorial review done. Previous commentary kept in analysis/round-4/commentary (53 files, compared by hash). 46 names applied by address, 26 constants renamed, 19 decoded texts and 20 hand-written notes corrected; all 137 texts quoted in the map agree with the decoder. Key card number, equipment number, door condition, item and message agree everywhere. Leads r4-scene-label-names and r5-digit-names verified; no lead is open. `verify`, `read` and `audit` pass, byte-identical. Map, state.json and ROM unchanged. Handoff: analysis/round-5-commentary-handoff.md.
- Coordinator accepted commentary round 5: verify, read and audit rerun by the coordinator, all pass; state = map = commentary baseline = pass-006; ROM hash unchanged.
- No redirect after round 5: no ready lead, 0 unknown bytes, and the r2 rejection review stands on unchanged premises (rounds 3-5 changed text only).
- Terminal handoff: analysis/final-handoff.md. archive-options.json written; selection and editorial status dry-checked. No archive run, no cleanup.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
