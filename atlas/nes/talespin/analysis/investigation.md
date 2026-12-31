# Investigation ledger

Initial workspace record — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 disassembly — incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal [state](state.json) and [current map](../maps/current.json) validated. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically against SHA-256 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. [Frozen map](../maps/pass-001.json) SHA-256 3e6d44cffc76b9621399adfb43588c57f7f0c77f0ae3dd9378ddfefd9b309d75. [Assembly](../generated/pass-001/game.asm). All 916 regions have evidence, 124 have labels. Full-source commentary pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

8 KiB storage banks. Data includes image pages. Observed counts complete instruction bytes for 2976 unique physical opcode starts from sampled natural and edited routes combined. Static confidence .98, observed 1.0. Counts deduplicated by physical offset.

| Storage | Code | Data | Classified | Unknown | Observed |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 02 | 7239 | 953 | 8192 | 0 | 285 |
| PRG 03 | 63 | 8129 | 8192 | 0 | 0 |
| PRG 04 | 1250 | 6942 | 8192 | 0 | 70 |
| PRG 05 | 2064 | 6128 | 8192 | 0 | 193 |
| PRG 06 | 2239 | 5953 | 8192 | 0 | 1192 |
| PRG 07 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 08 | 859 | 7333 | 8192 | 0 | 136 |
| PRG 09 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 10 | 493 | 7699 | 8192 | 0 | 389 |
| PRG 11 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 12 | 7144 | 1048 | 8192 | 0 | 367 |
| PRG 13 | 7065 | 1127 | 8192 | 0 | 30 |
| PRG 14 | 7285 | 907 | 8192 | 0 | 1726 |
| PRG 15 | 5141 | 3050 | 8191 | 1 | 1676 |
| CHR 00 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Whole image | 40874 | 221285 | 262159 | 1 | 6064 |

No incoming leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record progression and route-specific gains. [Vector probe](pass1/vectors.json), [control flow](pass1/walk.py) and [boundaries](pass1/build.py) support [annotations](pass1/candidates.json). See [investigation](investigation.md) for contracts. Sole residual [0x1F2CB,0x1F2CC), fixed PRG 15 CPU $F2BB. Redirect should test indirect or split-address users of this isolated byte and review mask indexing. Rounded percentage does not imply completion.

### Pass 001 evidence notes

* [rpc.py](pass1/rpc.py) started the configured server, described capabilities, loaded the empty internal map. Reset PC FFE0, validated C000/FFE0/FFE0 via analysis.pointers at physical 0x2000A and analysis.discover_context static budget 100, 98 candidates, no truncation. Boot confirmed the reset and task scheduler. [decode.py](pass1/decode.py) uses the configured toolkit's opcode description for local bounded cross-checks. [walk.py](pass1/walk.py) retains first predecessors in seen, references in refs and effective contexts in ctx. Its i is the 16 KiB MMC1 selector, slot pair 2i,2i+1 while fixed code uses 14,15. $FE48 serializes control $1E. $FF53 selects PRG with temporary sound bank 3 and restoration. Branches/calls within mapped windows propagate to aligned handler interiors. Fixed-to-switched calls use individually checked entrypoints such as $C99D/$C9A5/$C9B4 for selectors 6/1/5. No switchable code writes PRG registers. Sound helper 3:$8047 has an alternate four-store $8000/$8001 sequence for high pointers. Structure follows its stack-preserving read and return contract, no assertion that this path is active or that its writes select a valid foreign bank. Each replicated upper reset stub uses [0,1,2i,2i+1] as possible MMC1 mode 2 entry context. INC $FFE1 restores the fixed end. Shadowed continuation mirrors exactly the fixed reset routine. Actual fetches only proven for final bank.
* $8024 in selectors 1 and 6 synthesizes return to $8027, dispatches on $4E0,X with opposite bit-7 guards. Split arrays separated by $A5 and $80 respectively, repeated defaults and matching handler starts. $8180 default RTS is targeted by repeated entries. Handler families read per-slot state, route via paired low/high indexed loads and indirect JMP, join common exits and call motion, collision and allocation helpers. Split widths checked against first bodies or neighboring tables. Selector 3:$8023 and fixed $C2B5 pull JSR return and index inline words. Four audio and two shop sites terminate fallthrough, their handlers restore consistent audio or shop state. 5:$81EB always branches after loading F8 and storing OAM. False fallthrough would consume sprite directory target $81ED. No overlapping instructions. Standalone static starts in walk.py use local contracts documented in build.py, including 1:$9F9A four unrolled palette copies feeding shared Y loop, 6:$9274 slot scan with two exits, 6:$98CD checked allocation and child setup, and fixed matched PPU, page fill, object, task and bank preservation helpers. Natural callers unknown for those entries.
* Data inspection used typed operands, indexed bases, code boundaries, two-dimensional repetition, palette and pointer layouts. $ED3B and $EE50 establish the repeated tile planes. Selector 4:$8000 and $80DA load parallel spawn columns and $815B expands templates. Selector 5 indexes split sprite directories (some targets point into RAM). Selector 2 mixes stripe, dialogue and price records with alternating uniform rows. Selector 3 audio commands and period/sequence families end before alternating rows. Header bounds give CHR pattern storage, independent of CPU execution. Generic groups include visibly non-instruction constants, bounded repeated binary rows, separators, exceptional page-end constants and unresolved field layouts. Reviewed candidate gaps for conflicting call/store patterns and excluded replicated stubs and executable islands before map.annotate. [log.py](pass1/log.py) records unique physical totals and generates route ledger. Scripts are pass-local historical records, do not rerun writers on later maps.
* Residual $F2BB = $60. Preceding $F2AB/$F2AF/$F2B3/$F2B7 indexed groups form four-byte mask and displacement families. No direct target or contiguous little endian BB F2 word in PRG, no sampled fetch, preceding nibble pair completes the mask symmetry. $F2BC has separate JSR at $C992. A return stub and trailing constant both remain plausible. Distinct from 1:$8180, no default dispatch consumer yet. Redirect can examine split/biased addresses, quadrant domain and independent layout parallels. Arbitrary PC injection would only exercise RTS. No remaining obvious button route targets the byte.

## Round 1 redirect on pass-001

[Exact ledger, hypotheses and rejection review](redirect/r1/review.md) with [shop and boundary checks](redirect/r1/static.txt), [split/stack comparators](redirect/r1/compare.txt) and [boss replay](redirect/r1/boss.py). The shop excludes material E despite an unguarded stage calculation. Quadrant masks and return-stub parallels do not distinguish a trailing constant from code. Sole residual [0x1F2CB,0x1F2CC), no ready leads. No map changes.

## Round 2 disassembly — pass-001 to pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the explicit user batch authorization only. Evidence-backed classification remains 262159 bytes. The sole Manual exception covers 1 byte. Independent physical partition checks on state and export confirmed the entire prior unknown complement was exactly `[[127691,1]]` (decimal offset and length), within the 10-byte limit. Region 917 covers [127691,127692), hex [0x1F2CB,0x1F2CC), fixed PRG 15 at $F2BB with banks [null,null,14,15]. Applied generic Data via map.annotate with zero structural confidence. Meaning and reachability unknown. The [accepted r1 review](redirect/r1/review.md) leaves a trailing constant and standalone RTS plausible. No new research, gameplay, or [leads](leads.json) consumed or produced.

All 916 earlier regions preserved. Pass 001 bank counts above stand except PRG 15 now has 5141 code, 3051 data including 1 Manual, and 0 unknown. Totals are 40874 code (6064 Observed), 90214 data including header and exception, 131072 CHR. No execution gain. Internal validation passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Verification](pass-002-verification.json) validated the map and rebuilt [assembly](../generated/pass-002/game.asm) byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary review pending on pass-002.
