# Round 2 redirect handoff

Status: **complete**. Attempt analysis/redirect/r2-a/ (method, findings and frontier in its README.md).

## Scope and checkpoint
- Input: pass-002. maps/pass-002.json, maps/current.json and analysis/state.json all have sha256 8516c2a3....
  The ROM is 100.00% classified (262157 / 262160); only the 3 bytes of L-016 are unknown.
- This redirect changed research and lead records only. The map, state, source, input/game.nes and the
  binary are unchanged, so the verification of pass-002 still holds (byte_identical true).
- Work covered:
  - L-016: all 3 bytes.
  - L-017: a fetch check.
  - L-003 and the gameplay checklist: a password-entry run.
- **Proposed bytes are not accepted bytes.** 2 of the 3 unknown bytes are proposed below. Disassembly must
  review them independently.

## Findings

### L-016, split per byte (evidence: r2-a/evidence/stub_tails.txt, rts_refs.txt, jmp_rts_sites.txt, indexed_readers.txt, obs_check.txt)
| Byte | Outcome | Proposed annotation |
|---|---|---|
| bank 12 $8095 ($60, phys 98469) | **ready** | Code, Static, conf ~0.6, context [12,13,14,15]. An unreachable RTS left at the end of an older revision of the shared reset-stub include. Fallback is Padding; generic Data is not supported. |
| fixed $C095 ($EA, phys 114853) | **ready** | Code, Static, conf ~0.65. A NOP before ColdStart that the stub's hard `JMP $C096` skips in this build; in the older layout it was the jump target. |
| bank 12 $86DC ($60 after `JMP EffectsTick`, phys 100076) | **stays unknown** | None. See the rejection review below. |

Constraints that apply to $8095 and $C095:
1. **The stub is shared.** All 8 even 8K banks begin with the same 0x95-byte reset stub, which is pure code
   and ends with an RTS at $x094 and contains `JMP $C096`. What follows it:
   - banks 0, 2, 4, 6 and 10: the bank body, directly;
   - bank 14: `$EA`, then ColdStart;
   - bank 12: `$60`, then fill;
   - bank 8 (the stale older fixed-bank image, L-001): `$60 $EA`, then the old ColdStart (`JSR $E8F8`, operands +1).
2. **The $60 travels with the stub.** It appears at stub+$95 before two unrelated successors (fill in
   bank 12, code in bank 8). So it belongs to the stub/body boundary of the older include, not to the bank-12 fill.
3. **The $60 is not part of the fill.** Bit 5 is set in 0 of the 106 fill bytes at $8096-$80FF; bits 2 and 6
   are each set about 43% of the time. $60 sets bit 5, so it does not come from that fill.
4. **Bank 6 was built separately.** Bank 6 (8K 12/13) makes no fixed-bank reference outside its stub copy,
   which fits a separately built sound bank that kept the older include.
5. **The $EA belongs to the fixed-bank body.** It precedes ColdStart in both the current and the older
   layout. In the older layout (stub, $60, $EA at $C096, ColdStart at $C097), the old include's `JMP $C096`
   lands on the NOP and falls through into ColdStart.
6. **Nothing touches either byte.** Neither has an absolute or indexed reader within 255 bytes below it, a
   JSR/JMP/branch reference, a pointer, or an observed fetch in any session.
7. **The $8095 entry calls do not cover bank 6.** $8095 is the usual body entry in banks 0-3 (JSR $8095 at
   $C0FD and $C277, JMP $8095 at $E6D9), but no such call is made with bank 6 mapped. **No reachability is
   claimed for either byte.**

### L-003 restart code: verified with ordinary joypad input (no RAM edits)
- **Grid.** It reads `4BCD7FGH8JKLMN9PQRST6VWX5Z`: the vowels A, E, I, O, U and Y are drawn as 4, 7, 8, 9, 6 and 5.
- **Monaco code.** `HKVMPJNQFKBWBWBSBPBPB` set RoundIndex $0358=3 and ChampionshipMode $70=8. The screens
  went 21 -> 5 -> 9 -> 17 -> 19 -> 2, ending on "MONACO GRAND PRIX, ROUND 4".
- **Final code.** `CZV8LN4FSLJBFRFSFBFBB` set $0358=$0F and reached "AUSTRALIAN GRAND PRIX, ROUND 16".
- Route: scenarios.json R2A-PASSWORD. Tool: r2-a/tools/type_code.py. Snapshots: r2-a/snapshots/.

### L-018 (new, ready, provenance only)
In that session, 16 Code/Static regions had observed opcode fetches (r2-a/evidence/static_regions_now_fetched.json).
They include State21 entry/decode, parts of bank 4 State09/02, bank 6 menu code, and sound $844A/$8525/$8792.
The observations are in r2a-observed.json.gz.

### L-017: verified (wording only)
There are no fetches inside the caller-less fragments in round 1, r1-a or r2-a. This is absence of
observation, not proof that they are dead. No pointer value was found.

## Leads
- **Consumed:** L-003 (verified), L-017 (verified).
- **Updated:** L-016 (split: 2 ready, 1 residual).
- **Produced:** L-018.
- **Rejected:** none.
- Before-state: r2-a/leads.before-r2a.json.

## Rejection review: L-016 $86DC (bank 12, phys 100076, $60)
- **Candidate claims.**
  - (a) Code: an unreachable RTS left after a tail-call `JMP EffectsTick`, for example from a JSR->JMP edit.
  - (b) Non-code: a stray data or padding byte.
- **Decisive evidence and what it rules out.**
  - No reader, reference, pointer or fetch exists. This rules out a live data role and live code, but does
    not choose between (a) and (b).
  - The ROM has 9 `JMP abs; $60` sites. 8 of them have the $60 as a branch target; $86DC is the only
    unreferenced one. So there is no in-ROM precedent for an orphan RTS after a JMP.
  - The ROM does have an orphan non-code run after a JMP: bank 3 $AB8F-$AB92, `$14 $12 $15 $13`, accepted as
    Data because those bytes are invalid opcodes. That is a weak precedent for (b).
- **Independent constraints considered together.**
  - The sound driver has no second copy. A 6-12 byte context search across the whole file finds nothing, so
    the cross-version comparison that settled $8095 and $C095 is not available here.
  - $86DD is not aligned, so there is no alignment or fill reason.
  - The neighbours are observed code on both sides. That is consistent with both (a) and (b).
  - The driver's 2 other `JMP EffectsTick` tail calls have no RTS after them, so a convention does not
    support the edit-residue story either.
- **Strongest competing interpretation.** Each claim, (a) and (b), is the main competitor of the other and
  is equally supported. The only thing favouring (a) is that the value equals RTS. evidence-policy.md
  explicitly says that "an unreferenced return opcode ... still lacks sufficient structure on its own".
- **Result.** The byte remains materially ambiguous. It could be decided by:
  - a reference to $86DC or $86DB (RTS-trick dispatch);
  - a fetch;
  - another build of the sound driver (none in this ROM).

  No such source is known, so no revised test remains.

## Deferred work (with reasons)
- **Manual-transmission race (R2A-MANUAL).** It only exercises classified, observed driving code. Every
  later-game and ending milestone is already visited: final round, season ending 18, standings, attract demo,
  and now password-restored rounds 4 and 16.
- **Specific layouts of generic data blocks** (screen streams, bank 10/11 tables). They are not
  classification questions: the bytes are already classified, and no consumer evidence beyond round 2 exists.

## Toolkit
No new toolkit issues found (analysis/toolkit-issues.md is unchanged).

## Recommendation
**next: disassembly (L-016 $8095 and $C095 proposals; L-018 provenance upgrade; $86DC stays unknown unless
the reviewer finds otherwise)**

If disassembly accepts both proposals, the ROM is left with 1 unknown byte ($86DC). The next redirect can
reuse the rejection review above on unchanged premises and hand off **terminal incomplete** for that byte.
