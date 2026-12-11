# Round 1 disassembly handoff

Pass complete; ROM classification INCOMPLETE. Next phase: full current-source commentary, then redirect. This is an easy-gain handoff, not terminal exhaustion.

ROM classification: 98.07% (128554 / 131088 bytes classified; 2534 bytes unknown).

Authoritative checkpoint: [round1-disassembly-handoff verification](round1-disassembly-handoff-verification.json), [map](../maps/round1-disassembly-handoff.json), [generated source](../generated/round1-disassembly-handoff/game.asm). Validated internal map: [state.json](state.json), current export [maps/current.json](../maps/current.json). Byte-identical ca65 rebuild confirmed; input SHA256 unchanged f071212ea9c60ca3123638cf18fe8a697d4087259521971b0a0f0e4592270674. Earlier round1-disassembly and round1-disassembly-final checkpoints retained as history.

Counts: Code13516, Data57623, Image57347, Text68; total590 regions, all128554 classified bytes carry evidence. Header16 bytes included. No raw fallback counted. Execution is separate:4827 physical accepted opcode addresses,5767 contextual roots, no aggregate drops; detail capacity0 intentionally discards event detail. See [counts](round1/handoff-counts.json), [coverage](round1/coverage-final.json), [contexts](round1/contexts-final.json), [trace summary](round1/trace-summary-final.json). Static code includes unexecuted branches/contracts; Observed regions combine explicitly documented natural and artificial scenarios.

| 16KiB PRG bank | Code | Data (incl image/text) | Unknown |
|---|---:|---:|---:|
|0|2987|11251|2146|
|1|0|16384|0|
|2|0|16384|0|
|3|0|16384|0|
|4|0|16384|0|
|5|1345|14854|185|
|6|0|16384|0|
|7|9184|6997|203|

Effective physical8KiB bank counts are also in handoff-counts.json. Banks1/10/14/15 retain2146/185/26/177 unknown bytes respectively; all other8KiB banks fully classified. Exact unknown complement: [unknown-handoff](round1/unknown-handoff.json).

Evidence scope: startup reset/NMI/IRQ vectors validated; title identifies USA-like1989 Fist of the North Star, mapper2/128KiBPRG/CHR RAM. Static discovery and accepted fetches establish main/gameplay/audio/title/credits paths. Fixed closure preserves invariant upper PRG banks14/15 with lower slots unknown. Bank0 closure accepts return continuations only after transitive bank-preservation inspection. Supported synthetic-RTS16-state enemy dispatch adds coherent handlers; fixed projectile dispatcher supports an eight-entry slice without claiming all16 masked indices valid. Direct PPUDATA copies bound common/stage image assets, tile sheets independently show character graphics in banks2/3/4; repeated map/descriptor/sequence and uniform patterns receive generic Data when schemas remain unresolved. See round1 decoded/discovery/closure artifacts and embedded map evidence; no valid-opcode-only or no-execution-only classification.

Gameplay: natural title→stage1 and Select→VS training room visited; ordinary movement, attacks, jump/crouch inputs exercised. Later stages2/4/5/7/8 initialized artificially through source-backed title continue RAM$FF=stage-1, ordinary Start5frames/release280frames, then six traced mechanic frames. Actual RAM$EE and distinct scene captures checked. Stage3/6 not separately visited; same initialization contract covers them, but distinct results not claimed. Initial RAM$EE-only title patch failed and is preserved as rejected: startup overwrites it. Final stage8 snapshot with RAM$FF=0,$6B=$40 reached actual ending credits, with50-frame traced transition replay plus80 untraced/3traced frames. Artificial completion does not prove final boss defeat. VS room was exercised but visible boss appearance/combat route remains unresolved; no claim every boss was visited. Exact routes/budgets/banks/snapshots in [scenarios](scenarios.json), [gameplay sources](gameplay.md), [progression results](round1/progression-results.json). Named snapshots are not required; durable snapshot files available.

Lead outcomes: R1-EE-title rejected, R1-FF-stage verified, R1-RTS16 verified, R1-projectile-slice verified, R1-screen-script verified. One static fallthrough into ARR at$AFBC rejected after literal LDA#$07/STA/BNE proves branch always taken; following repeated constants classified Data. BRK$D28C accepted as explicit BMI index-overflow trap, rather than rejecting all zero opcodes.

Redirect frontier: largest mixed gap file$3252-$39BA (1897bytes), bank0, likely boss/object dispatch family. Inspect pointer consumer for table CPU$B1EE and object type/state contracts, then verify connected handlers with bank0 context; table pointers alone are not enough. Use VS snapshot or later-stage snapshots and source-backed spawn/camera contract to expose boss mechanics. Small residual bank5 input/audio clone paths and fixed-bank counterpart gaps need contextual caller/stack checks; compare cloned routines to localize supported entries, not global byte similarity. Mixed record/code gaps near file$2B01/$2DC0 and residual projectile records require code-versus-data boundary inspection; semantics alone are not an extra prerequisite. These need selector/entry/record-boundary investigation rather than repetitive early play, so redirect is appropriate. No failed method is declared exhausted.

Current source readability is pending commentary across the full classified source; structural evidence comments are present, descriptive routine/branch/variable commentary is incomplete. Whole-ROM completion and final editorial acceptance are not claimed.

Toolkit: two confirmed documentation bugs (NES-001 input shape; NES-002 discovery budget parameter); zero suspected bugs/missing features, no blockers. [Persistent report](toolkit-issues.md). Workarounds: input uses buttons array; discovery uses max_instructions. No toolkit edits, no archive/delete/publish/commit. All local evidence/scratch retained; round1 evidence about68MiB,27GiB free at handoff.
