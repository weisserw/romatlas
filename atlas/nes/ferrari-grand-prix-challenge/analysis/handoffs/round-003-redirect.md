# Round 3 redirect handoff

Status: **done: terminal incomplete** (1 byte unknown). Attempt: analysis/redirect/r3-a (complete).
Only records changed. The map, state, commentary source, ROM and binary are unchanged.

## Scope and checkpoint
- Input: pass-003. maps/pass-003.json == maps/current.json == analysis/state.json, sha256 80af6b78...
  (verified byte-identical in the round-3 disassembly). input/game.nes sha256 0f10d13b... unchanged.
- Classification 100.00% (262159/262160). Proposed this round: 0 bytes. Accepted: n/a.
- Residual: exactly 1 byte, L-019, PRG 8K bank 12 $86DC (16K bank 6 at $8000, context [12,13,14,15]),
  phys 100076 (0x186ec), value $60. Neighbours: `JMP EffectsTick` ($86D9, observed) and SndApplyFade ($86DD, observed).
- Commentary gate met (analysis/handoffs/round-003-commentary.md). Gameplay: all milestones in
  analysis/scenarios.json are visited; the residual is in the sound driver and no gameplay state bears on it,
  so no new runs were made.
- Leads triage: L-019 is the only open lead. No other unknown range exists, and no ready lead remains.

## Findings (analysis/redirect/r3-a/README.md, evidence/corrected_refs.txt)
The coordinator's corrected-inference tests, run once with tools/corrected_refs.py. Targets: $86DC, the
alternate overlapping entry $86DB (`A0 60` = LDY #$60, falling into SndApplyFade), the RTS-trick values
$86DB/$86DA, and the $C6xx alias.
1. **Split lo/hi tables, including RTS-trick values: negative.**
   - 498 ROM reads (abs, abs,X, abs,Y) in classified code were paired at every index 0-255.
   - Near pairs (within 12 instructions, same bank context) gave 1 hit. It is irrelevant: the bank-4
     interleaved table $821D/$821E at index 224 gives $C6DA in context [4,5,14,15], which is fixed bank 14.
   - Pairs of any two read bases in a context that maps bank 12 gave 0 hits.
2. **Immediate-built vectors: negative.**
   - The 4 `#$DA`/`#$DC` immediates are all in bank 4/5 code ($A465, $B558, $B561, $B566). They build $0A/$0B
     pointers with a zero-page high byte. None is paired with `#$86`/`#$C6`.
   - JMP (ind) sites: the sound driver's $810A uses $3A, which is loaded only from SoundDriverCallVectors
     (6 known targets). The other sites use $0E and reach no bank-12 $86xx address by tests 1-2.
3. **Relative branches: negative.**
   - No byte position in bank 12, whatever its classification, decodes as a branch to $86DA, $86DB or $86DC.
     This covers data bytes next to code.
   - No JMP, JSR or JMP () byte triple anywhere in PRG has one of these operands.
   - The only `C6 DC` byte pair (bank 12 $9E3A) is two adjacent pattern-pointer low bytes. Their high bytes
     are $92.
4. **Entry paths: fall-through only.**
   - Of the 17 transfers into $86C8-$86DC, 15 target $86D1 (SndWriteChannel_next), 1 targets $86D3 (SndNextChannel, from $8365) and 1 is the BMI below.
   - $86D9 is entered only by `BMI` at $86D4. It is fetched; $86DA-$86DC are never fetched in the union of
     the round-1, r1-a and r2-a sets.
   - RAM code exits only to fixed $C19D/$C30E: the $0080 image copied from $F7A6 and the $0104 NMI trampoline.
   - No immediate or table builds a $86DB/$86DC vector, so no self-modified or RAM-copied code targets it.

## Rejection review (updated): L-019 $86DC (bank 12, phys 100076, $60)
- **Candidate claims.**
  - (a) Code: an unreachable RTS, or an operand of an alternate entry at $86DB.
  - (b) Non-code: a stray or padding byte.
- **Decisive evidence.**
  - r2-a: analysis/redirect/r2-a/evidence/rts_refs.txt and jmp_rts_sites.txt (8 of 9 `JMP; $60` sites are
    branch targets, this one is not), and indexed_readers.txt (no readers).
  - r3-a: analysis/redirect/r3-a/evidence/corrected_refs.txt (all reference forms above negative; no fetch).
- **What it rules out.** It rules out any static reference: a contiguous word, a split table, an RTS-trick
  value, an immediate pair, a branch from any byte, a JSR/JMP, or a RAM exit. It also rules out an observed
  entry. It does not separate (a) from (b), because a dead byte has no reference under either claim.
- **Independent constraints considered together.**
  - The byte has only one predecessor path, the JMP. That fits an orphan RTS and a stray byte equally.
  - No second build of the sound driver exists (r2-a context search).
  - There is no alignment reason ($86DD).
  - There is a non-code precedent after a JMP (bank 3 $AB8F-$AB92, Data).
  - The other `JMP EffectsTick` tails have no RTS.
- **Strongest competing interpretation.** Each claim, (a) and (b), is the main competitor of the other.
  The only thing favouring (a) is that $60 equals RTS. evidence-policy.md says that is insufficient on its own.
- **Result.** The premises are unchanged. The corrected inference widened the negative scope but found no
  discriminating constraint. No supported proposal and no revised test remains: a fetch cannot occur
  without a reference, and none exists. The byte stays unknown.

## Leads
- L-019 updated: status `blocked`, round-3 redirect attempt appended. No leads added. Pass record appended
  to analysis/leads.json.

## Unresolved questions
- Whether $86DC was ever assembled as an RTS, or emitted as a stray byte, in the original build. Only a
  different build of the sound driver could answer this, and none exists in this ROM.

## Deferred work (with reasons)
- **Runtime probing of $86DC.** Deferred because no reference or entry path exists to exercise. Forcing PC
  there would be artificial execution, which proves no role.
- **Generic split-table scan without a consumer anchor** (arbitrary $DB/$DC and $86 bytes at any
  separation). Deferred because it is not discriminating: it produces unanchored coincidences and no consumer
  could use them. The consumer-anchored scans of test 1 are the meaningful form.
- **Optional L-018 provenance splitting and the manual-transmission race.** These do not affect
  classification (see round-3 disassembly handoff).

## Toolkit
No toolkit issues. analysis/toolkit-issues.md is unchanged.

## Recommendation
**terminal incomplete**: 262159/262160 classified, and L-019 is the sole residual. Final editorial audit and
verification remain for the coordinator.
