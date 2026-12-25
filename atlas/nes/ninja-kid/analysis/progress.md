# Disassembly progress

Initial state before round 1 was an initialized workspace without a baseline. See the terminal handoff below for current results.

## Round 1 • disassembly active

Input is initialized workspace, no baseline or incoming leads.

## D1 disassembly • structural pass verified
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

25,786 code and 39,766 data including padding and header. Counts computed by [routes.py](d1/routes.py) over unique internal offsets. Code/data/unknown by physical bank

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |7514|678|0|
| PRG 1 |6609|1583|0|
| PRG 2 |6893|1299|0|
| PRG 3 |4770|3422|0|
| CHR 0,1,2,3 each |0|8192|0|

144/144 regions carry structural evidence, 72 labels, full commentary and editorial review outstanding. Instruction at $9FFE spans physical banks intact. [Audit](investigation.md) and [routes](scenarios.json) include no incoming leads, all five indirect dispatches resolved structurally, 4,376 observed instruction starts covering 8,896 code bytes in selected trace windows. First 2,827 distinct starts from natural routes including [mission](d1/entry.png), remainder additionally observed with RAM edits including [tower](d1/climb.png), [M8](d1/fight.png), [M9](d1/loop.png) and [Game Over](d1/over.png). No additional structural gain from repeated gameplay. No residual unknowns. No natural completion or full compatibility claim.

[Baseline](baseline-verification.json), [initial](pass-001-verification.json), [refined checkpoint](pass-001b-verification.json) verified byte-identical. Refinement only clarified three annotations. [State](state.json), [map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm) validated. No unresolved leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 • commentary active

Input pass-001b, no incoming leads. Structural coverage reported to user.

## Round 1 • commentary handoff

[Full commentary](../commentary/progress.md) complete on pass-001b, 144 reviewed regions and 715 located units, no deferred ranges. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Semantic limits](../commentary/uncertainties.md) include CHR packing, exact item identities and an unlocated caller. No structural leads from this review. Editorial audit reserved for final acceptance.

## Round 1 • redirect active

Input pass-001b and verified commentary. No incoming lead IDs. Check structural and semantic consistency, including the revised boss table interpretation.

## Round 1 • redirect handoff

[Static investigation](redirect/r1/handoff.md) on pass-001b produced R1-names and R1-scenes for independent disassembly review. Contact tests contradict the old color explanation. Decoding scene streams and checking transfer sizes, shared suffixes and metatile references supports more precise resource descriptions. No classification changes. Unknown complement empty. Preserve existing scenario coverage.

## Round 2 • disassembly active

Input pass-001b, R1-names and R1-scenes from [redirect](redirect/r1/handoff.md).

## D2 disassembly • pass-002b
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Independent review](d2/handoff.md) verified R1-names (contact bounds replace incorrect colors) and R1-scenes (8,019 distinct CHR bytes refined, overlaps retained). [Lead outcomes](leads.json). No added classified bytes. All 273 regions have evidence, 183 labels, Static. [Counts](d2/order.py) code/data including padding/unknown by physical bank are header 0/16/0, PRG0 7514/678/0, PRG1 6609/1583/0, PRG2 6893/1299/0, PRG3 4770/3422/0, CHR0–3 each 0/8192/0. Total code 25,786 and data 39,766. [Scenarios](scenarios.json) reused unchanged, 4,376 starts covering 8,896 bytes including artificial runs. No new execution claims or unresolved leads.

[Initial splits](pass-002-verification.json) and [physical order](pass-002b-verification.json) both byte-identical. Validated [state](state.json) and [map](../maps/current.json). Continue full commentary on [pass-002b](../generated/pass-002b/game.asm) using preserved prior source, then editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 • commentary active

Input pass-002b, both R1 leads verified. Carry forward pass-001b commentary by physical identity.

## Round 2 • commentary handoff

Pass-002b [readability complete](../commentary/progress.md) for 273 regions, 852 located units. Prior [round 1 tree](round-1/commentary/) intact. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. R1-names and R1-scenes incorporated including both CHR overlaps and the decoder count correction. No new leads or deferred source ranges. [Semantic limits](../commentary/uncertainties.md) retained. Final editorial audit pending.

## Round 2 • redirect active

Input pass-002b and refreshed commentary. R1 leads resolved, no pending IDs.

## Round 2 • redirect handoff

[Post-copy review](redirect/r2/handoff.md) on pass-002b confirms no residual unknowns. R1 outcomes retained. New R2-buffer lead follows RAM consumers to distinguish music, marker and helper frames, map coordinates and captions within the existing CHR transfer spans. [Bounded checks](redirect/r2/results) confirm claims for independent disassembly review. No new execution or map changes.

## Round 3 • disassembly active

Input pass-002b and R2-buffer from [redirect](redirect/r2/handoff.md).

## D3 disassembly • pass-003
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[R2-buffer verified](d3/handoff.md) and [recorded](leads.json). [Independent checks](d3/results) of the four scene copies establish map coordinates, five sound streams, nine helper frames and five captions within the 707-byte CHR transfer area. Static refinements only. All 302 regions carry evidence, 208 labels. [Scenario coverage](scenarios.json) unchanged at 4,376 observed instruction starts spanning 8,896 bytes including artificial runs. No pending leads or practical new route for these bounds.

Code/data/unknown by physical bank are header 0/16/0, PRG0 7514/678/0, PRG1 6609/1583/0, PRG2 6893/1299/0, PRG3 4770/3422/0, CHR0–3 each 0/8192/0. Total 25,786 code and 39,766 data including 75 Text and 102 Padding bytes. [Internal state](state.json) and [map](../maps/current.json) validated and identical. [Checkpoint](pass-003-verification.json) rebuilt byte for byte. Next is full commentary for [pass-003](../generated/pass-003/game.asm) from preserved earlier commentary, followed by editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 • commentary active

Input pass-003, R2-buffer verified. Carry forward pass-002b review.

## Round 3 • commentary handoff

Pass-003 [current-source commentary](../commentary/progress.md) complete. [Prior tree](round-2/commentary/) intact. 302 regions, 877 located units covering [0, 65552). R2-buffer and the PRG audio correction are reflected in source and [semantic limits](../commentary/uncertainties.md). [Byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) refreshed. No new structural leads or deferred ranges. Final editorial audit pending.

## Round 3 • redirect active

Input pass-003 and refreshed commentary. All earlier leads verified.

## Round 3 • redirect handoff

Pass-003 [review](redirect/r3/handoff.md) verified the current alias offsets and caption pattern context. Unknown complement empty, zero added bytes, all three prior leads verified, no new leads. Two editorial notes on ShowInterlude operation order and the challenge dash. Continue final editorial audit and verification.

## Round 3 • final acceptance active

Pass-003 retained after R3. Address interlude order and caption dash in source and inventory, then audit.

## Final editorial acceptance • pass-003

[Editorial findings](../commentary/editorial-audit.md) incorporated. [Final audit](../commentary/audit.json) passed on 302 regions and 880 located units covering all 65,552 bytes. Rebuilt byte-identically and checked refreshed [reading copy](../commentary/reading-after.asm) against source. No pending editorial issues or new leads. [Semantic limits](../commentary/uncertainties.md) retained.

## Terminal handoff • Ninja Kid • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The [checkpoint](pass-003-verification.json), [portable map](../maps/current.json), internal state and frozen commentary map agree. The 302 contiguous regions include 25,786 code bytes, 39,589 ordinary data bytes, 75 text bytes and 102 padding bytes. See D3 for bank counts. The [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) match within the reading wrapper. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) cover the final source and unchanged input. All 880 review units have checked locations.

All [leads](leads.json) verified. R1-names corrected contact bounds, R1-scenes refined scene transfers and R2-buffer identified roles after transfer. The [R3 review](redirect/r3/handoff.md) and primary checks support stopping here. Stream stops, the unselected quartet and the tower read window bound specific claims. They leave no unresolved code versus data decision. The adjacent pointer helper has a coherent contract without a known caller. See [limits](../commentary/uncertainties.md). The [routes](scenarios.json) cover 8,896 observed code bytes including RAM-assisted play. Victory advanced into map 9. No claim of natural completion or exhaustive execution. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document choices](../archive-options.json) retain the plans, handoffs and prior commentary conclusions in addition to automatic selections. Only duplicate historical phase instructions are marked for omission. See [US title and release evidence](gameplay.md). No archive or publication performed.
