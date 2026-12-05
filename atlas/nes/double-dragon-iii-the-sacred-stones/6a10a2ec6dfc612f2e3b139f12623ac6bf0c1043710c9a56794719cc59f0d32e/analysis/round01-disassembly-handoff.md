# Round01 disassembly handoff — incomplete

ROM classification: 75.62% (198239 / 262160 bytes classified; 63921 bytes unknown).

One bounded disassembly pass complete; no other phase launched. Input unchanged. Game settled title identifies Double Dragon III: The Sacred Stones; partial early title led to DD1 research, explicitly rejected before RAM edits. Mapper4,16physical8KiB PRG banks and16physical8KiB CHR banks. Physical offsets include16-byte header; aliases/banks preserved in883region views.

Authoritative checkpoint: [pass-001-disassembly verification](pass-001-disassembly-verification.json), [exact map](../maps/pass-001-disassembly.json), [current portable map](../maps/current.json), internal [state](state.json), local source [game.asm](../generated/pass-001-disassembly/game.asm). Byte-identical ca65/ld65 rebuild; mapSHA58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee. ROMSHA6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e unchanged. Baseline established once; historical checkpoints retained.

Totals: Code17,369 (Observed9,625;Static7,744),Data49,798,Image131,072. Header16 Data; each CHRbank0–15 has8192Image/0unknown. Evidence-backed classification excludes raw export gaps. 5,610 distinct retained ROM instruction starts,2RAM instruction starts separate; artificial scenarios included in execution evidence, so this does not measure natural campaign reachability. All annotations carry structural evidence; code has explicit CPU/effective-bank views. Current-source commentary/readability remains next phase.

| PRG8KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 1064 | 0 | 7128 |
| 5 | 1587 | 130 | 6475 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 2006 | 71 | 6115 |
| 9 | 3209 | 0 | 4983 |
| 10 | 2018 | 28 | 6146 |
| 11 | 0 | 325 | 7867 |
| 12 | 1278 | 34 | 6880 |
| 13 | 65 | 0 | 8127 |
| 14 | 3901 | 0 | 4291 |
| 15 | 2241 | 42 | 5909 |

[Counts](evidence/final-counts.json), [progress](progress.md), [investigation](investigation.md), [leads](leads.json), [scenarios](scenarios.json), [source research](gameplay.md).

Broad gameplay best effort: natural startup/title/menu/story/USA dojo; corrected bank12/13 loader reinitialization reaches and exercises China forest,Japan bamboo village,Italy ruins,Egypt platform gap and final Egyptian room (right+A+B30frames after90initialized frames). Artificial ending flag35bit0 produces explicit defeated-Princess-Noiram narrative. Ending10Start1/release10 still first panel; credits/terminal return and finalboss activation remain unresolved, not claimed defeated. Exact RAM/register/stack contract,inputs,budgets,snapshots/screens/context roots retained. Loader v1 wrongbanks4/5 froze; corrected v2 supplies12/13 (material change); F6cheat only advanced dialogue and is rejected.

Structural evidence: validated vectors; accepted durable contextual fetches; static direct control-flow closure with mapper/call/indirect barriers. Generic data banks0–3/6–7 justified by fullbyte repeated record/tile/coordinate patterns, pointer bands and boundary markers, nearby consumers/reference inspection, no conflicting code in6942-root expanded closure. [Fullbyte image](evidence/data-banks-full.png), [slice review](evidence/data-bank-inspection.json), [static review](evidence/final-static-review.md). Unknown semantics do not prevent generic data; mixed materially ambiguous banks stay unknown. Static pass rejected false conditional fallthrough at1828D and1830B rather than accepting valid-looking opcodes;4candidatebytes excluded.

Concrete redirect frontier after commentary: Q01resolve indirect dispatch/object-state entry contracts in effective bank context;Q02bank11audio stream and adjacent bank10data boundaries;Q03bounded neighboring tables1828D/1830B;Q04finalboss activation/ending timer. These are useful followups, not terminal exhaustion. Ready lead outcomes L01verified data/header/CHR,L02rejected DD1/$19,L03rejectedF6,L04superseded wrongbankloader,L05verified correctedloader,L06verified artificialending.

Operational notes: own helper atomic-write/pagination problems and process exit143 interruptions documented; later metadata batches save promptly. Superseded scratch context filenames were repaired by exact title-snapshot replay and immutable per-scenario context union [contexts-all-round01](evidence/contexts-all-round01.json). Partial final observed annotations auto-persisted166bytes and were explicitly reloaded/verified. No live server needed or left for next phase; start serve,loadstate,startemulator,import a named file snapshot and reassert inputs. Snapshots contain local ROM-bearing state and must remain local. No archive/delete/publish or toolkit changes performed. Disk~29GiB free; scratch80KiB/evidence111MiB, retained.

[Toolkit issues](toolkit-issues.md): no toolkit issues found;0confirmed bugs,0suspected bugs,0missing features,0blockers. Own helper/lifecycle observations are not established toolkit defects.
