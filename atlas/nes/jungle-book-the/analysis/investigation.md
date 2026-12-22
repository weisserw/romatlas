# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly · pass-001 · incomplete

ROM classification: 83.60% (219156 / 262160 bytes classified; 43004 bytes unknown).
Code 38526 Data 180630 Observed 21267 Labels 39

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4338 | 0 | 3854 |
| PRG 1 | 1483 | 288 | 6421 |
| PRG 2 | 7198 | 12 | 982 |
| PRG 3 | 4748 | 0 | 3444 |
| PRG 4 | 5369 | 72 | 2751 |
| PRG 5 | 3069 | 5 | 5118 |
| PRG 6 | 804 | 0 | 7388 |
| PRG 7 | 0 | 0 | 8192 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 4812 | 0 | 3380 |
| PRG 15 | 6705 | 13 | 1474 |
| CHR 0–15 each | 0 | 8192 | 0 |

All 1,764 classified regions carry structural evidence. Execution is 21,267 unique file bytes including operands (8.11% of image, includes artificial routes), separate from 17,259 static code bytes. No commentary review yet. The remaining physical intervals are in [gaps.json](r1/gaps.json) as decimal half-open pairs. No incoming redirect leads. [Validation](r1/validation.log) records incremental sampled coverage in merge order and successful map.validate, save and export. [Checkpoint report](pass-001-verification.json) confirms byte-identical ca65 rebuild in generated/pass-001, map maps/pass-001.json SHA256 cafdc580bcc8915fa92ba2d98ef6ec15d2cb7394c9ba63b5ba36f386f6f4168a. Internal analysis/state.json and maps/current.json current. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

* R1-flow verified structural slices. [classify.py](r1/classify.py) reconstructs the predecessor graph and [map1.py](r1/map1.py) defines the boundaries applied to empty state. Do not reapply to annotated state. Bounded vector discovery at $EFF5/$EEF3/$EEE5, frame-sampled physical fetch roots, then official-opcode direct branch, jump and call tracing within slot or fixed $C000/$E000. Context aggregate drops zero. Detail discarded by configuration. Preserve alternative views in individual route JSON files. Static continuations use known called entries with sampled adjacent return sites. MMC3 mode 0 consistent throughout, register selects 6/7 swap low slots, including $F843 helper. Three inline 7 writes keep $8000 unchanged. Indirect NMI/IRQ via $0C/$0E resolved only where sampled. Bank 4 dispatch at physical $8CF1 and $90D2 reads doubled $02 through $031A/B. Handler sets match increasing pointers and state waits/increments. Blocked false fallthrough at $51F0 and $A35E over paired data and indexed nonzero bytes. No illegal or conflicting accepted decode.
* R1-data verified. Header, vectors, text, dispatch, pattern backing, grids and non-code PRG banks 8–13 reviewed separately. [data.py](r1/data.py) checks 512-byte sections and strongest apparent instruction runs at every alignment, bounded to 256 bytes. The apparent runs at $116FC/$1280D/$160E4/$18772 are repeated row addresses. $13880 and $1484F are ordered sequences or repeating triples, $1A8A6 steps by eight. No corresponding bank-aware code roots or coherent competing routines. Explicit grid lengths in banks 8/9/11/12 align with row addresses. Bank 10 has extra bytes before addresses and stays mixed data. CHR reviewed as pattern backing only, mean adjacent row bit differences lower than at stride eight in every bank.
* R1-play verified ordinary and artificial routes separately in [scenarios](scenarios.json) and [gameplay](gameplay.md). Opening, options, movement, pause and combat followed by stage and intermission edits. Rejected stale $035B, boss and malformed ending shortcuts are retained there. Zero new bytes from repeated intro samples apart from 7 for selector 10, 209 from additional boss search and 2 from extended options in merge order. Final score reached with tile artifacts. Only representative routes tested.
* Redirect priorities are bank 7 enemy handlers (physical $E086, $E447, $E811, $ED62 and $F38B gate on remaining gems), siblings in 6 and bank 0/1 audio. Establish effective bank and object dispatch contract using $058A/$0686 spawn and state selectors before broadening. Determine scroll-relative placement and activation of the tiger before another forced visit. No known validated boss placement. Review static continuation gaps after unresolved calls, particularly low-slot targets after $F843, and mixed table runs between code regions. Further progress needs dispatcher and bank-switch analysis beyond sampled flow. Existing evidence suffices for review without repeating startup.

## Round 1 commentary · pass-001

[Current-source handoff](r1/commentary.md) covers 406 named code units, 39 data and text intervals and boundary notes on all 184 unknown intervals. All 1,948 scaffold entries have source locations. Final editorial review remains pending. [Fresh ca65 verification](../commentary/verification.json) matched the original and [reading copy](../commentary/reading-after.asm) is refreshed. The preceding pass counts, contexts, execution evidence and [43,004 unknown bytes](r1/gaps.json) are unchanged. Static review separated the spawn descriptor path from per-frame dispatch in [R1-objects](leads.json). Further checks need effective stage mappings and slot-specific kinds. No toolkit issues found.

## Redirect R1 · pass-001

[Results and rejection review](redirect/r1/report.md) with two failed shortcut variants, accepted artificial boss sample, stage directory and actor flow, callback and secondary dispatch recovery, audio, copied palette, data boundaries and duplicate tail review. [Candidate intervals](redirect/r1/intervals.json) partition the unchanged 43,004 unknown bytes. Preserve the branch exceptions and distinguish duplicated routines from incomplete fragments. Four ready leads for disassembly. No annotations applied.

## R2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Code 63286 Data 198873 Observed 22085 Labels 59

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5571 | 2621 | 0 |
| PRG 1 | 1517 | 6675 | 0 |
| PRG 2 | 7901 | 291 | 0 |
| PRG 3 | 6874 | 1318 | 0 |
| PRG 4 | 7188 | 1004 | 0 |
| PRG 5 | 7719 | 473 | 0 |
| PRG 6 | 7165 | 1027 | 0 |
| PRG 7 | 6655 | 1537 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 5367 | 2825 | 0 |
| PRG 15 | 7329 | 862 | 1 |
| CHR 0–15 each | 0 | 8192 | 0 |

All 2,212 classified regions carry structural evidence. Observed map coverage 22,085 bytes including artificial samples, 8.42% of image. Current-source commentary and editorial review separate. [Handoff](r2/handoff.md) documents R1-objects, R1-audio, R1-callbacks and R1-residual verified slices and two attempted [boss exits](scenarios.json). Added 43,003 bytes. The [remaining gap](r2/gaps.json) at physical $1EF2C, fixed $EF1C, could be a return stub or spacer. No established contract. [Validation](r2/validation.log) passed. Saved state and exported current map match checkpoint content. [Verification](pass-002-verification.json) confirms byte-identical generated/pass-002, map SHA256 2b1edf016e7a6582aa343115bf29654f9becf85a14bc880b3c422dc0712a41c8. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal review

[R2-return](redirect/r2/report.md) exhausted the supported transfer and layout tests on pass-002. The coordinator checked the [scan](redirect/r2/check.py), [results](redirect/r2/results) and adjacent source. The sole target-minus-one word belongs to audio. The stack screen assumes balanced calls and shows no return-producing pushes, with surviving pushes at interrupt transfers. That limits this hypothesis without excluding arbitrary computed entry. The two other decoded consecutive returns have separate incoming edges to their second bytes. The tiger return instead has four homologous rollover paths. IgnoreSpawn has repeated dispatch records. None of these independent constraints transfers to $EF1C. Immediately after SEI and RTS, a redundant return or empty stub fits, but a spacer fits too. The isolated byte has no independent non-code pattern. No observed caller is required for a static claim. The ambiguity concerns the role itself.

No ready lead or useful revised test remains. Resume at pass-002 if a transfer producer, a matching template or independent layout evidence becomes available. Artificial boss attempts and the finale shortcut do not establish natural victory or intact credits.

## Round 3 disassembly · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes one explicitly user-authorized exception to structural proof. Evidence alone covers 262159 of 262160 bytes. Before editing, the internal store and current map matched pass-002. Their entire physical unknown complement was `[[126764,1]]` (decimal offset and length), file [$1EF2C,$1EF2D), fixed PRG 15 at CPU $EF1C. After annotation the complement is `[]`.

Only that byte received generic Data of unknown meaning via map.annotate, Manual provenance, ID 2213, confidence 0. R2-return remains unresolved. Prior split-reference, stack, paired-return and layout checks could not distinguish a return stub or redundant RTS after SEI/RTS from a spacer before controller sampling. The exception supplies no new evidence for either role or reachability. All 2212 prior regions are unchanged. No gameplay, research or lead retries. Observed coverage remains 22085 bytes including artificial samples.

Code 63286, data including text 198874. PRG 15 now has 7329 code, 863 data and 0 unknown. All other counts match the pass-002 table. Each PRG and CHR bank has 8192 classified and 0 unknown, the header 16 classified and 0 unknown. Internal and portable validation passed. State, export and checkpoint map agree. The rebuild was byte-identical and the input hash unchanged. Current-source commentary review follows separately.

See [prior review](redirect/r2/report.md), [validation](r3/validation.log), [verification](pass-003-verification.json) and [handoff](r3/handoff.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.
