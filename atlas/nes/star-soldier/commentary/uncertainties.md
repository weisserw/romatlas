# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### C1-return · file $2A35, fixed PRG [0,1,2,3]
The $60 after the unconditional sprite tail transfer at $AA22 has no established entry.
See [D1-Return](../analysis/investigation.md). Redirect can compare other terminal
sprite paths with the same calling convention and test for a separate return
via split or synthesized addresses. Adjacency alone leaves a literal possible.

In [ArmBonusLadder and FinishDirectHit](source/game.asm#L4904), fixed PRG 0,
CPU $9AA6–$9AAC, file $1AB6–$1ABC, the nonzero immediate forces a branch
over an unconditional jump to AbsorbTerrainShot. That jump is a coherent
continuation despite the impossible local fallthrough. This gives a concrete
comparison for the coding style around [ChooseExplosionImage](source/game.asm#L7664).
It does not decide whether the isolated byte is another redundant transfer.
Check similar terminal branches, tail calls and any shared synthesized returns
before weighing that possibility against a literal or residual byte. The
comparison is static and makes no claim that either continuation executed.

### Additional semantic limits

- Sprite and terrain roles follow the loaders, pattern arithmetic and collision
  paths. Individual art identities, exact song boundaries, shared movement
  script ends and per-map lengths are uncertain. The uniform bytes before
  the vectors have no established purpose beyond non-code.
- Track ten's initial control read crosses the nine-byte parameter range into
  [SetNoteDuration](source/game.asm#L9343). The $A6 opcode also serves as a
  value under that index. Intent is uncertain. No extra data region inferred.
- The startup preset at CPU RAM $26 has a store with no established later use.
  The PPUDATA helper and combined tile and attribute sibling retain their
  static contracts without a demonstrated caller. Input chords and the
  auxiliary controller line are described through bit tests only.

### Round 2 disposition of C1-return

[R1-return](../analysis/redirect/r1-return/handoff.md) finished the comparison and checked the stack and possible consumers. The tested explosion returned to the sprite caller. No independent entry or data role emerged. File $2A35 is now [Manual Data](source/game.asm#L7674) by user exception alone. A redundant RTS remains possible. No open test or new lead.
