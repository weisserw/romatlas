# Disassembly progress

At initialization — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized state without baseline or prior leads. No previous phase handoff.

### Pass 001 verified structural handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Physical | Code | Data incl. image | Unknown | Fetched instruction bytes incl. operands |
|---|---:|---:|---:|---:|
| Header |0|16|0|0|
| PRG 0 |7271|921|0|4179|
| PRG 1 |7337|855|0|2814|
| PRG 2 |675|7517|0|163|
| PRG 3 |2119|6073|0|1119|
| CHR 0, 1, 2, 3 each |0|8192|0|0|
| Total |17402|48150|0|8275|

[Internal state](state.json) validated and [exported](../maps/current.json). All 531 regions have structural evidence, 53 labels. [Checkpoint](../maps/pass-001.json) and [generated source](../generated/pass-001/game.asm) passed [byte-identical verification](pass-001-verification.json) against input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7. No prior redirect leads. [Investigation](investigation.md) describes fixed PRG graph, PPU routines and generic data limits. [Scenarios](scenarios.json) cover natural tournament and edited later stages, bonus play, boss and ending with 3998 sampled starts combined. No full natural playthrough. Structural classification complete, commentary and final review pending. Review generic constants at $8D07 and $9BCF when editing adjacent routines. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 commentary active

Input pass-001. No redirect leads consumed or produced in disassembly.

### Round 1 commentary handoff

[Commentary](../commentary/progress.md) completed for all 531 pass-001 regions, no deferred ranges. [Source](../commentary/source/game.asm) rebuilt byte-identically in [fresh verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) refreshed. Maps and prior execution evidence unchanged. [Redirect questions](../commentary/uncertainties.md) include the truncated fly sequence at $B3F2, five world triggers and 2981 bytes of CHR scene structures. Editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 redirect active

Input pass-001 and verified commentary. No preexisting lead IDs. Check fly fragments, CHR records, world triggers and constants.

### Round 1 redirect handoff

Pass-001 and verified full commentary. [Combined findings](redirect/r1/result.md) and [leads](leads.json) R1-CHR, R1-FLY, R1-WORLD and R1-ENV ready for independent review. Propose 2981 Image bytes as embedded Data and refine 309 existing PRG Data bytes. No changes accepted in redirect. Unknown complement empty, prior execution coverage unchanged. Generic constants and record limits documented. No toolkit issues found in this pass ([report](toolkit-issues.md)).

### Round 2 disassembly active

Input pass-001. Review R1-CHR, R1-FLY, R1-WORLD, R1-ENV from redirect/r1/result.md. Preserve round 1 commentary for migration.

### Pass 002 verified structural handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Physical | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|0|0|
| PRG 0 |7271|921|0|0|
| PRG 1 |7337|855|0|0|
| PRG 2 |675|7517|0|0|
| PRG 3 |2119|6073|0|0|
| CHR 0 |0|1893|6299|0|
| CHR 1 |0|83|8109|0|
| CHR 2 |0|226|7966|0|
| CHR 3 |0|779|7413|0|
| Total |17402|18363|29787|0|

Validated [state](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json), 735 regions with evidence, 250 labels. [Generated assembly](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical to input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7.

[Static refinements](dis2/refine.py) at confidence 0.98, PRG [0,1,2,3]. All four [leads](leads.json) verified. Reran [checks](redirect/r1/check.py) and [audio traversal](redirect/r1/audio.py) on pass-001 with identical results. Reviewed [findings](redirect/r1/result.md) against pass-001 commentary and immutable bytes. File intervals half open.

* R1-CHR. [185 scene objects](redirect/r1/chr.json) replace 2981 Image bytes. FindScene uses twice ID plus $0E50, masks and shifts split PPU address and bank in subsequent reads. Zero words stop lists, zero tiles stop packets, and ShowEnding copies $90 bytes for ID 47. Preserve intervening Image including partial cells. Other use possible.
* R1-FLY [13271,13373). SeedPair copies 16. MoveFirst and MoveSecond cycle 6 and 4 per axis. Shorten SecondPairDy to four and separate PairDuplicate, a seven-byte repeat. Split FlyFragments at 13328. The first copy cuts a load and branches into an operand. Three shifted calls and invalid branch destinations defeat the alternate dispatcher interpretation. Keep Data.
* R1-WORLD [7135,7150). Five FE/FF setups plus ProjectTrigger indexing 1,0,2 confirm page/X/Y and CreateEffect inputs. CPX followed by BPL rejects outside $60–DF.
* R1-ENV [28457,28649). Six-bit lengths, nine pointers selected by doubled IDs 0–8 and nine aligned pair sequences. Split EnvelopeDirectory after 18 bytes. Timer decrements FF as a hold, zero duration resets the index. Updated adjacent SoundStreams evidence [28649,31389) for the shared terminator and three generic FF bytes. Traversal establishes structure without proving runtime paths.

All Code entries compared identical to pass-001. Reused [scenarios](scenarios.json) through the ending, 3998 sampled starts covering 8275 bytes including operands with artificial branches. No new fetches or natural reachability claims. No missing progression prerequisite for these static decisions. Further loss-screen timing or repeated play offers no clear classification gain. [Prior review](redirect/r1/result.md) still applies to $8D07, $EC27 and overlapping sprite records. No unknown complement. Structural pass complete. Migrate commentary and review current source before final acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 commentary active

Input pass-002. Carry forward reviewed pass-001 source and address the four verified R1 findings.

### Round 2 commentary on pass-002

Both state and map changed. Preserved [round 1](round-1/commentary/progress.md) intact and prepared a fresh baseline. [Migration checks](commentary-2/revise.py) confirmed unchanged code regions, backing image and layout, reconciled all 185 scene objects against physical ranges and retained every prior unit name. Reviewed current source over [0,65552), all 735 inventory entries, 657 named units in 1004 portions and 8340 instructions. No missing direct targets, undocumented calls, unnamed RAM accesses or deferred ranges. Pass-002 structural classification remains 65552 of 65552 bytes. No new reachability claims.

[Source](../commentary/source/game.asm) now shows WorldTriggers triples and the accepted $60–DF interval, the four-step SecondPairDy limit, duplicate motion bytes and two truncated fly copies. SoundEnvelope uses nine symbolic pointers. TickEnvelope counts down $FF. ShowEnding stages ID 47 in LargePoseData. SpriteRecords explains overlapping geometry. [Unresolved meanings](../commentary/uncertainties.md) include isolated constants, specific sounds and possible dual graphics use. No new structural lead. [Verification](../commentary/verification.json) byte-identical to input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7. [Reading copy](../commentary/reading-after.asm) refreshed. Next phase is redirect. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 redirect active

Input pass-002 and verified current commentary. All four R1 leads verified, none pending.

### Round 2 redirect active

Pass-002, all four leads verified, full current commentary. [Plan](redirect/r2/plan.md).

### Round 2 redirect handoff

[Pass-002 assessment](redirect/r2/result.md) confirms 65552 classified, zero unknown, no proposed or accepted changes. [Lead history](leads.json) retained four verified IDs, no new or updated leads. Indexed aliases and adjacent audio control flow do not justify stronger roles. Existing artificial progression through ending retained. No new execution. Proceed to final editorial audit and verification. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural review and final editorial acceptance complete. [Pass-002](dis2/handoff.md) contains the physical bank counts. [Internal state](state.json) and [current map](../maps/current.json) match the checkpoint SHA256 d8b1b9a88b7473b796d3183176ac6447e17b778d147eb396d35db7f60ee7b3e2 and both validated with the configured binary. The 735 evidence-backed regions partition the physical ROM into 17402 code bytes, 18363 data bytes including the header and 29787 pattern image bytes. The [generated rebuild](pass-002-verification.json) matched the input.

[Round 1](redirect/r1/result.md) produced R1-CHR, R1-FLY, R1-WORLD and R1-ENV. Pass-002 verified all four. [Round 2](redirect/r2/result.md) produced no further actionable leads. [Lead ledger](leads.json) and [investigation](investigation.md) remain local. The [scenarios](scenarios.json) sampled 3998 instruction starts spanning 8275 bytes. Later stages, bonus rooms, boss and ending include RAM edits. This is partial execution evidence. No natural full playthrough or complete hardware compatibility is claimed.

[Final editorial review](../commentary/editorial-audit.md) updated effect defaults, pointer preservation and reset naming on the unchanged map. [Audit](../commentary/audit.json) accepted all 735 regions and 1005 portions of 658 named units. [Verification](../commentary/verification.json) matched the original after editing [source](../commentary/source/game.asm). [Reading copy](../commentary/reading-after.asm) refreshed. [Open meanings](../commentary/uncertainties.md) include isolated constants, sound identities and possible tile reuse. No deferred source ranges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve both rounds' findings and handoffs. Only duplicate round 1 instructions are omitted from the additional Markdown selection. The archive script selects current review and progress records automatically. No archival, cleanup or publication was performed. Final disk check showed 23 GiB available and 6.7 MiB of scratch.
