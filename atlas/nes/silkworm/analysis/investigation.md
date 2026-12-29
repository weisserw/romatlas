# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 · Disassembly handoff at pass-001

No incoming leads. No previous attempt to retry. [Scenario captures](scenarios.json), [gameplay contracts](gameplay.md), [counts](r1/counts.md), [internal map](state.json), [verified checkpoint](pass-001-verification.json), [toolkit finding](toolkit-issues.md).

### Root and barrier ledger

See [CFG](r1/scan.py), [additional contracts](r1/extra.py), [gap tests](r1/checkgaps.py) and [annotation logic](r1/build.py). These record the R1 inspection, not a resume script. A script bank b means the 16 KiB pair (2b,2b+1) at $8000 alongside fixed 14,15 at $C000. Physical starts include the header. Lower slots on fixed code left unspecified in structural views, exact contemporaneous contexts in captures. Fixed $F2ED writes five bits to $FFFF. $F2B1 serializes to $8000. Startup $FF80 writes $1E for fixed upper PRG, separate CHR pages. Initial slots [0,1,14,15]. Reset/NMI/IRQ words at 2000A point to FF80/C103/C106 in functional order. Static analysis.discover_context from these three with max_instructions 500, use_observed false showed direct JMP gates to C151/C227. Extended with local traversal on all accepted ROM starts, fixed jump veneer C100–C150 and structurally checked dispatch paths. Only same-pair low references followed, never fixed-to-variable blindly. Specific contracts include C202 sound, CAA8 enemies, CBB6 bosses, CCF3/CD08 continue, D106 title, D11D/D12A transition, D149 ending. No RAM code inferred. $CB93 branches to $CB99 within a store operand on a different alignment. Retain ordinary STA path, no inference of alternate execution beyond target.

The $C7AC frame wait pushes a synthetic return and uses doubled $20 with $C7D1. $CE9A plus $CF1B explains the three resource pairs with page increments 0, $15, $2A. $CF3F has a screen selector and $130 stride. Recurring tile grids, palettes, point lists and uniform tails support grouping by resource area even without proof of every consumer. $D539 uses the object type and pushes an exit. $EA97 and $ED24 use paired loads and matching shot/direction handlers. $ED46 receives absolute delta nibbles. Pair 6/7 uses $0604 and $86FF for arena routines plus $0630/31 from $9F02 for collision row readers. $94B7, $94F1, $9517 and $A42C all feed the common $9419 writer with separate pointer sets. $9D87 mirrors MMC1 control serialization. Pair 8/9 uses doubled sound indices, $8462 masks 31, and ending dispatch starts at $9D00. Pair 10/11 uses the analogous doubled scene and substate indices. Three self-jump slots flank the two scene gates at $9906/$9909. Pair 12/13 uses $0601,X to select handlers in $812D and $8283. Repeated JSR/RTS veneers link to indexed enemy updates, which resume by stacking $0604,X and $0603,X then RTS. $A880 writes the continuation $A8DA. $B7FA has a local back edge and coherent slot motion like its neighbors. $8A09 checks both players through established collision routines. $8193 and $81FA consume four and five bytes via pulled return address, so inline fields are excluded from flow. Extra fixed leaves include palette transfer $F301, BCD score rendering $F88C and RNG tail $F8F7. No naturally reached selector asserted for static roots.

Gap inspection compared literal operands, indexed consumers, surrounding exits, repeated sequences, pointer and sprite layouts, non-instruction patterns and potential instruction runs. [Copy checks](r1/copies.py) and byte equality assertions in extra.py separate partial copies from tables. These remain Static even where matching code elsewhere ran. Fixed F900–FEAE equals pair 12/13 B800–BDAE including inline barriers. Pair 4/5 BB85–BC7F and BC87–BEFF match 8685–877F and 8787–89FF of that same enemy bank. Fixed C7E4–C81A matches 86E4–871A. Exclude clipped instructions. Repeated reset stubs have matching words and control sequences. Pair 6/7 B900 and B943–BA91 retain a continue implementation with operands based $100 lower, including an intervening palette. Pair 10/11 97D2–98BC contains an earlier ending dispatcher based $1C00 higher, its words select matching state routines after translation. These are preserved instruction structures in actual storage aliases, not claims of correct runtime relocation or live calls. Whole-interval table schemas were not assumed for generic data.

### Redirect questions

Review the [exact complement](r1/counts.md). Compare physical 0BB95, 1C7F4 and 1C82A to the clipped enemy operands or opcode. Decide how best to represent incomplete instruction remnants without joining adjacent unrelated bytes. 0BC90–96 interrupts an otherwise exact enemy copy. Test whether it is a shorter overlay record by comparison to graphics tails. 0D526, 1ADF3 and 1F31C–1D are isolated RTS forms. Check for service slot or table topology before classifying. 13D97–9F resembles an older palette-loop tail, compare back edge with the immediately preceding live loop. For 160E9–F1 and 161AF–B4 compare the next routines for shifted or overwritten prefixes. Test whether 1C7EB is a surviving high byte before displaced dispatch words. Missing boundaries and overlap contracts need copy reconstruction, not more wave play. No unresolved lead IDs. Classification incomplete, further commentary and redirect pending.

Both validations and byte comparison passed. R1 count breakdown follows.
ROM classification: 99.99% (262121 / 262160 bytes classified; 39 bytes unknown).

39828 code and 222293 non-code bytes. 937 regions with evidence. 86 labels before commentary.

| Storage | Code | Data incl. images and header | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 24 | 8168 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 24 | 8168 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 1206 | 6978 | 8184 | 8 |
| PRG 6 | 5178 | 3013 | 8191 | 1 |
| PRG 7 | 1174 | 7018 | 8192 | 0 |
| PRG 8 | 1495 | 6697 | 8192 | 0 |
| PRG 9 | 1519 | 6664 | 8183 | 9 |
| PRG 10 | 3307 | 4885 | 8192 | 0 |
| PRG 11 | 326 | 7851 | 8177 | 15 |
| PRG 12 | 4331 | 3861 | 8192 | 0 |
| PRG 13 | 7466 | 725 | 8191 | 1 |
| PRG 14 | 7335 | 854 | 8189 | 3 |
| PRG 15 | 6443 | 1747 | 8190 | 2 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unclassified physical ranges, hex and inclusive

- `0BB95–0BB95`
- `0BC90–0BC96`
- `0D526–0D526`
- `13D97–13D9F`
- `160E9–160F1`
- `161AF–161B4`
- `1ADF3–1ADF3`
- `1C7EB–1C7EB`
- `1C7F4–1C7F4`
- `1C82A–1C82A`
- `1F31C–1F31D`

## R1 · Commentary handoff at pass-001

All classified source reviewed and [verified](../commentary/verification.json). [Inventory](../commentary/review.json) and [scope](../commentary/progress.md) cover all 948 entries. [Boundary questions and source locations](../commentary/uncertainties.md) retain the R1 complement and distinguish the overlapping final boss branch from unknown storage. Compare panel strides and fade-loop endings before inferring any overwritten records. No lead IDs consumed or produced. The 39-byte complement is unchanged.

## R1 redirect • pass-001

[Combined review](redirect/r1-remnants/review.md) and [primary complement](redirect/r1-remnants/proof.txt) supersede the tentative boundaries above. R1-01 through R1-05 propose 35 bytes using overlay periodicity, shifted operands, frame delimiters and independently clipped instructions. R1-06 documents an observed overlapping alignment with no new storage. Four RTS candidates remain inconclusive after the writer, selector and spacing review. No map changes.

## R2 · Disassembly handoff at pass-002, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

39850 code and 222306 non-code bytes. 947 regions with evidence. 91 labels before commentary.

| Storage | Code | Data incl. images and header | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 24 | 8168 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 24 | 8168 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 1206 | 6986 | 8192 | 0 |
| PRG 6 | 5178 | 3013 | 8191 | 1 |
| PRG 7 | 1174 | 7018 | 8192 | 0 |
| PRG 8 | 1495 | 6697 | 8192 | 0 |
| PRG 9 | 1528 | 6664 | 8192 | 0 |
| PRG 10 | 3307 | 4885 | 8192 | 0 |
| PRG 11 | 339 | 7853 | 8192 | 0 |
| PRG 12 | 4331 | 3861 | 8192 | 0 |
| PRG 13 | 7466 | 725 | 8191 | 1 |
| PRG 14 | 7335 | 857 | 8192 | 0 |
| PRG 15 | 6443 | 1747 | 8190 | 2 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unclassified physical ranges, hex and inclusive

- `0D526–0D526`
- `1ADF3–1ADF3`
- `1F31C–1F31D`

The percentage rounds up. Added 22 code and 13 non-code bytes at Static confidence 0.97. No new claim of reachability for these ten regions. Effective MMC1 slots and CPU aliases are in [leads](leads.json). [Independent checks](r2/verify.py) compare the original ROM, [prior comparisons](redirect/r1-remnants/proof.txt), the saved [trace](redirect/r1-remnants/trace.json) and [RAM results](redirect/r1-remnants/results.log). Run python3 -B analysis/r2/verify.py for read-only checks. All six leads verified.

- R1-01. 7 Static Data bytes at 0BC90–96 recur at two $200 intervals and exactly replace the Y conversion between aligned renderer spans.
- R1-02. 3 Static Data bytes at 0BB95, 1C7F4 and 1C82A. The renderer matches leave two high operands and a lone opcode at independently bounded cuts.
- R1-03. 1 Static Data byte at 1C7EB. Applying the four mode vector deltas of +9 to $D0FF predicts the surviving $D1. No extra mode inferred.
- R1-04. 9 Static Code bytes at 13D97–9F match two fade suffixes. The displaced branch now points into another instruction, so no intact loop is inferred.
- R1-05. 13 Static Code and 2 Static Data bytes at 160E9–F1 and 161AF–B4. Pose readers stop at $FF. The shifted jeep jump and matching fade sequence support the intact instructions and two clipped endpoints.
- R1-06. 0 new bytes. Artificial jeep clear fetched the $CB99 overlap, BRK via $C106 and $C227, RTI to $CBA2 and ending $9D00. Updated evidence on regions 788, 553 and 452 while preserving linear views and existing provenance.

The R1-06 result supersedes the previous uncertainty over alternate execution. Accepted starts and edges cover the branch through scene reset in [6,7,14,15], with the ending entry in [8,9,14,15]. Preserve ordinary STA and JSR in commentary and explain the overlap. All connected continuations already have regions. [Scenarios](scenarios.json) and [gameplay](gameplay.md) retained, including both vehicles, later waves, encounters, continue, intermission and terminal scenes. Reused saved gameplay without redundant replay or additional RAM edits. Remaining permutations reuse the same dispatchers.

[Residual review](redirect/r1-remnants/review.md) still applies. The writer table end at $9515, four-way arena selector ending at $ADE2 and palette loop exit at $F30B leave $9516, $ADE3 and $F30C–0D outside established flow. Adjacent independently selected RTS examples make a fill inference unsafe, and the opcode alone cannot establish an extra stub. No new discriminator emerged from the shifted copies or alternate clear. Next review the changed boundaries and overlap in commentary. Redirect should revisit the four positions only with a discriminating layout or caller argument.

Restored pass-001. map.validate, map.save and map.export succeeded. [Checkpoint verification](pass-002-verification.json) confirms byte-identical [generated source](../generated/pass-002/game.asm) against unchanged input 298a16c212d951fddedbf7f57eab5cf96edc645120800f81d414809cbf328d5d. Internal state, current export and [pass-002 map](../maps/pass-002.json) match SHA-256 fa73f4224d5507bdd888f806b07ffa944d351fe1b9c9b356b9e6da3ba854d8a0. [Toolkit issues](toolkit-issues.md) unchanged, one nonblocking controller validation gap NES-01, no suspected or confirmed bugs. 21 GiB free before and after, no scratch output.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized generic Data of unknown meaning for the exact remaining complement only, capped at ten bytes. Two independent checks of pass-002 confirmed physical offset/length pairs `[[54566,1],[110067,1],[127772,2]]` (hex inclusive 0D526, 1ADF3, 1F31C–1F31D). The [prior review](redirect/r2-slots/review.md) could not distinguish return stubs from residue after the writer table, after reward returns or between palette exit and results entry. Used map.annotate for regions 948–950 with Manual provenance and confidence 0.0. Evidence still supports 262156 bytes (39850 code, 222306 non-code). Four bytes count solely by user exception. No new execution or meaning inferred.

All 947 earlier regions unchanged, six leads remain verified, no new research or play. Loaded, validated, saved and exported. [Per-bank counts and conclusions](r3/conclusions.md) record 8192 classified and zero unknown in every PRG and CHR bank, plus all 16 header bytes. PRG 6, 13 and 15 include 1, 1 and 2 fallback bytes respectively. [Pass-003](../maps/pass-003.json) matches state and current export. [Rebuild verification](pass-003-verification.json) passed byte-for-byte. [NES-01](toolkit-issues.md) unchanged. Commentary should preserve the ambiguity in each new region.
