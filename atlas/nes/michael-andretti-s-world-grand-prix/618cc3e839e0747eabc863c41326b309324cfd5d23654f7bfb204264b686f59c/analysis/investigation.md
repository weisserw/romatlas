# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 — structural classification

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Physical section | Code | Non-code | Classified | Unknown |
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
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 6559 | 1633 | 8192 | 0 |
| PRG 12 | 518 | 7674 | 8192 | 0 |
| PRG 13 | 6505 | 1687 | 8192 | 0 |
| PRG 14 | 1143 | 7049 | 8192 | 0 |
| PRG 15 | 5277 | 2915 | 8192 | 0 |
| CHR 0–15, each physical 8 KiB | 0 | 8192 | 8192 | 0 |
| Total | 20002 | 242158 | 262160 | 0 |

All 182 annotated regions have evidence. Sum and adjacency checked on the internal store against [current export](../maps/current.json). No residual unknown ranges. Accepted fetch aggregates cover 3891 unique physical instructions and 8041 bytes, including 7175 natural bytes and 866 additional bytes after edits. Mixed code runs use Static provenance, with exact fetch views retained separately. Trace detail capacity zero intentionally drops detail. No aggregate drops in saved samples. An initial 180-frame fully traced step timed out and was replaced by short trace windows. No lead IDs were pending.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) passed validation and byte-identical rebuild. SHA-256 618cc3e839e0747eabc863c41326b309324cfd5d23654f7bfb204264b686f59c. [Checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json), [investigation](investigation.md) and [NES-01](toolkit-issues.md) document the phase. Structural classification complete subject to independent review. Editorial readability and full-game fidelity remain unverified.

### Evidence and review points

[Classifier](class1.py) holds the exact initial pass recipe (apply only to empty store). [Discovery](discovery1.json) records bank, CPU, visited, candidates, diagnostic count and budget stop per static root, capped at 500 instructions each. Local official-opcode traversal checked every candidate against the conflict-free physical union, following conditionals, jumps, ordinary calls and return continuations. No unofficial opcode or BRK was needed. Switchable slots are left null outside established code windows. The six cross-window calls in the local report require their own context. Two are PRG 13 password calls into PRG 12, four are fixed-bank helpers into a task bank. No context is inferred across arbitrary mapper stores. Each ROM fetch was checked against effective bank and instruction extent. RAM execution is excluded.

Reset $F9C6 installs the RAM IRQ trampoline to $E300, NMI is $FB12. The $FA51 scheduler writes register 7 and calls through $39. Its six tasks pair PRG 11 with $A000 or $B5C6 and PRG 13 with $A000. $A1A9 consumes seventeen eight-byte setup records and pushes encoded addresses minus one from $A28B. All handlers pair with coherent screen initialization or progression, including fixed $C000 and $C1E4. A second four-way RTS switch is at $A091. Pointer values alone were excluded. Secondary static entries include PRG 11 $A6CB (signed adjustment converges on the $A6FC clamp) and $BB6F (save X, bounded object checks and flags), PRG 13 $B0CB and $B556 (RAM-state setter returns), PRG 15 $E18B (mirrored IRQ save/ack and jump to shared exit), $E95E/$E979 (parameter setup into common sprite logic), and $EB01/$EB67/$EB6D/$EB81 (frame delay and palette setup into sibling paths). Their actual selection need not be assumed. Check these contracts during independent review.

Non-code decisions use exact region boundaries in the map. Same-bank indexed operands, paired tile and sprite patterns, command delimiters, arithmetic profiles and maximal uniform tails were checked against candidate code. PRG 0–6 are screen and advice records, 7–9 uniform FF. PRG 10 repeats parameter and phrase bytes, followed by a duplicate of PRG 0 from relative $0FFE. Apparent instruction runs at file $14678 and $149DB are repetitions of the same note-like cells and lack coherent control flow. PRG 12 has long quantized arrays before password code. PRG 14 repeats PRG 4 from relative $198F. Short ambiguous-looking triples at $1B736 and $1B8A4 are indexed row bases consumed at $B6FA and $B868. File $17B61 is one explicitly addressed four-byte sprite, not BRK. Uniform FF tails may include terminators. Data boundaries do not claim exact original organization. Pattern-ROM image classification describes physical PPU storage only.

[Scenario graph](scenarios.json) and compressed context aggregates in traces preserve root identity and branch inputs. Title, select, race and results snapshots are retained locally (results is artificial). PRG 13 $AC0D cycles $05D4 modulo sixteen. $A0CE increments it, $A131 bounds it by $05D5 and $A0EE compares standings. $A51B sets mode 3. At the clean race snapshot, RAM $82=40, $85=03, $05D4=0F 08 and $05B9=00 01 requested postrace handling with a winning comparison. Early drive snapshot failed to transition within its budget. The later race snapshot reached [level 9 round 16](../traces/results.png), [victory](../traces/trophy.png) and [credits](../traces/roll.png). This demonstrates artificial dispatch only. The Australia route is natural. No speculative register edits needed. Next phase should review the connected source, especially mapper context, static-only entries, generic data descriptions and screen/IRQ behavior.
