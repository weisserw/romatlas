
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

Validated [state](../state.json), [export](../../maps/current.json) and [pass-002](../../maps/pass-002.json), 735 regions with evidence, 250 labels. [Generated assembly](../../generated/pass-002/game.asm) [verified](../pass-002-verification.json) byte-identical to input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7.

[Static refinements](../dis2/refine.py) at confidence 0.98, PRG [0,1,2,3]. All four [leads](../leads.json) verified. Reran [checks](../redirect/r1/check.py) and [audio traversal](../redirect/r1/audio.py) on pass-001 with identical results. Reviewed [findings](../redirect/r1/result.md) against pass-001 commentary and immutable bytes. File intervals half open.

* R1-CHR. [185 scene objects](../redirect/r1/chr.json) replace 2981 Image bytes. FindScene uses twice ID plus $0E50, masks and shifts split PPU address and bank in subsequent reads. Zero words stop lists, zero tiles stop packets, and ShowEnding copies $90 bytes for ID 47. Preserve intervening Image including partial cells. Other use possible.
* R1-FLY [13271,13373). SeedPair copies 16. MoveFirst and MoveSecond cycle 6 and 4 per axis. Shorten SecondPairDy to four and separate PairDuplicate, a seven-byte repeat. Split FlyFragments at 13328. The first copy cuts a load and branches into an operand. Three shifted calls and invalid branch destinations defeat the alternate dispatcher interpretation. Keep Data.
* R1-WORLD [7135,7150). Five FE/FF setups plus ProjectTrigger indexing 1,0,2 confirm page/X/Y and CreateEffect inputs. CPX followed by BPL rejects outside $60–DF.
* R1-ENV [28457,28649). Six-bit lengths, nine pointers selected by doubled IDs 0–8 and nine aligned pair sequences. Split EnvelopeDirectory after 18 bytes. Timer decrements FF as a hold, zero duration resets the index. Updated adjacent SoundStreams evidence [28649,31389) for the shared terminator and three generic FF bytes. Traversal establishes structure without proving runtime paths.

All Code entries compared identical to pass-001. Reused [scenarios](../scenarios.json) through the ending, 3998 sampled starts covering 8275 bytes including operands with artificial branches. No new fetches or natural reachability claims. No missing progression prerequisite for these static decisions. Further loss-screen timing or repeated play offers no clear classification gain. [Prior review](../redirect/r1/result.md) still applies to $8D07, $EC27 and overlapping sprite records. No unknown complement. Structural pass complete. Migrate commentary and review current source before final acceptance. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.
