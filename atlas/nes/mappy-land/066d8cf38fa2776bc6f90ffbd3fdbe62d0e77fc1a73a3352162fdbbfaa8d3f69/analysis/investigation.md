# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

| Bank | Code | Other data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 1037 | 7155 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7865 | 327 | 8192 | 0 |
| PRG 14 | 8081 | 110 | 8191 | 1 |
| PRG 15 | 7273 | 919 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| Total | 24256 | 139599 | 163855 | 1 |

Physical intervals include the header. Only $1CD71 (PRG 14, CPU $CD61) remains unknown. The rounded percentage is not completion. All 180 classified regions carry Static evidence. Actual execution covered 4572 ROM instruction starts (9555 instruction bytes including operands) across natural and edited scenarios, separate from 11807 structural instructions. No incoming leads. See [investigation](investigation.md), [scenarios and gains](scenarios.json), [verification](pass-001-verification.json) and [toolkit report](toolkit-issues.md). No toolkit issues found.

### Evidence and handoff

- [Discovery](p1/discovery.json) returned 156 candidates, 96 references and zero diagnostics with the explicit reset, IRQ, RAM trampoline destinations and inspected contracts in [discover.py](p1/discover.py). [Control flow](p1/cfg.py) carries the physical bias for the main mapping and the $BB00 sound window separately. [Build](p1/build.py) checks every discovery length and groups static code, splitting barriers and changed views. [Refinement](p1/refine.py) localized the last card terminator at $19D3C by traversing 15 pointers and 26-byte rows and kept uncertain trailing $FF resources generic. Map validation and the [checkpoint](pass-001-verification.json) passed byte-identically. Do not run the initial build over a populated store.
- Reset $FFC0 sets R7=13 before entering $A000. NMI RAM $062D is a JMP installed for $EFBD/$F746. IRQ vector $F064 joins the register-restoring path. MMC3 R6 data swaps leave the upper executable slots intact. $F853 explicitly maps 8/9 around JSR $BB00 and restores 13 before returning. Other fixed-slot code leaves unrelated windows unspecified. No RAM fetch was mapped to a ROM source. The instruction at file $1E00E spans PRG 14/15 and must stay whole.
- Seven indirect jumps use adjacent word records at CPU $BD97, $BF63, $D2F5, $E17E, $E34B, $E839 and $F0E4. Masked/doubled selectors, consistent indexed actor, effect and rendering accesses and coherent branch/return joins support the targets. $D2F5 has nine words between the jump and first handler and all targets consume actor state or tail into actor drawing. No claim that all possible inputs select them. The separate div/mod and multiply loops, flag setter, four-tick object retire routine and mirrored forced subtract entry have local static contracts recorded on their regions. No unofficial instruction, overlapping decode or out-of-window target in the accepted graph.
- PRG 0–7 share $8100 directories and $81F5 stream origins, run-coded tile bytes, packed attributes and stage records. 8–9 contain channel descriptors, streams and driver, 10 has attract duration/input pairs, 11 is uniform, and 12 contains terrain, OAM pairs, settings and text scripts. Direct operands, immediate address setup, consumers and gap patterns are recorded in map evidence. [Reference inspection](p1/refs.py) can be repeated locally. Generic non-code does not assert full table organization. CHR is separate pattern backing.
- Unresolved $1CD71 only. $CD5C pulls twice then jumps to $CE54, skipping this $60. $CD62 is a separately targeted jump. No incoming graph edge or observed root to $CD61. A redundant return after a nonlocal exit is plausible but an isolated byte is insufficient. Redirect should compare related nonlocal exits and branch-label conventions, and test for independently supported return/stack contracts or references. Repeating ordinary stage inputs has little prospect of settling that boundary. No ready leads were pending.
- [Scenarios](scenarios.json) report incremental unique instruction bytes by listed order. Input strings replace all buttons, counts in frames unless specified. Per call 100 million ticks, 60 s, trace detail capacity zero. Initial 180-frame traced probe exceeded time, so title ran without tracing. Traced menu and gameplay windows retained all aggregate roots with no aggregate drops. On s01/s48 the middle Right hold was untraced, on s16/s27 trace only covers Right+A and B. s35 halted after the capture. Each .roots contains the actual contexts, hits and discard counters, with separate artificial flags. Snapshot branches restore before edits. No editorial review performed in this phase.

## R1 redirect · pass-001

[Rejection review and exact complement](redirect/r1-cd61/handoff.md). The mirrored directional blocks start at the obstruction jumps. The preceding returns do not have matching roles. All other JMP followed by $60 sites have independent flow to the return, including the NMI hook. Neither a redundant RTS nor spacer at $1CD71 has discriminating support. No actionable lead.

## Round 2 disassembly · pass-002 · complete under user exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data for at most ten remaining unknown bytes. Rechecking pass-001 found only file [$1CD71,$1CD72), decimal [118129,118130), PRG 14 + $0D61, CPU $CD61. A redundant return and boundary material remain plausible. [Manual fallback](fallback.md) records the sole exception, region 194, meaning unknown. Evidence-backed coverage remains 163,855 bytes.

PRG 14 now has 8,081 code and 111 other bytes. Each PRG bank 0–15 and CHR bank 0–3 has 8,192 classified and zero unknown, header 16 classified and zero unknown. All other bank breakdowns match round 1. Internal totals are 24,256 code and 139,600 other bytes. No leads consumed or produced. Prior observations remain 4,747 starts and 9,917 instruction bytes including artificial scenarios. No new execution.

Validated and saved [state](state.json), exported [current map](../maps/current.json) and [verified pass-002](pass-002-verification.json) byte-identically. Map SHA-256 2f2e5e0a9cb392f4fb3659964dbc283c093e736684ca27099cda3751b9883053. Hand off [generated source](../generated/pass-002/game.asm) for commentary review with the prior editorial work preserved. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · final classification decision, pass-002

The user authorized a batch exception for at most ten remaining bytes. The exact complement was one byte at file offset 118129 ($1CD71), length 1, PRG 14 at CPU $CD61. The preceding jump and the separate obstruction entry leave both a redundant return and a spacer plausible. The [manual fallback](fallback.md) records the sole change to generic Data with unknown meaning. The prior rejection remains valid. No new execution or structural inference supports this assignment. The map now covers all 163,856 bytes, with 163,855 classified from evidence and one by authorization. No further redirect requested.
