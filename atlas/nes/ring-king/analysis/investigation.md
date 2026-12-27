# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 • pass-001a

No incoming lead IDs. [Static traversal](pass1/walk.py), [region construction](pass1/map1.py), [context roots](pass1/all.json), [replay](scenarios.json), [result history](pass1/steps.jsonl), [verification](pass-001a-verification.json). Scripts use PRG-relative offsets with +16 applied to map/RPC. Use only as historical analysis recipes. The map builder assumes an empty store.

* Vectors verified. Reset $FFDA initializes R6/R7 and enters $C0E7. $C0C4 selects bank 2 for NMI $B900 with matching $C0D2 restoration. Static discover_context from reset/NMI stopped at 2/6 candidates. Observed-assisted $C0E7 hit 1000 with unresolved indirect jump at physical 13300. Supplemented via analysis.decode-based direct branch/call traversal and explicit switch/dispatch contracts. R6 keeps bank 0, R7 selects 1 combat, 2 events/NMI, 3 audio, 4 sprite work, 5 menus. $CAD2 selects by nibbles, $CABF swaps in 5 temporarily. Fixed code uses null A000 where unconstrained. $DE5E/$DE87, $E070/$E079 and $E307 call bank 1 within bout phases. $A075 in bank 4 follows LDA #$11 so BNE skips four explicitly read pointer bytes.
* Pointers sampled via analysis.pointers. Confirmed scene pairs at $C1C5 and bank 2 $B93E via doubled $04AF, ten aligned handlers ending at first handler. Bank 1 $A01C uses bank 0 $837F phase words set through $04AE. $B3D0 masks five bits selecting $9007, and $A81B biases special actions into $909A. Handler families share actor accesses, flag updates, balanced returns and calls. Other dispatch sources and handler bounds in map evidence. Bank 1 $ACE1 equal path enters operand $ACE4 and can read ORA ($60,X), then $ACE6 returns zero/carry clear. Map uses unequal path's complete LDA/RTS as canonical overlapping encoding. No observation of either path asserted.
* Independently supported static helpers include the mirrored +2/-2 actor field transformations at bank 1 $B10D/$B120, cursor resets before increment/decrement in bank 5, arithmetic and scene routines detailed in map evidence. PRG 0 $1460..1FFF exactly matches bank 5 $B460..BFFF including title branches, absolute intra-bank targets, lookup bytes and FF tail. First lone operand classified as copied data. From $1461 complete aligned instructions have the same contract under a hypothetical MMC3 [0,0,6,7] view. Normal use of that alias unresolved. Do not equate to execution in the $8000 window.
* Inspected gap references, local code barriers, tile sequences, numeric scales, FF tails, transfer templates, matched address pairs, sample-like waveforms and CHR layout before annotating. Data groups can combine structures. Precise record divisions, DMC sample lengths and FF purposes unresolved. CHR is PPU pattern storage. No remaining unknown complement.
* Initial trace target 150 frames hit 30s timeout during frame 43. Excluded exploratory state. First input probe used unsupported single-button parameters through startDown (NES-01). Replayed from clean emulator after correcting inputs and bounding context pagination. Final session begins at second boot, line 20 in steps.jsonl. Trace capacity zero intentionally omitted 8,260,935 detail events and dropped zero aggregates over 98 sampled frames. Context records distinguish artificial and natural starts. No final step budget stop. World 1 score cue requires $06E6 incrementing through 40 while $06E5=4, then 1 while $06E5=3. Earlier attempts skipped cue. Verified using winner/pose/award saves from proceed. Progression patches apply before steps in [scenario order](scenarios.json). Unvisited credits have no identified trigger.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical | Code | Data incl. text and image | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 2519 | 5673 | 0 | 0 |
| PRG 1 | 8108 | 84 | 0 | 2986 |
| PRG 2 | 4340 | 3852 | 0 | 1249 |
| PRG 3 | 1263 | 6929 | 0 | 910 |
| PRG 4 | 727 | 7465 | 0 | 531 |
| PRG 5 | 3568 | 4624 | 0 | 1251 |
| PRG 6 | 7235 | 957 | 0 | 2798 |
| PRG 7 | 1268 | 6924 | 0 | 269 |
| CHR 0–7 each | 0 | 8192 | 0 | 0 |
| Total | 29028 | 102060 | 0 | 9994 |

Internal state has 828/828 evidence-bearing regions and 61 labels. 4,649 unique physical fetched instruction starts include 3,201 natural and 3,970 after RAM edits with overlap. Complete structural pass, full commentary and editorial audit pending.
