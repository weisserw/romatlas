# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · first disassembly

No assigned leads. Verified [baseline](baseline-verification.json) once and
[pass-001](pass-001-verification.json) against the input. [Progress and bank counts](progress.md).
The coordinator can proceed to commentary and redirect. Two open bytes remain.

- Effective MMC1 PRG slots 0,1,2,3 at power-on and throughout sampled execution.
  Reset calls FF0B for serial reset, writes control 10 via FF19 and PRG zero via
  FF55. This selects linear 32 KiB. Later serial writes at FF2D and FF41 affect
  CHR. Physical PRG offset = CPU minus 7FF0. Vectors at 800A are 8059,8000,FF69.
- Static discovery from these entries stopped conservatively after calls and
  JMP ($0103), 21 instructions. With artificial trace and max_instructions
  10000, 2062 candidates, three diagnostics, no budget stop (first default
  1000 truncated). [r1scan.py](r1scan.py) uses analysis.decode successors
  under the confirmed context. All 5673 starts nonoverlapping, official, no BRK,
  include every accepted natural and artificial fetch. No implicit data traversal.
  Explicit state routing FDD7 doubles A and loads FDF2 pairs, with 01..16
  transitions, state zero a complete alternate rendering loop. Sound dispatcher
  9798 receives commands via 9659 and 971D. Words at 97AB feed handlers with
  consistent stream cursor and channel contracts, including outer entries
  beyond the low command range. C801/C805 use the two descriptor modes for
  paired init and update calls. No claim all values occur in ordinary play.
  Static 8F12 loop and 9474/947F/9487 parallel setters have independent contracts
  recorded in the map. Labels and evidence by region in [state](state.json).
- [r1data](r1data) records gap inspections and consumers by CPU address.
  [check1.py](check1.py) tests the D512 tree from bit zero at D600, producing
  512 terminated messages then 17 remaining bits in the decoder lookahead area.
  Card art directory and $C8B6 scan end with FF at D1A8. The last CHR page
  includes six PPU blocks read through 8796, including licensed text. No
  conflicting code or mapper alias identified. [map1.py](map1.py) documents
  construction from the initial empty map only, do not replay on current state.
  Scratch decoder files regenerate via r1scan.py. Use saved map for continuation.
- [Scenarios](scenarios.json) and sampled hit sets [natural](natural1.json)
  and [artificial](end1.json). Capacity zero discarded all details intentionally.
  No aggregate drops. Initial traced startup timed out, so the full route ran
  with selected transition windows. No reliance on prior trace edges.
- Redirect should test whether either isolated 60 has stronger independent
  support as a return stub or non-code. Physical 24AB (CPU A49B) follows an
  unconditional jump to A456 and precedes A49C. Physical 51B9 (CPU D1A9)
  follows the card list FF and precedes D1AA. Neither is an ordinary successor,
  neither part of the nearby established record. Contrast C809, a dispatch
  target for an immediate return. No fill pattern or decoded caller supports
  these two yet. Review indirect entries and analogous tails. Extra rounds of
  card selection alone offer little discrimination.

| Bank | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 6657 | 1535 | 0 |
| PRG 1 | 4186 | 4005 | 1 |
| PRG 2 | 930 | 7261 | 1 |
| PRG 3 | 143 | 8049 | 0 |
| CHR 0,1,2,3 each | 0 | 8192 | 0 |

## Round 1 redirect

[Exact complement, dispatch audit and rejection review](redirect/r01-tail/review.md).
Both singleton roles remain ambiguous after alternate entry, comparative boundary
and full sprite-list tests. No actionable lead. No new runtime claims.

## Round 2 · Disassembly pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Classification complete under the user's two-byte exception. All 301 earlier
regions (65,550 evidence-backed bytes) are unchanged. The [prior state](pass-001-state.json)
matched pass-001 and the prior current map. Its exact physical complement was
`[[9387,1],[20921,1]]` (offset, length). The user authorized generic Data
of unknown meaning only for these ranges despite unresolved code versus data.
Two unlabeled `map.annotate` entries use Manual provenance and confidence 0.5
to reflect that ambiguity. All 303 regions have evidence notes.

- [0x24AB, 0x24AC) in PRG 1 aliases CPU $A49B after the jump to $A456.
- [0x51B9, 0x51BA) in PRG 2 aliases CPU $D1A9 after the list terminator at $D1A8.

Both aliases use MMC1 slots [0,1,2,3]. [Prior review](redirect/r01-tail/review.md)
could not distinguish an isolated return from a spacer at either byte. No new
reachability claim. Reused the exhausted [scenarios](scenarios.json) and
dispatch checks without new experiments. No [lead IDs](leads.json) pending,
consumed or produced. Execution coverage remains 2,315 observed starts
(4,954 bytes) across sampled natural and artificial routes.

| Physical unit | Code | Other | Classified | Unknown | Static | Observed | Manual |
|---|---:|---:|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 16 | 0 | 0 |
| PRG 0 | 6657 | 1535 | 8192 | 0 | 5091 | 3101 | 0 |
| PRG 1 | 4186 | 4006 | 8192 | 0 | 6832 | 1359 | 1 |
| PRG 2 | 930 | 7262 | 8192 | 0 | 7829 | 362 | 1 |
| PRG 3 | 143 | 8049 | 8192 | 0 | 8060 | 132 | 0 |
| CHR 0–3 each | 0 | 8192 | 8192 | 0 | 8192 | 0 | 0 |
| Total | 11916 | 53636 | 65552 | 0 | 60596 | 4954 | 2 |

Internal validation, save, export and checkpoint validation passed. [State](state.json),
[current](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA-256
`74ae3a4475fa6c083f79d384550fd33dca2669922df0d29ab0712c125e017ffc`.
[Fresh verification](pass-002-verification.json) confirmed a byte-identical rebuild.
[Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off pass-002
for current-source commentary and editorial review.
