# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No inherited leads or unknown ranges. [Progress](progress.md) records exact map and verification hashes. [Verified checkpoint](pass-001-verification.json) byte-identical. Physical 8 KiB banks (code/data/unknown) 0 through 8 each 0/8192/0, 9 661/7531/0, 10–11 each 0/8192/0, 12 5279/2913/0, 13 6229/1963/0, 14 6175/2017/0, 15 7219/973/0. Header 0/16/0. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Traversal](walk1.py) and [annotations](map1.py) use UxROM 16 KiB page numbers p. Physical offset $10 + p*$4000 + (CPU & $3FFF), p=7 fixed at $C000. Initial static discover_context from $C494 reset/IRQ and $C709 NMI yielded 44 candidates. Observed supplement on the title sample returned 450 candidates with indirect diagnostics. Followed actual decoded flow separately with direct branches/calls and bounded dispatch expansions. Toolkit discovery was a spot check, not the classification rule. $C55E saves Y and indexes identity bytes at $C556 with $D6, writing the matching latch. $C63D calls page 4 $B000. $C648/$C653/$C65E/$D4AA/$D84E select page 6, also selected before fixed exits $F932/$FE99/$FFC0 to $A29E. No inferred alternate window for fixed routines.

All 34 indirect jumps through $83 have paired low/high reads with doubled selectors. The root list records supported word runs. Case bodies share field accesses and common returns or stride loops ($9429 advances 14, $962B advances 18, $A29E advances 21). No assertion every index occurs. A fourth word at $A2C6 would point inside $A3C8 LDA's operand. Rejected this interpretation, as $A2C6 is separately indexed value data. Accepted $193DD–$193DF as a static three-byte slot exit. The same JMP $9429 ends neighbors $93B5, $93FC and $9415 and fits exactly after $93CA's alternate transfer and before dispatched $93D0. No incoming edge asserted. $1C8EE–$1C8F5 is a small low-value tile-like sequence bounded by JMP and the next saving prologue, without sufficient meaning for a name. Standalone routines include $854E input modes, $CF38 ship steering and $D298 nametable clear identical in function to page 6 $800C. Movement readers at $9C0C onward and $EEED onward share directional vectors, signed component arithmetic, backward stream controls, per-slot cursor stores and return conventions. These contracts support static paths beyond sampled execution.

Inspected remaining gaps against decoded references, repeated formats, transitions and possible call/jump byte matches. Apparent calls inside tile planes, five-byte changes, sprite records and formation coordinates conflict with those patterns. Page 0 screen and audio-like material, page 1 music and effects, 2–3 CHR uploads, 4 sprite/title material, 5 timed events, and embedded dispatch/parameter records have specific evidence in the map. Repeating tails after page 6 $BC4E and fixed $FFC2 share motifs to their respective bank/vector boundaries, no precise format claimed. Page 0 first register block resembles page 1, but both fixed APU writers select page 1. Its actual use remains unknown.

[Scenarios and gains](scenarios.json) record 3,401 unique starts versus 11,814 structural starts, no aggregate drops. RAM-assisted coverage is separated in [traversal](walk1.py). No register injection, ROM changes or game compatibility claim. [Toolkit issue NES-01](toolkit-issues.md) unblocked.

## Redirect r1-review

[Handoff](redirect/r1-review/handoff.md) records a corrected alternate music endpoint, independent control checks, isolated roots, x86-like tails, envelope stride and assisted progression. R1-audio ready. No remaining unknown bytes or other actionable structural proposals.

## Round 2 · pass-002

[Lead R1-audio](leads.json) verified statically. The [independent parser](r2/check.py) starts at each directory target and stops on the first stream-ending command, without using next offsets to decide event lengths. See [measurements](r2/results.txt). The fixed player selects page 1, [2,3,14,15]. $F6AD resolves relative offsets from $9200, then consumes tempo and two initial envelopes. $F7xx and $F8xx consume optional duration before pitches, an extension after each high-bit pulse pitch, and a command on bit 3. Commands 1, 6 and FF leave the linear stream. SetPitch indexes twelve semitones per octave. This yields all twelve boundaries and 4,154 valid pitches. Twenty envelope records have a length+1 stride. Reading length samples from offset 2 can share the next header byte or the first FF at 18559. The last tick silences an available channel. No envelope or effect span changed.

Page 0 [0,1,14,15], [272,286) has seven relative words based at $8100, [286,304) is FF and [304,3371) has seven alternate streams. Tested header widths 0,1,2,3. Each found the six adjacent boundaries, but only width 1 has no invalid pitch nibble (5,0,2,2 invalid respectively). Piece three shares all 64 masked pitch values with active piece three at a constant minus-one difference. Across 1,754 pitches and seven terminal commands, the final $08 flag at 3369 requires $FF at 3370, leaving [3371,4112) uniform FF. Page 1 [21008,21032), [21032,21072) and [21072,28237) now separately identify directory, spacer and event streams. No live alternate reader or identical command meanings claimed. No need to retry absent changed evidence.

[Map update](r2/apply.py) preserves all code and unrelated entries. [Verification](pass-002-verification.json) byte-identical. Physical 8 KiB banks code/data/unknown for 0–8 and 10–11 each 0/8192/0, 9 661/7531/0, 12 5279/2913/0, 13 6229/1963/0, 14 6175/2017/0, 15 7219/973/0. Header 0/16/0. Reused 4,009 observed starts from r1-review. No new gameplay or RAM intervention needed to assess the bytes.

## Round 2 redirect · pass-002

[Independent selector and boundary checks](redirect/r2-review/handoff.md) confirm R1-audio. Alternate command families do not uniquely track active pitch masks. No new structural proposal or changed progression route.
