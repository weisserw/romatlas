# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

| Physical section | Code | Data incl. image and text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 1925 | 6266 | 1 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1153 | 7039 | 0 |
| PRG 04 | 293 | 7899 | 0 |
| PRG 05 | 3947 | 4245 | 0 |
| PRG 06 | 3055 | 5137 | 0 |
| PRG 07 | 2899 | 5293 | 0 |
| PRG 08 | 1363 | 6829 | 0 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 6087 | 2105 | 0 |
| PRG 11 | 1338 | 6853 | 1 |
| PRG 12 | 7374 | 814 | 4 |
| PRG 13 | 7218 | 974 | 0 |
| PRG 14 | 6154 | 2038 | 0 |
| PRG 15 | 7376 | 816 | 0 |
| CHR 00–15 each (8 KiB) | 0 | 8192 | 0 |
| Total | 50182 | 211972 | 6 |

All 1,428 regions carry structural evidence. Of 22,726 code instruction starts, 7,309 have contextual fetches covering 15,703 bytes (12,386 natural, 3,317 additional artificial). Other code is static. Scenario gains are unique in ledger order. No incoming leads. Internal validation, exported map validation and byte-identical assembly verification passed. [Baseline](baseline-verification.json), [checkpoint](pass-001-verification.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json). Incomplete. No editorial audit in this phase. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence and limits

[Probe definitions](d1/api.py), [capture helpers](d1/test.py), [stage script](d1/stage.py), [stage outcomes](d1/stage.log) and [remaining stages](d1/stage25.log) support [scenarios](scenarios.json). First process stopped during stage 2 before recording it, completed with stages 2 and 5 from the same snapshot. Other screenshots are named by milestone. Frames without tracing were used for state discrimination. Context records pair a summary and rows of file offset, CPU PC, physical bank indices and hits. Trace detail capacity zero deliberately drops detail. All accepted scenarios have zero aggregate drops. No instruction classification from the stale NMI branch end1/end2. No unsupported port behavior assumed. Effective inputs before frame 873 were neutral because singular button arguments did not set the NES buttons array. All subsequent scenarios explicitly set buttons. No toolkit changes.

[Vector probes](d1/vectors.py) ran bounded static discovery from the three little-endian hardware vectors and inspected bank 0 pointer hypotheses. Reset performs PPU waits, initializes the stack and clears CPU RAM. NMI saves registers and writes PPU state, IRQ acknowledges MMC3 and calls via $9E. [Flow script](d1/graph.py) and [local decoder helper](d1/read.py) extend through direct flows and reviewed handler contracts. [Map recipe](d1/build.py) is historical and assumes the empty initial map. Do not reapply it to a classified store. The helper reads the configured toolkit's 6502 opcode table for lengths. Bank indices 0,2,…,12 identify physical even banks at $8000 with the following odd bank at $A000. $E988 doubles the pair selector, $EA04 writes R6/R7 while keeping mode bits. The reset and observed $010C mode leave banks 14 and 15 fixed, also corroborated by saved fetch contexts. Their map views leave the lower pair unresolved across changes. No direct transfer into a guessed lower bank. $ED8D..$EDC9 save and restore a pair around $8000 vector dispatch. $C000 takes the current pair. Placeholder $8000 targets in pair 6 and the $8032 data base in pair 2 are not handler roots. Entry and inline word lists are bounded by selector contracts, the start of adjacent content and consistent handlers including repeated aliases.

$ED72/$FEDB pop the return address and dispatch through doubled inline selectors. $EA1F and $C810 resume after eight and six bytes respectively. $EAA0/$EAA5 consume the return and call $EAFF with an inline compressed stream. An escape followed by FF ends it. This removes the false $A62D→$F3FF interpretation in pair 3. Reviewed dispatch readers include pair 5 $869C/$8704, two script families reading $56 and returning to common interpreter paths, and IRQ $F65E via $F69E then the $F6A4, $F6B6, $F6E0, $F719 chain. Other static islands include pair 6 $8044/$8078 indexed object velocity operations and $8C63 reward variant. Fixed $CD85, $CF1E follow map indirection, $ECA7 hides OAM entries, $E145 supplies a sprite record, and $F7C1/$F7CD update RAM protection around frame waits. No claim that these all have callers. Graph checks found no conflicting lengths, unknown low-bank direct targets or paths into data after inline barriers. Runtime evidence is independently recorded in the milestone files.

Large data islands were checked against references, local data relationships and adjacent code. $D191 reads stage descriptor words under $E82A selection. Pair 2 $8032 indexes placement lists and $8AC1 onwards contains lookup and repeated sprite tile/attribute forms. Pair 4 $8949 addresses story strings. $F805 switches to pair 4 for $F844 using $3B/$3C set to $9600. Subsequent score patterns give way to coordinate tuples, with no exact end asserted. Pair 5 contains indexed bytecode and repeated records with local pointer directories. $DB2F and $DC64 address credit rows. CHR banks have 335–501 distinct aligned tile patterns per 8 KiB, repeated blank pixels and recurring planes, separate PPU backing. The non-NES residues after pair 0 $BFBC, pair 1 $BFA4 and pair 4 $9540 contain wide immediate or long-address motifs and the bank 3 tail includes a different title field and vector copy patterns. These are Data/Text in the NES view only. Pair 2 $BEE8..$BFFF has irregular bytes, repeated illegal opcodes and no credible dispatch or sustained code. No provenance of the original writer or compressor inferred. [Gap helper](d1/gaps.py) shows the pre-generic complement, with [early inspection](d1/gapcheck.txt) predating the final static additions. Canonical accepted bounds and evidence are in [pass-001](../maps/pass-001.json).

### Open for redirect

No supplied leads to verify or reject. First pass stops after broad representative progression and direct flow. Later stage samples yielded 0–14 new bytes each after castle. The alternate arena yielded 816 and combat 643, with downstream mechanics already covered structurally. Full ordinary play would not directly resolve these isolated fragments. Exact half-open residuals follow. No direct control or data operand selected any of them in the recovered graph. Search indirect entry contracts, shared epilogues, related routine variants or structural skip conventions before inferring an intentional return or branch. Avoid assigning a single-byte RTS from opcode alone.

- $035EB..$035EC, [0,1,14,15] $B5DB between the title loop jump at $B5D8 and apparent pointer words. Determine the true first pointer and whether the extra return fits the loop.
- $18007..$18008, [10,11,14,15] $BFF7 follows JMP $BEFF and precedes eight zero bytes. Check other paths through the $BF4D handlers.
- $18CE9..$18CEA, [12,13,14,15] $8CD9 second RTS after reward logic. Check alternate entries from the $8C34 dispatcher versus a boundary residue.
- $19A62..$19A65, [12,13,14,15] $9A52 JMP $9AEA between the $9A51 shared RTS and $9A55 handler. Branches at $9A5A/$9A61/$9A66 use $9A51. The same operand appears at $9AB5/$9ABF. Compare the state contract of the common target and parallel handlers. This is the strongest static lead but pointer value and alignment alone are insufficient.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

| Physical section | Code | Data incl. image and text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 1925 | 6266 | 1 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1153 | 7039 | 0 |
| PRG 04 | 293 | 7899 | 0 |
| PRG 05 | 3947 | 4245 | 0 |
| PRG 06 | 3055 | 5137 | 0 |
| PRG 07 | 2899 | 5293 | 0 |
| PRG 08 | 1363 | 6829 | 0 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 6087 | 2105 | 0 |
| PRG 11 | 1338 | 6853 | 1 |
| PRG 12 | 7377 | 814 | 1 |
| PRG 13 | 7218 | 974 | 0 |
| PRG 14 | 6154 | 2038 | 0 |
| PRG 15 | 7376 | 816 | 0 |
| CHR 00–15 each (8 KiB) | 0 | 8192 | 0 |
| Total | 50185 | 211972 | 3 |

Incomplete. Both [leads](leads.json) verified against pass-001. [Static checks](d2/pass.py) and [results](d2/check) verify the previous regions except the evidence change below. All 1,429 regions have evidence.

- **push-transfer** adds Static Code region 1429 at $19A62..$19A65 exclusive, [12,13,14,15] $9A52. $92A7 loads X=$60, stepping by −$30 through zero. $ED72 removes the nested return while retaining the slot dispatch return. $9AEA needs only that return and a slot to clear the speed fraction, complement sign and set the column offset to 1 or 15. It preserves X and returns at $9AFE in both cases. Both $9AB5 and $9ABF match the entire transfer and its destination within this phase. Branches to $9A51 and phase word 5 at file 103124 selecting $9A55 independently bracket the gap. No competing data access or local table format, and accidental padding would reproduce the exact local operation. The phase selector actually skips this transfer. No execution claim.
- **finish-pose-evidence** corrects only region 158, file 47481..47506 exclusive [4,5,14,15]. $B90D starts Y at zero, $B915 indexes $B969, $AEF9 stacks and restores Y and $EC70 leaves it alone. $B925 stops at 24. The trailing $0C matches $B934 before the next routine begins at $B982. No 25th read inferred. [6,7,14,15] $B95A builds a payload pointer to the other $B969, file 63865. Region 6 remains valid. See [c2](c2), [c3](c3), [c6](c6), [c7](c7). Neither finding needs replay absent conflicting evidence.

Reused [scenarios](scenarios.json) from normal opening through edited stages, arena, ending and credits plus [r1a](redirect/r1a/review.md) bonus shot, map and final encounter including incomplete graphics. No fresh play or debugger edits. Each redirect capture checked against mapped instruction starts, with zero aggregate drops. Combined physical fetch coverage 8,144 of 22,727 starts, 17,511 bytes (12,386 natural and 5,125 additional artificial). Map Observed annotations retain d1's 15,703 bytes. Added trace coverage lies within established code.

Three isolated $60 bytes remain unresolved per [r1a comparisons](redirect/r1a/checked). $035EB [0,1,14,15] $B5DB precedes the indexed title directory after an unconditional loop. $18007 [10,11,14,15] $BFF7 lies after the motion loop jump and outside the zero run. $18CE9 [12,13,14,15] $8CD9 follows a complete reward return before cleanup. In each case a spare return and boundary residue remain plausible. No distinctive operation, data pattern or selector separates them. Ordinary gameplay, forced returns and repeat pointer scans offer no discriminating test. Next review current source including transfer and pose evidence, then redirect if a separate entry or layout constraint emerges.

Internal and export validation passed. [Checkpoint](pass-002-verification.json) confirms byte-identical [assembly](../generated/pass-002/game.asm). [State](state.json), [current](../maps/current.json) and [frozen](../maps/pass-002.json) SHA256 993fa69f1716ef8883b7114ac38ae5c9dbc70ec2f83ab8e23f8add519fd18b07. 23 GiB free before and after, no scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Resumed the round 2 terminal handoff. Before writes, the physical complement of the identical state, current map and pass-002 was exactly `[[13803,1],[98311,1],[101609,1]]` in decimal. The user authorized only these three bytes as generic Data of unknown meaning despite unresolved code versus data ambiguity. Stop on mismatch, more than ten bytes or blocker and skip annotation if zero. All checks passed. Added Manual regions 1430–1432 through map.annotate with neutral confidence 0.5. [Round 2 review](redirect/r2a/review.md) still applies. Spare RTS and boundary residue remain plausible at each $60. Completion relies on this exception. No new structural or execution evidence.

| File | PRG bank | CPU | Effective banks | Prior boundary |
|---|---|---|---|---|
| $035EB | 1 | $B5DB | 0,1,14,15 | Before title directory |
| $18007 | 11 | $BFF7 | 10,11,14,15 | After motion loop jump |
| $18CE9 | 12 | $8CD9 | 12,13,14,15 | After reward return |

Header 16/0 classified/unknown. PRG 00–15 and CHR 00–15 each 8192/0. Total 50,185 code and 211,975 non-code. All 1,429 prior regions unchanged. Both [leads](leads.json) remain verified. No new research or gameplay. Prior [execution](scenarios.json) remains 17,511 bytes including edited routes.

Store and export validated. [Checkpoint](pass-003-verification.json) rebuilt [source](../generated/pass-003/game.asm) byte-identically. [State](state.json), [current](../maps/current.json) and [frozen](../maps/pass-003.json) SHA256 64cb37c58e18f476816ef939d1f0ac2d114d28aae4932584a6c4352e2c2e5c06. 23 GiB free before and after, no scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off pass-003 for commentary and editorial verification.
