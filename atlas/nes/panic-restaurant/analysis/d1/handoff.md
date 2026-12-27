
## Round 1 disassembly, incomplete

[Baseline](../baseline-verification.json) and [pass-001](../pass-001-verification.json) validated and rebuilt byte-identically. map.validate, save to analysis/state.json, export to maps/current.json succeeded. Map SHA-256 82e17ce947c46359595b9bf7aa7b89839a4a5fb92fc71638f1fa9cdc83c98ebb. Input still matches workspace identity. No pre-existing leads or attempted redirect IDs. Full commentary and editorial audit pending. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

Evidence in analysis/d1. Vector-only analysis.discover_context with rpc.py entries, budget 1000, use_observed false gave 44 candidates, no diagnostics, stopping conservatively around mapper changes. The fixed vectors point to $FA53/$FF70/$F204. Reset clears RAM and sets PPU, NMI and IRQ save registers before hardware work. Broader graph.py traversal merges all sampled contextual ROM instructions and bounded static paths. paths.tsv gives physical file offset, CPU alias and one predecessor file offset or seed type in hex. Script indices for PRG exclude the header, add $10 for physical. build.py describes annotation construction on empty initial state, do not reapply over existing map.

The two indirect dispatchers at $F859 and $F236 consume the caller return and index inline words. Contiguous entries terminate at adjacent code or distinct fields. The primary mode table has 23 handlers, the object table at file $14CD6 has 95 entries before $8D84. $F99F writes X as MMC3 selector then A as effective bank with mode preserved. Physical bank 10 usually pairs with 11, but $99E9 replaces $A000 with bank 6 before stubs jump there. Bank 0 audio uses bank 1 and restores slots. $BFFF and $9FFF boundaries require individual inspection, including the JSR spanning 10/11. Static views keep unspecified slots null. Data inspection included operand references, contiguous record and tile patterns and scans for competing executable sequences. No universal table shape asserted for mixed records.

Contract roots include bank 0's zero-and-store branch into the preceding audio loop, bank 3 result selectors, bank 9 repeated motion integrations, bank 10's four direction-specific four-byte record scans with $FF sentinel, and the bank 11 wrapper restoring X before the object tail. Fixed-bank helpers include two-byte negate, indexed low-byte addition with carry, eight-round multiply and fixed-point divide, paired effect flag updates, sprite setup, and controller-driven stage/room selection with its own inline dispatch. These establish structural code only. The BCS at bank 6 $B0A1 points into INC's operand. The map follows the linear INC path, with no claim for an alternate instruction view. Three BNE instructions after loading nonzero sprite IDs skip pairs $2A $2C, held unresolved. $E892 follows a known nonzero immediate and branches over tile data.

[Scenario ledger](../scenarios.json), [game notes](../gameplay.md), [step summaries](steps.log), [gains](gains.txt) and per-route JSON roots in d1. Route strings are play.py arguments, use a fresh server and unique output names when replaying. @ imports a local same-build snapshot, ! exports, + address=value edits internal RAM in hex, plain decimal counts hold the listed buttons for that many frames, bare count releases all. Each segment replaces held buttons including on restore. Limit 30 million operations and 60 s per call. t enables tracing until c collects paged contexts. Capacity zero intentionally drops all instruction details, no aggregate losses. A separate startup 180-frame traced attempt hit timeout and was discarded. The first menu session reached frames 360/600/728/856 with slots [4,9,14,15] switching to [4,2,14,15] at 856. Normal reached 996/1124/1139 with [4,2,14,15] then 1159 with [4,13,14,15]. Other endpoint banks in steps.log, full fetch contexts in JSON. gains.txt columns give sampled ROM instruction addresses then incremental union in ledger order. Earlier captures with reused prefixes were replaced during exploration, use the preserved route and named snapshots. Natural street and jump/attack variants, later bosses, both bonus mechanics, stage clear and credits covered. Corruption on state $16 makes it unsuitable for ending evidence. State $0D from ordinary street play plus slide timer edits gave a legible final message. The next gains are mostly structural, since repeating play will not settle alternate code fragments.

Redirect opportunities in physical offsets, no inherited lead IDs. Compare $0F034, $10AFF, $13702, $19BE1, $1ADCA against the accepted actor and interrupt code via alignment of RAM operands, local jumps and repeated routine boundaries. These look like overlapping versions with displaced absolute calls, so the effective CPU slot and surviving fragment endpoints need independent reconstruction before normal graph following. $1FB8B appears to duplicate the live sound wrapper with shifted addresses and incomplete edges. Compare $1FF50 mapper writes similarly. $0BDFC and $17D50 include short code-like fragments between repeated fields. Distinguish torn edges from intact functions. Single returns and tiny pairs remain uncertain where no independent extent or entry is evident. Also review room list and CHR references in commentary. No claim of terminal exhaustion.
ROM classification: 93.30% (244593 / 262160 bytes classified; 17567 bytes unknown).

52146 code and 192447 data bytes. All 1173 annotations include evidence. 68 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4374 | 3815 | 3 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 7680 | 512 |
| PRG 6 | 7462 | 724 | 6 |
| PRG 7 | 0 | 4370 | 3822 |
| PRG 8 | 485 | 2314 | 5393 |
| PRG 9 | 4601 | 2218 | 1373 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 5738 | 1750 | 704 |
| PRG 12 | 2432 | 4865 | 895 |
| PRG 13 | 2562 | 952 | 4678 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 5974 | 2037 | 181 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 07E28–07E2B (3)
- 0BDFC–0BFFC (512)
- 0DB5C–0DB5E (2)
- 0DC0D–0DC0F (2)
- 0DCBE–0DCC0 (2)
- 0F034–0FF22 (3822)
- 10AFF–12010 (5393)
- 1334C–1334F (3)
- 136CF–136D3 (4)
- 13702–13C58 (1366)
- 17D50–18010 (704)
- 195C2–195C3 (1)
- 19BE1–19F5F (894)
- 1ADCA–1C010 (4678)
- 1FB8B–1FC10 (133)
- 1FF50–1FF80 (48)

Sampled 5132 unique ROM opcode addresses including 3837 ordinary and 1295 additional artificial. Static paths carry no reachability claim.
