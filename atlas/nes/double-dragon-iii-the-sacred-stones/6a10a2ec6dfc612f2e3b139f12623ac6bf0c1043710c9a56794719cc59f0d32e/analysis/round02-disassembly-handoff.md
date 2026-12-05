# Round02 disassembly handoff

One disassembly pass is complete. Classification remains incomplete.

ROM classification: 99.98% (262113 / 262160 bytes classified; 47 bytes unknown).

Fresh checkpoint: `pass-002-disassembly`; map SHA256 `a534ea3e68e51f20215654709f17325300179427791a39b00c349139cc2aaa14`. State `analysis/state.json`, export `maps/current.json`, frozen map `maps/pass-002-disassembly.json`, source `generated/pass-002-disassembly`, verification `analysis/pass-002-disassembly-verification.json`: `byte_identical=true`. Input SHA256 remains `6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e`.

Independently accepted the ready Q01..Q04 combined batch: 27,250 Code + 36,624 Data = 63,874 new bytes, all Static. Applied 497 supported `map.annotate` calls after primary review; validated, saved and exported. Totals: 44,619 Code; 86,422 Data; 131,072 Image. Provenance: 9,625 Observed; 252,488 Static. Exact per-bank counts, complement and provenance are in `analysis/round02-review/final-counts.json`. Ready lead histories now say verified with shared, nonadditive accepted counts.

Independent review evidence:

- `analysis/round02-review/structural-review.md`: primary structural rationale and reachability limits; ordinary and special stack returns, bank/selector contracts, generic Data evidence and false paths.
- `primary.json` / `primary.asm` in that directory: fresh bounded consumer, mapper, IRQ/NMI, stage and controller decodes.
- `decode-audit.json`: all 13,056 proposed instructions / 318 ranges / 320 bank views have exact decoded endpoints and physical mappings. This is representation verification, separate from the structural role proof.
- `structure-audit.json`: no proposed direct control reference enters Data or Unknown; fresh immutable-byte checks confirm actual vectors FF5F/FF84/E173, direction domain 0..8, stage high initializer words 99F7/99FF, 68 descriptor bank values, 33 split PPU transfer tails, audio suffix and logical identity.
- Audio and geometry consumer parsers reproduced their bounded results into the review directory without overwriting redirect evidence: 79 sound descriptors / 9,965 event nodes / 12,670 unique stream bytes / no invalid edges; 15 stages / 41 headers / 32 lists / 67 shapes / 1,737 geometry bytes.
- `annotation-results.json`, `validation.json` and `input-state.json` retain annotation receipts, successful validation and the unchanged pre-pass internal state.

Historical corrections were checked rather than copied as premises: FCE3 uses software A3 mode and paired NMI stack return, not a hardware PRG mode flip; FED7/FEEE clear hardware mode bit6 and preserve PRG only under proven incoming mode0. FF1B actually changes PRG pair and only explicit caller/restoring contexts resume. Fresh IRQ E173 begins PHA/TXA/PHA/TYA/PHA; the older wrong-offset IRQ artifact is not authoritative. IRQ handlers require interrupt frame/register stack and restore through E196/E169, not ordinary RTS. Stage high table has two words, audio command planes 30 entries, audio tail has 213 FF bytes then logical pair5. False paths at 103BA/1828D/1830B and conflicting guarded 80 prefixes remain excluded.

The residual is exactly the prior 47 bytes / 13 intervals, with specific competing interpretations in `analysis/redirect/round01-20261204-a/final-residual.json`:

`08A68..08A6B`, `105D7..105D8`, `11F62..11F63`, `11FC3..11FC4`, `12748..12759`, `12D6C..12D6E`, `18E5D..18E63`, `1C642..1C643`, `1CCFD..1CCFE`, `1E0B5..1E0B9`, `1E17F..1E183`, `1E326..1E329`, `20007..2000A` (physical, end exclusive).

Retain Unknown for genuine Code/Data or representation ambiguity, not merely unknown semantics or caller. No terminal exhaustion claim. Further redirect can challenge the strongest residual hypotheses using exact nearby consumers/entries and existing evidence; no whole closure or unchanged gameplay replay is justified by this pass. Saved scenarios already cover natural USA and artificial later regions, final-room kind1A forms and stable The End; natural defeat remains unclaimed.

Next phase: commentary for the newly classified source, carrying forward the preserved prior commentary. `commentary/` and its only prior reviewed source were not edited; `generated/pass-002-disassembly` is a fresh separate source tree. Final editorial audit remains pending after commentary. Do not treat the old pass001 readability assessment as covering the additional bytes.

No toolkit issues found; preserve `analysis/toolkit-issues.md`. No toolkit/input edits, cleanup, deletion, archive or publication. Initial annotation call missing required `id` was rejected before mutation; corrected `id:0` calls succeeded. This was local API use, not a toolkit defect. Disk remains about 28 GiB free.
