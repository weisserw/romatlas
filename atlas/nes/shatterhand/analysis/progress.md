# Disassembly progress

## Coordinator status

- Workflow finished at round 4: whole ROM classified, final commentary and editorial audit done. Ready for archive; no phase is pending. The archive recipe round trip passes (analysis/tools/check_archive_recipe.py).
- Checkpoint pass-006 (equals maps/current.json and analysis/state.json). The coordinator reran store and map validation, commentary verify and audit: all ok, byte-identical.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Commentary: 2239 of 2239 regions and 1807 units reviewed. Map and source names differ only at $06:82E7, on purpose.
- Rounds: 1 disassembly, commentary (resumed once), redirect; 2 disassembly (resumed once), commentary, redirect; 3 disassembly (resumed once), commentary (resumed once); 4 disassembly, commentary (resumed once: quoted text became hex bytes for the archive format).
- Redirect was not run as a separate worker in rounds 3 and 4. Both commentary handoffs left no open question, and the premises of the round-2 rejection review were unchanged, so that review was reused.
- Limits: commentary/uncertainties.md. A full level without RAM edits was not attempted (scenarios.json, level-natural).
- Handoffs: analysis/handoffs/round-N-<phase>.md

## Phase log

The log is in time order. Checkpoints, counts and names in a section are those of its pass. Current checkpoint: pass-006, equal to maps/current.json and analysis/state.json.


### Round 1 disassembly (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Game: Shatterhand (NES, US, 1991 Jaleco/Natsume). Checkpoint: pass-001; earlier interim checkpoint: pre-pass-001.
- 2222 regions, 1680 labelled; 53,736 code bytes (13,224 Observed, 40,512 Static).
- Rebuild map: `python3 analysis/tools/build_map.py apply` (starts from maps/baseline.json). Counts: `python3 analysis/tools/stats.py`.
- Execution coverage (separate): 13,121 distinct opcodes (13,351 since pass-002); none contradict the static map.
- Classified does not mean understood: see "Weakest evidence" in analysis/investigation.md.

Per-bank bytes (code / data / unknown):

| bank | code | data | unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| PRG $0 | 3215 | 4977 | 0 |
| PRG $1 | 133 | 8059 | 0 |
| PRG $2 | 7464 | 728 | 0 |
| PRG $3 | 7512 | 680 | 0 |
| PRG $4 | 425 | 7767 | 0 |
| PRG $5 | 0 | 8192 | 0 |
| PRG $6 | 1036 | 7156 | 0 |
| PRG $7 | 0 | 8192 | 0 |
| PRG $8 | 4314 | 3878 | 0 |
| PRG $9 | 3752 | 4440 | 0 |
| PRG $A | 296 | 7896 | 0 |
| PRG $B | 0 | 8192 | 0 |
| PRG $C | 5037 | 3155 | 0 |
| PRG $D | 6181 | 2011 | 0 |
| PRG $E | 7009 | 1183 | 0 |
| PRG $F | 7362 | 830 | 0 |
| CHR (128 x 1K) | 0 | 131072 | 0 |
| total | 53736 | 208424 | 0 |

### Round 1 commentary (complete)
- Scope: all of pass-001. 2222 of 2222 regions and 1804 units reviewed; `commentary.py audit` ok, byte_identical true.
- Individually read: all code and every sound sequence. Covered as groups: layouts, sprite lists, animation scripts, introduction picture rows.
- Follow-up: the 244 uncommented routines have comments, all 256 one-liners were compared with the code (21 corrected), 379 more immediates use constants, 75 suffix labels were renamed and 16 shared exits commented.
- Left on purpose: about 4,000 immediates are animation, tile, position, speed, timer or count values and stay numbers.
- Map corrections for redirect are in commentary/uncertainties.md. The frozen baseline was not changed.
- Handoff: analysis/handoffs/round-1-commentary.md. New toolkit issue: TI-004.

### Round 1 redirect (complete)
- Attempt: analysis/redirect/round-1-integrity/. Input pass-001. Map, state, commentary and source unchanged.
- 12 ready leads in analysis/leads.json; exact regions in proposal.json, names in labels.json.
- In-memory dry run: 2,238 regions, valid, 0 unknown, 53,748 code bytes. Export and byte-identical rebuild are left to disassembly.
- New milestones: stage clear to area select, purchases, reversed gravity, ending name entry, boss D back to TEST MODE.
- Handoff: analysis/handoffs/round-1-redirect.md

### Round 2 disassembly (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint: pass-002, byte_identical true, map.validate ok. Input: pass-001 and 12 ready leads.
- All 12 leads reviewed against the ROM and applied; two in changed form (null slots as single slots, one label). None rejected. Reasons: analysis/leads.json.
- 2239 regions (1417 code, 822 data), 1697 labelled. 20 bytes changed kind: 16 to Code, 4 to Data. 20 old groups of 22 regions became 39; 141 further regions changed name or text, 116 of them the name.
- Code bytes: 53,748 (13,493 Observed, 40,255 Static). No new runs. 269 bytes became Observed because observed.json had been extended after the pass-001 map was built.
- Observed opcodes: 13,351, all on instruction starts (pass-001 notes say 13,121, from before that extension).
- The corrections are in analysis/tools; `build_map.py apply` rebuilds the same map (tested). The pass-001 tools and state are kept in analysis/disassembly/round-2/.
- Toolkit: no new issues in this pass; TI-001 to TI-005 stand (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-2-disassembly.md

| bank | code | data | unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| PRG $0 | 3215 | 4977 | 0 |
| PRG $1 | 133 | 8059 | 0 |
| PRG $2 | 7468 | 724 | 0 |
| PRG $3 | 7512 | 680 | 0 |
| PRG $4 | 431 | 7761 | 0 |
| PRG $5 | 0 | 8192 | 0 |
| PRG $6 | 1039 | 7153 | 0 |
| PRG $7 | 0 | 8192 | 0 |
| PRG $8 | 4317 | 3875 | 0 |
| PRG $9 | 3752 | 4440 | 0 |
| PRG $A | 296 | 7896 | 0 |
| PRG $B | 0 | 8192 | 0 |
| PRG $C | 5037 | 3155 | 0 |
| PRG $D | 6181 | 2011 | 0 |
| PRG $E | 7005 | 1187 | 0 |
| PRG $F | 7362 | 830 | 0 |
| CHR (128 x 1K) | 0 | 131072 | 0 |
| total | 53748 | 208412 | 0 |

### Round 2 disassembly, second batch: names (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint: pass-003, byte_identical true, map.validate ok. Bytes per bank and region bounds are those of pass-002; only labels and comments changed.
- 1,167 labels replaced, 422 added, 1,048 comments changed. 2,119 of 2,239 regions have a label; 120 do not, for the reasons in the handoff.
- All positions checked against the assembler's debug information: 3,425 of 3,425 source headings agree. 151 code regions sampled against name and text (only the beginning of the longer ones); one text was wrong and is corrected.
- `build_map.py apply` reads analysis/tools/commentary_labels.json and gives the same map again (tested). Scripts: analysis/disassembly/round-2-names/.
- Toolkit: no new issues.

### Round 2 commentary (complete)
- Scope: all of pass-003. 2239 of 2239 regions and 1804 units reviewed; `commentary.py verify` and `audit` ok, byte_identical true.
- 274 regions changed and re-read, 1278 further code regions compared with their comments again, 687 carried from round 1 with the same range and kind.
- Final editorial audit over all source files: about 105 comment texts corrected, 8 symbols and 6 local labels renamed. Every routine has a comment.
- 49 source names differ from the map labels, with reasons in commentary/uncertainties.md; for redirect as a label-only sync.
- Round-1 commentary preserved in analysis/round-1/commentary/. Toolkit: no new issues.
- Handoff: analysis/handoffs/round-2-commentary.md

### Round 2 redirect (complete)
- Attempt: analysis/redirect/round-2-review/. Input pass-003. Map, state, commentary and source unchanged.
- One ready lead, r2-label-sync: 50 labels replaced, 1 removed, 24 comments. The real number of differing labels is 52; three CHR blocks were missing from the list of 49. No bound or kind changes.
- Integrity checks rerun on pass-003: no new inconsistency; counts in analysis/investigation.md.
- Both suspected game bugs ($02:8699, $06:84D6) hang the game when all shot slots are forced busy; not seen naturally.
- $0E:CB50 is read past its end in every boss fight; bounds and kind stand.
- New milestones: boss A beaten without RAM edits, the stage-specific shop tile, continue after GAME OVER.
- Toolkit: no new issues.
- Handoff: analysis/handoffs/round-2-redirect.md

### Round 3 disassembly (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint: pass-004, byte_identical true, map.validate ok. Input: pass-003 and the lead r2-label-sync.
- 154 of 2239 regions changed: 52 labels (51 replaced, 1 removed), 26 comments, 101 evidence texts. Bounds, kinds, provenance and views are equal to pass-003 (compare.py).
- 2118 labels, all unique, none containing the address of its region. Bytes per bank and code bytes (53,748; 13,493 Observed, 40,255 Static) as in pass-003.
- All 52 listed names were checked. Beyond the list: CHR bank $5E is ChrLastAreaPicture, and the comments of three CHR blocks were corrected.
- `build_map.py apply` reads analysis/tools/label_sync.json and gives the same map again (run twice, equal hash).
- Toolkit: no new issues in this pass; TI-001 to TI-005 stand (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-3-disassembly.md

### Round 3 disassembly, second batch: CHR blocks (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint: pass-005, byte_identical true, map.validate ok. Input: pass-004.
- All 87 CHR regions checked: 83 for the first time, the 4 of the first batch again.
- 24 regions changed, in label and comment only: 7 labels (6 CHR, 1 routine) and 24 comments (23 CHR, 1 routine). Everything else is equal to pass-004 (compare.out).
- 2118 labels, all unique. Bytes per bank and code bytes are unchanged.
- `build_map.py apply` also reads analysis/tools/chr_sync.json; two runs gave the same map.
- Toolkit: no new issues.
- Handoff: analysis/handoffs/round-3-disassembly.md

### Round 3 commentary (complete)
- Scope: all of pass-005. 2239 of 2239 regions and 1807 units reviewed; `commentary.py verify` and `audit` ok, byte_identical true. Map, state and ROM unchanged; map.validate ok.
- All corrections of the round-3 disassembly handoff are applied. 148 regions changed text or name; 1314 further code regions and 122 data regions were compared with their comments again; 655 data and CHR regions were carried from round 2.
- Acceptance sample: 173 routines, 8 errors (4.6%). All 1709 routines were then read beside their code. Bank pairs 08 and 0C came last (558 routines, 21 with an error, and 4 tables); all found errors are corrected.
- commentary/tools/map-sync.json: 154 map changes for the next sync (30 labels, 149 comments). $06:82E7 stays different on purpose.
- Round-2 commentary preserved in analysis/round-2/commentary/ (checksums pass). Toolkit: no new issues.
- Handoff: analysis/handoffs/round-3-commentary.md

### Round 4 disassembly (complete)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Checkpoint: pass-006, byte_identical true, map.validate ok. Input: pass-005 and commentary/tools/map-sync.json.
- 155 of 2239 regions changed: 30 labels, 149 comments, 1 evidence text (CHR bank $04). Bounds, kinds, provenance and views are equal to pass-005 (compare.out).
- 2118 labels, all unique, none containing the address of its region. Bytes per bank and code bytes (53,748; 13,493 Observed, 40,255 Static) are those of pass-002.
- Checked: all 30 labels and 148 of 149 comments. None rejected; 2 comments corrected in content, 13 got RAM addresses.
- `build_map.py apply` reads analysis/tools/map_sync.json, not commentary/; two runs gave the same map (apply-twice.out).
- investigation.md, gameplay.md and this file were read once as final documents and corrected; list in the handoff.
- Toolkit: no new issues in this pass; TI-001 to TI-005 stand (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-4-disassembly.md

### Round 4 commentary (complete)
- Scope: all of pass-006. 2239 of 2239 regions and 1807 units reviewed; `commentary.py verify` and `audit` ok, byte_identical true. Map, state and ROM unchanged; store and map validation ok.
- Names, comments and review records carried from round 3 by physical range; bounds and kinds are equal.
- Corrected: the texts at $08:88F6 and $09:A109, re-read with their code, and the settled Projectile sentence in the header of objects.asm.
- 113 .byte lines (138 quoted strings) rewritten as hex bytes for the archive recipe, 62 with their text in a comment. analysis/tools/check_archive_recipe.py: round trip equal. No other source line changed.
- All 2118 map labels compared with the source: only $06:82E7 differs, on purpose.
- commentary/uncertainties.md rewritten as a final list of limits and open points; its list of code without a caller was checked again and completed.
- Round-3 commentary preserved in analysis/round-3/commentary/ (checksums pass). Toolkit: no new issues.
- Handoff: analysis/handoffs/round-4-commentary.md
