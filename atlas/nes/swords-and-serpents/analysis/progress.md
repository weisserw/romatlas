# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized mapper 2 workspace, no baseline or incoming leads.

## D1 — pass-001 verified, classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unique physical bytes from the validated internal state, including the header. Code 30296, other classified 100791. All 493 regions have evidence. Observed opcode starts 2417 covering 4783 instruction bytes. This combines natural and edited trials. Source commentary and editorial review pending.

|8 KiB PRG|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|5050|3142|8192|0|
|10|675|7517|8192|0|
|11|0|8192|8192|0|
|12|3478|4714|8192|0|
|13|5753|2438|8191|1|
|14|7767|425|8192|0|
|15|7573|619|8192|0|

[Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) byte-identical to initialized input. map.validate, map.save, map.export and checkpoint succeeded. [Frozen map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm), [gameplay](gameplay.md), [scenarios](scenarios.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No incoming leads. D1 reached a natural encounter and artificial staircase, dragon and Hall of Fame. Static flow and record checks in [investigation](investigation.md). Only file $1AA03 remains unknown, bank 13 at $A9F3 under [12,13,14,15]. Adjacent equip path tail-jumps to $E09C. The $60 alone cannot establish code. Redirect should check independent return contracts and alternate entry references.

## Round 1 — commentary active

Input pass-001 verified. Coordinator confirmed the unique complement at file $1AA03 and reported the rounded percentage.

C1 finished on unchanged pass-001. [Handoff](../commentary/progress.md) covers 494 entries and 653 units, [verification](../commentary/verification.json) byte-identical. Coordinator checked RenderMap coordinate and visibility sampling, BuildSpriteFrame patch strides and two-bit extraction, BeginEncounter initiative and CheckFloorEvents sentinel, coordinate and tag dispatch in the refreshed reading copy. No incoming classification leads. C1-return and three corrected data roles in [uncertainties](../commentary/uncertainties.md) go to redirect.

## Round 1 — redirect active

Input pass-001 plus C1. Review residual and conflicts in map semantics.

## Round 1 — redirect handoff

Input pass-001 + C1. [R1 review](redirect/r1/review.md) adds stack and comparative evidence to D1's direct flow check. Sole unresolved file [109059,109060), $A9F3 [12,13,14,15]. Unknown remains 1/131088. [Leads](leads.json) return R1-floor, R1-fixed, R1-mixed and R1-locations together for map role/evidence repair. C1-return blocked. Zero new bytes proposed or accepted. State and C1 verification unchanged.

## Round 2 — disassembly active

Input pass-001 and R1-floor, R1-fixed, R1-mixed, R1-locations. Reuse D1 progression evidence and R1 return review.

## D2 — pass-002 verified, classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unique internal map totals are 30296 code and 100791 other classified bytes. All 493 regions retain evidence. [D2 checks and edits](d2/revise.py) via map.load and map.annotate changed labels or evidence in 11 Static data regions only. No changes to IDs, bounds or code views. map.validate, map.save and map.export succeeded. [Map](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm) and [verification](pass-002-verification.json) confirm byte-identical reconstruction. C1 preserved for commentary refresh. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|8 KiB PRG|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|5050|3142|8192|0|
|10|675|7517|8192|0|
|11|0|8192|8192|0|
|12|3478|4714|8192|0|
|13|5753|2438|8191|1|
|14|7767|425|8192|0|
|15|7573|619|8192|0|

[Lead outcomes](leads.json) from independent review of C1 consumers and input bytes under [12,13,14,15] for selector 6, [null,null,14,15] for fixed reads and [6,7,14,15] for selector 3. Each closes on present evidence.

- R1-floor — Verified floor caption directory with contiguous positioned strings, 15 gate rows plus sentinel, six bounded loot lists ending at $B5DF. Accepted all three renames.
- R1-fixed — Replaced two fill descriptions with wall and sprite palette lookups. Anchored mask AND at $EEA8 and seven side entries before $ED66. Selector 7 would index code and is outside the supported table.
- R1-mixed — Verified four action vectors and gate dialog, three stock lists and funds dialog, 16 field vectors and six counted hazard lists. Updated combined descriptions.
- R1-locations — Verified 259 distinct pairs and terminator. Both scans use an eight-bit ordinal. Retained generic sparse suffix after file $FC94.

Reused [D1 scenarios](scenarios.json) including ordinary battle and edited stairs, dragon and Hall of Fame. No new execution claims or trials. Aggregate observed coverage stays 2417 opcode starts and 4783 instruction bytes across natural and edited trials. [R1 review](redirect/r1/review.md) and [comparisons](redirect/r1/report.txt) still apply. File [$1AA03,$1AA04) in bank 13, CPU $A9F3 under [12,13,14,15], has no supported entry or data use. ShowNotice returns through the inherited stack after the tail jump. Other JMP then RTS pairs have separate return entries. Neither replay nor these data corrections distinguish a redundant RTS from residue. C1-return remains blocked pending independent entry, data or layout evidence.

## Round 2 — commentary active

Input verified pass-002, 11 repaired regions, no new byte coverage. Coordinator confirmed and reported the remaining byte.

C2 finished against pass-002, C1 preserved. [Handoff](../commentary/progress.md), [fresh byte-identical verification](../commentary/verification.json). All 494 regions and 653 units reviewed. Coordinator checked gate row tests, loot rejection and carry, and packed event matching through wrap and bit extraction in the reading copy. No new leads.

## Round 2 — redirect active

Input pass-002 and C2. Reassess R1 conclusions in light of D2 fixes and current source.

## Round 2 — redirect handoff, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Pass-002 + C2. [Complement check](redirect/r2/result.txt) confirms 30,296 code and 100,791 other classified. File [$1AA03,$1AA04), CPU $A9F3 bank 13 [12,13,14,15], remains ambiguous. [Rejection review](redirect/r2/review.md) checked the unchanged R1 premises against current stack paths, D2 consumer corrections and one-byte comparisons. [Leads](leads.json) retain C1-return blocked and four verified repairs. No ready leads or revised tests. Zero bytes proposed or accepted. [D1 scenarios](scenarios.json) cover representative progression through the edited ending. No new execution. [C2 verification](../commentary/verification.json) byte-identical. Editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator terminal handoff — incomplete ROM classification

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Accepted [R2](redirect/r2/review.md) after checking [R1 transfer results](redirect/r1/report.txt), instruction boundaries, ItemCommands and UseItem dispatch, the equip tail call, ShowNotice stack restoration and separate discard entry in C2. The comparison group has independent targets in all 16 cases. That supports their separate RTS roles but cannot distinguish a redundant RTS at $1AA03 from incidental residue. No consistent fill pattern, reference or multi-instruction contract supports either classification. The single byte cannot be split further. No useful revised test or ready lead remains. [Lead history](leads.json) records the four verified repairs and C1-return. Reopen only with discriminating evidence or a revised inference.

[Pass-002](pass-002-verification.json) is current. Store and map validation passed. [Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed on 494 regions and 653 units with fresh byte-identical verification and [reading copy](../commentary/reading-after.asm). The [scenarios](scenarios.json) distinguish assisted outcomes from natural play. No toolkit issues found. [Archive options](../archive-options.json) retain both rejection reviews and the C1 handoff. Only superseded copies of instructions are explicitly omitted. No archive or publication performed.

## D3 — pass-003 verified under the user’s batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The batch total includes one Manual fallback. Structural evidence still covers 131087 bytes (30296 code and 100791 other). One byte remains structurally unresolved.

[Independent check and annotation](d3/apply.py) confirmed the sole complement `[[109059,1]]` in the loaded store, current map and frozen pass-002. The user authorized an exception to structural proof for this exact range only, within the ten-byte limit. File [109059,109060) = [$1AA03,$1AA04), PRG bank 13 offset $09F3, CPU [$A9F3,$A9F4) under [12,13,14,15]. [R2](redirect/r2/review.md) found that the equip tail jump returns through the inherited stack and discard enters separately. The lone $60 could be a redundant RTS or residue. No independent entry, read or fill pattern resolves it. [C1-return](leads.json) remains blocked on that evidence. Four verified repairs stand. No new research, gameplay or execution claims. [D1 coverage](scenarios.json) unchanged.

map.annotate added only region 494 as unlabeled generic Data, unknown meaning, Manual provenance and zero confidence. All 493 earlier regions compare equal. Bank 13 now has 5753 code, 2438 proven other and one Manual fallback, 8192 classified and zero unknown. Header and all other banks retain D2 totals above, zero fallback and zero unknown.

map.validate, map.save and map.export passed. Saved state, current map and [pass-003 map](../maps/pass-003.json) are identical. [Fresh checkpoint](pass-003-verification.json) verified [assembly](../generated/pass-003/game.asm) byte-identical to the unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

**Handoff** — Pass-003 replaces the raw gap with Manual Data only. Preserve the uncertainty in commentary and keep the exception distinct from evidence-backed coverage. Historical C2 and R2 remain tied to pass-002.

## Round 3 — commentary handoff accepted

[C3](../commentary/progress.md) reconciled pass-003 with preserved [C2](round-2/commentary/progress.md). Verified 494 reviewed entries and 653 units against physical ranges and checked [fresh verification](../commentary/verification.json). The coordinator followed EquipItem through ShowNotice bank restoration, RollLoot through mask rejection and header carry, and EventRecorded through coordinate splitting, ordinal wrap and flag testing in the reading copy. No pending readability ranges or new leads. R3 is limited to disposition of the existing R2 review under the [authorized exception](manual-fallback.md).

## R3 — pass-003 + accepted C3

[Current map](../maps/current.json) matches pass-003 and covers [0,131088) without gaps or overlaps. The [Manual exception](manual-fallback.md) covers [109059,109060) only. Structural evidence covers 131087 bytes. The [R2 rejection](redirect/r2/review.md) stands. Neither the equip return nor the separate discard entry distinguishes a spare RTS from residue, and no independent entry or data constraint has emerged. [C1-return](leads.json) remains blocked and four repairs remain verified. No ready leads, revised tests, new research or execution claims. R3 proposed and accepted zero bytes.

## Coordinator terminal handoff — pass-003 accepted under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural evidence covers 131087 bytes. The user-authorized [Manual fallback](manual-fallback.md) covers exactly `[[109059,1]]`. The prior ambiguity remains. R3 retained the [R2 rejection](redirect/r2/review.md) and the [lead history](leads.json). No further redirect work was authorized.

The configured binary validated the saved state, current map and pass-003 map. The [checkpoint](pass-003-verification.json), [strict editorial audit](../commentary/audit.json) and [fresh commentary verification](../commentary/verification.json) passed against the unchanged input. All 494 [review entries](../commentary/review.json) match the map. The 653 reviewed units cover all code. See [final review](../commentary/editorial-audit.md) and [reading copy](../commentary/reading-after.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) account for all 25 Markdown files under the archive script's selection rules. Nine additional documents retain the Manual record, redirect work and earlier commentary results. Six omitted documents are old instruction copies. The [game profile evidence](gameplay.md) supports the retained NES description. No archive, cleanup or publication performed.
