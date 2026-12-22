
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
