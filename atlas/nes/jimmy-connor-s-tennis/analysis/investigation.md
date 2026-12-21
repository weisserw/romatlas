# Investigation ledger

Initial workspace note — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB bank | Code | Data incl. text/padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 1291 | 6901 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 1747 | 6445 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 |
| 14 | 7737 | 455 | 0 |
| 15 | 7775 | 415 | 2 |
| Total | 18550 | 112536 | 2 |

453 internal regions with evidence. No incoming leads. [Baseline](../maps/baseline.json) and [pass-001](../maps/pass-001.json) validated and rebuilt byte-identically with run.py. Map SHA256 7e1e513f09e6dba73a8777bbd7fbd88fe01c018d89af4ff40a5d93362d1db683. ROM SHA256 6837b1fecc615dd445ec5331a52d728da366c16255bfc6cd7f7d36278f1b50cf. Saved state.json and exported maps/current.json. Source review pending.

[Route](scenarios.json) covers title through point, practice, artificial game/set/match and both season results. [Sampled fetches](r1/finalcontexts.json) cover 2798 distinct physical opcode starts across natural and artificial inputs. Aggregate instruction keys include separate artificial entries. Zero detail capacity intentionally discarded 618998 instruction/control events, no aggregate drops. No claim of continuous coverage. See [ledger](investigation.md), [gameplay](gameplay.md) and [issues](toolkit-issues.md), no toolkit issues found.

Only physical $1F09F–$1F0A0 unknown, fixed $F08F–90. Redirect should test split references and overlapping entry feasibility. No additional easy gameplay target to distinguish these bytes.

### Structural review

[r1/cfg.py](r1/cfg.py) records graph seeds and traversal. [r1/build.py](r1/build.py) records decisions and per-interval evidence, retained for inspection only. Structures already applied. Initial analysis.discover_context from inspected reset $FEE1, NMI $C100 and IRQ $FF58 with [0,1,14,15], 500 budget, static only, yielded 47 candidates, 20 refs and no diagnostics. Extended using immutable file and toolkit opcode table, accepted sample roots, ordinary call returns, branch arms and inspected bank transfers. No unsupported opcodes or unreviewed overlaps. UxROM fixed pair 14/15 independent of low slots. $C129 jumps after direct selector 1 to $93A4 for unrolled $0600 to $2007 upload then fixed restore. FE sound stubs select 5 via C009/C014 for six jump vectors. No other direct low transfer sites identified. BIT skip chains $FDE5 and $FE68 consume immediate-load alternatives as operands. Canonical map uses BIT stream and comments for secondary code.

$C052 stores Y/X through $65 for $C04A. $C066 schedules callbacks via $028F queue and $F438. $F1A9 walks four-byte mask/reserved/lo/hi records terminating on FF second field using same trampoline. Reviewed destinations for $C6EB, $CCEA, $EAE4, $ED14 and split $83DA/$83DF sound handlers against channel/input RAM behavior and return paths. Independent code contracts in build.py include paired mode wrappers, arithmetic helpers and fall-through setup routines. These do not assert callers. Large resource intervals checked by bank sampling, instruction-run scan, indexed references, repeated planes and strings, sound fields and adjacency to code/FF tails. Long apparent decodes include repeated $39 staircase bytes, $36 tile numbers and alternating audio events at $154D6. No supported entry or coherent alternative program identified there. Generic Data permits mixed records. Fixed small gaps have indexed references, mask records, text or FF alignment as detailed in map.

Sample aggregation identified 2765 natural physical starts, 33 extra starts only on artificial branch. No sampled root outside the static graph. Context records tag artificial explicitly. Session snapshots are ephemeral. For graph inspection use Python import of cfg then report() so final independent seeds included. Scratch and retained evidence in r1 under 2 MiB, 23 GiB free at handoff.

Residual $1F09F–$1F0A0 contains 20 00 after RTS at $F08E. $F091 is STA $2B,X with JSR callers $C5A2, $C5F3, $CACD, $CB2F and $CF0C. Reading across it as JSR $9500 would consume that STA opcode, then reach an unofficial opcode. No direct absolute data reference found. A two-byte constant or fragment is plausible, but no surrounding repetition, consumer or clear independent alignment yet. Examine PPU address records, pointer construction, aliases and instruction-overlap alternatives. No rejection of a narrower data argument. 

### Round 1 amendment, pass-001b • structural classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All earlier bank counts hold except bank 15 now has 7775 code, 417 data, 0 unknown. Total 18550 code, 112538 data including header and 454 annotated regions overall. No leads pending. [Verified checkpoint](pass-001b-verification.json) and [map](../maps/pass-001b.json) validated and rebuilt byte-identically. Commentary and final audit pending. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.

Reopened $1F09F–$1F0A0 via split immediate pointer, a form missed by direct reference scan. $ED31 loads X/Y = F0/8F and A = 15 hex before JSR EF29. That routine stores Y/X as little-endian pointer, scans to zero and centers characters in a 26-cell buffer. A space at fixed $F08F and terminator at $F090 satisfy both passes exactly, ending at the independent STA entry. Classified Static Text by [blank.py](r1/blank.py). No execution claim for this text.

The previous deferral of later courts was too narrow. [Extended route](r1/more/route) includes two-player name confirmation and an artificial pre-initialization shortcut to Wimbledon, both controllers moving during live play. [Venue](r1/more/wimbledon.png), [court](r1/more/screen.png), [execution](r1/more/finalcontexts.json). At frame 951 the score remained 0–0. A fresh three-frame window across frames 845–847 yielded 1868 physical opcode starts, 158 additional, 2956 combined. All within mapped code. 56214 discarded detail records with capacity zero, no aggregate drops. Retained prior provenance, including Static for code sampled only in this extension. See scenarios.json for buttons and budgets.

## Round 1 redirect complete • pass-001b

[Static investigation](redirect/r1-contracts/result.md) extended channel validation through stream termination and pose pointers through alternate follow-through sequences and occupied pattern reads. Rechecked dispatch targets and sorted physical coverage. All 131088 bytes classified, zero unknown. No additional or updated lead IDs, no changes to map, source, routes or toolkit. No pending research. Final editorial acceptance remains.
