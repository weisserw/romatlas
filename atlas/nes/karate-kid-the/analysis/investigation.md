# Investigation ledger

At initialization — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 structural review

Fixed CNROM PRG slots [0,1,2,3], CPU $8000–FFFF = file $0010–800F. Physical header and PPU-only pattern banks follow inspection and 482/464/491/496 distinct aligned 16-byte patterns per CHR bank. Raw baseline verified once. [Scan](dis1/scan.py) replays accepted structural graph via analysis.decode successors, including both branch outcomes, against fetched roots and contracts. Initial analysis.discover_context on reset/NMI reached its 12000 budget, so used independent canonical traversal. No overlapping instruction spans. Only rejected decode at $EC48 is impossible fallthrough after LDA #0, STA $39, BEQ $EC37. Mode table loads confirm data. The three indirect jumps are stage dispatch via $803F/$804F and screen dispatch via $EE9C. Interrupt and reset words, staged setup and update routines, stack-balanced screen returns and $FC43 RTS dispatch through non-FFFF words at $FF22 give 8340 instructions. $83EE, $8401, $EC71 and $EE89 independently fit PPU transfer/flag contracts terminating in RTS. Natural calls unresolved. See [per-range findings](dis1/apply.py). Data reviewed between graph endpoints for direct references, split immediates and repeated formats. Repeated local directory targets, tile arrays, map groups, strides and control sequences across $C2A3–EB06 and audio records $EED3–FA8C support data, without assuming every original subtable boundary. Short $8D07 constants and $9BCF triples retain generic roles. Exact consumers uncertain. No evidence of code conflict.

[Scenarios](scenarios.json) and [game notes](gameplay.md) preserve inputs, RAM branches, selected frames and accepted fetches. 1734 distinct natural tournament starts sampled, 3998 combined with artificial branches, 8275 code bytes including operands. Capacity 0 intentionally drops detail only, no aggregate losses. Initial 120-frame trace timed out at frame 22, excluded. Later runs use short trace windows. Extra loss capture excluded from classification. No previous leads supplied. Further repetition unlikely to change structural coverage. No unknown ranges. Next phase should review behavior and source readability.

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

### Round 1 redirect handoff

Pass-001 and verified full commentary. [Combined findings](redirect/r1/result.md) and [leads](leads.json) R1-CHR, R1-FLY, R1-WORLD and R1-ENV ready for independent review. Propose 2981 Image bytes as embedded Data and refine 309 existing PRG Data bytes. No changes accepted in redirect. Unknown complement empty, prior execution coverage unchanged. Generic constants and record limits documented. No toolkit issues found in this pass ([report](toolkit-issues.md)).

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
