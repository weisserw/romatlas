# Round 2 - redirect phase handoff (attempt r002-a)

## Status

COMPLETE, with one ready proposal (P-4). Not terminal. The input checkpoint is pass-002
(maps/pass-002.json). The map, state, source, ROM and configured binary are unchanged; this redirect
changed research and lead records only. Classification is still 262153/262160 (7 unknown).

If P-4 is accepted, 262158/262160 bytes are classified and 2 stay unknown ($C1C4-$C1C5). No server was
started, and no scratch was left behind.

Evidence is in analysis/redirect/r002-a/:
- fragment_review.txt: the per-fragment decision.
- population.txt: the base-rate audit output.
- tools/pop.py: reproduces population.txt from input/game.nes and maps/pass-002.json (read-only).

## Attempts and outcomes

1. **L-001 reopened** after the coordinator's critique of the round-2 rejection. The method is materially
   different from round 1: newly combined constraints on unchanged evidence (evidence-policy, "revisit
   reasoning"). The retry record is at the top of fragment_review.txt. Constraints applied:
   - **Contract check.** For each fragment, is the exact instruction the correct terminator or stack
     operation for the enclosing routine? The JSR callers were verified.
   - **Referenced twin.** Does the same exact layout occur elsewhere in this ROM with its reference intact?
   - **Base rates** (population.txt A, H). Of 581 code terminators, the following byte is a control-flow
     target 457 times, a table/vector/observed entry 36 times, data 83 times, and a fragment 5 times. There
     are 50 small Data islands between code: 44 have absolute consumers and 6 are vector blocks. None lacks
     a consumer.
   - **Filler models** (population.txt F):
     - Uniform fill: PRG fills are $00 or tile-map values, so it does not fit.
     - Alignment or reserved space: no fragment's following label is aligned.
     - Deliberate data: there is no consumer.
     None of these predicts the bytes.
   - **Tail-call residue does not apply.** No fragment follows a JMP to a subroutine. The model that fits is
     a removed branch arm or exit label.
2. **Per-fragment decisions:**

| Fragment (phys) | Bytes | Contract | Referenced twin | Decision |
|---|---|---|---|---|
| 2:$9A97 (39591) | 68 pla | The tile is pushed. Sibling arms $9A7E/$9A89/$9A90 start with `pla`. @next needs a balanced stack. `pla` is the only 1-byte "discard" arm. | The sibling arms | **Code** |
| 2:$94C3-$94C4 (38099-38100) | 18 60 clc;rts | Follows `sec;rts` in JSR-called BvJump* (callers 2:$9376/$9973/$99DA/$9993) | TdServiceDirty $DE1B sec;rts / $DE1D clc;rts (referenced) | **Code** (the carry use is not claimed) |
| 7:$EC37 (126023) | 60 rts | Inside TdAnimatePalette $EBC6 (JSR from 7:$DA68). A `jmp @copy` skips only this byte. | 2:$9B6E jmp over the referenced `@return: rts` at $9B71 | **Code** |
| 7:$E058 (122984) | 60 rts | After the rts of TdAirborne (JSR from 7:$DECE) | 5 `rts;rts` pairs whose second rts is a branch target (1:$86D3, 6:$904C, 7:$C94D, 7:$CF4A, 7:$D981) | **Code** (the weakest of the four) |
| 7:$C1C4-$C1C5 (115156-115157) | 58 40 cli;rti | **Fails.** rti is wrong after JSR-called SetMmc1Control. There is no IRQ vector to it, `cli` is used 0 times in code, and the game's IRQ stubs are a bare `rti`. | None | **Unknown** (L-013) |

3. **Other avenues, all deferred:**
   - L-002/L-009 extents for the $D156/$EA1E/$F245/$F5B7 blocks: no count, terminator or consumer bound was
     found in r001-a, and there is no new fact. These are labels only.
   - L-004 (SUPER SLO MO): no reader.
   - L-007: needs uploaded-view support in the toolkit.
   - The rest of L-010 ($FEC3-$FFBB): already generic data.
   - The per-mode RAM roles: commentary-only.
4. **Gameplay:** no distinct milestone is left unvisited (S-R2-01). The ending, cheat, two-player mode and all
   engines have been visited. Another later-opponent race would only repeat engines already seen.

## Leads

- Updated: L-001 is now **ready**, narrowed to 4 fragments (5 bytes). L-002 and L-010 have attempt notes.
- Produced: L-013, blocked ($C1C4-$C1C5).
- Pass record appended in analysis/leads.json.
- Scenario S-R2-01 added to analysis/scenarios.json.

## Ready proposal for disassembly

**P-4 (L-001, +5 bytes).** Use map.annotate to add 4 Code regions with these settings:
- Provenance Static, no label. Never Observed.
- Comment: "unreferenced instruction fragment (source-level dead-code residue); no known reference;
  reachability unknown".
- Evidence: analysis/redirect/r002-a/fragment_review.txt.

| Phys | Length | cpu_address | Context (prg_banks) |
|---|---|---|---|
| 38099 | 2 | $94C3 | [4,5,14,15] |
| 39591 | 1 | $9A97 | [4,5,14,15] |
| 122984 | 1 | $E058 | [null,null,14,15] |
| 126023 | 1 | $EC37 | [null,null,14,15] |

Then run map.validate, rebuild byte-identical and refresh the commentary notes at these 4 places. You can
accept fragments individually. To reject one, you need a filler model that predicts its bytes or a
counterexample of a consumer-less non-code island inside code.

## Rejection review: $C1C4-$C1C5 (L-013), the only remaining unknown if P-4 is accepted

- **Claim:** `58 40` is code: a leftover `cli; rti` interrupt stub.
- **Decisive evidence** (fragment_review.txt, population.txt E):
  - There is no pointer, vector or reader (r001-a/static_audit.txt).
  - The IRQ vector is $C003 (Nmi).
  - The preceding SetMmc1Control is JSR-called, so `rti` is the wrong exit for it.
  - `cli` appears 0 times in classified code.
  - The game's own IRQ stubs (bank $BFF9) are a bare `rti`.
  - The Data claim was withdrawn by L-011 because it rested only on dummy reads.
- **What this rules out:** a contract-correct terminator for the enclosing routine, and a referenced twin.
  These are the two constraints that carry the other four fragments.
- **Strongest competing interpretation:** a stale IRQ stub (code) versus stray non-code bytes. Neither has a
  consumer or a mechanism.
- **Why the inference is insufficient:** a code reading would rest on decode shape alone, which
  evidence-policy calls insufficient. A data reading has no positive support either.
- **Revised test:** a vector, pointer or reader reaching $C1C4, or an external build artefact. No runtime
  test can discriminate.

## Recommendation

Run **another round**: disassembly reviews P-4, then commentary refreshes the 4 notes. After that, the next
redirect would probably be terminal: 2 bytes unknown under the L-013 review, and no actionable avenue
remains.
