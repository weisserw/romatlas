# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- Unknown bytes (L-001): bank 2 $94C3-$94C4 (`clc; rts` after BvJumpStart), $9A97 (`pla` skipped by
  `jmp`), fixed $EC37 (`rts` skipped by `jmp`). Kept raw with notes; no reference found.
- RAM names are static interpretations. Tentative: OnePlayerGame ($18; menu choice 3 and the demo
  clear it, other choices set $FF), RaceStanding ($50/$51), RacePoints/PointsPenalty ($043E/$045E),
  StartMoney0409 ($0409 unit), TitleSelectCount ($0488), TwoPlayerFlag0421, AiParam64/65 roles,
  SvColor ($A1-$A3 dead stores), sound-driver field names (mechanical: envelope phases, command
  classes $8x-$Fx).
- Cutscene ids: 4 = false start, 5 = photo finish, 6 = start-line decision, 8 = series decided
  (wins/losses differ by 3), $0F = ending (observed in round-1 redirect S-R1-04). Result ids 0-3 show the result screen.
- RequestSfx11 ($27 = $91): played on many transitions; exact sound unknown.
- Writes to $4025 (FDS register) at reset and `sta PPUADDR` with $1E in Mode1 setup look like
  leftovers; harmless on NES.
- CheatFlag043A path (bank 3 IntroInput): confirmed at run time with natural input (L-008).
- Many generic data blocks keep one region per gap; labels mark consumer entry points only (L-009).
  Automatic boundary notes list absolute-operand readers only; pointer-based readers (ldx #lo /
  ldy #hi) are named in manual notes where found.
- Top-down map format (blocks, metatiles, terrain codes) is described mechanically; course layout
  tables in bank 5 are not decoded.

## Round 2

- Unknown bytes are now 7: bank 2 $94C3-$94C4, $9A97; fixed $C1C4-$C1C5 ($58 $40, cli;rti), $E058
  ($60, rts), $EC37. All five sit after an rts/jmp with no reference; code fragment versus filler
  has no positive discriminator (L-001 blocked; L-011 withdrew the dummy-read data claim).
- ProgressionScript extent (237 B) is consistent with a full record parse; record semantics beyond
  mode/StageParam (e.g. which StageParam values mean what per mode) are documented only where
  consumers make them clear.
- Remaining tentative items from round 1 are unchanged (RAM roles, sfx $11, sound field names,
  bank 5 formats, AI parameters OppParam64/65).

## Round 3

- pass-003 accepted four of the L-001 fragments as Static code (unreferenced, reachability unknown,
  never observed): 2:$94C3-$94C4 (clc; rts, carry-clear twin of BvJumpStart's exit), 2:$9A97 (pla,
  discard-tile arm in BvDrawWakes), 7:$EC37 (rts skipped by jmp in TdAnimatePalette) and 7:$E058
  (second rts after TdAirborne; weakest, the bank-2 twin BvGravity lacks it). Source labels are
  local (@unreferenced...) and the notes describe the twin idioms; no caller is claimed to use them.
- Only unknown left: 7:$C1C4-$C1C5 ($58 $40, cli; rti), 2 bytes (L-013, blocked). Not code: rti
  is the wrong exit after the JSR-called routine above, no IRQ vector points there, cli unused.
- Other tentative items are unchanged from round 2.

## Round 4 (final acceptance, pass-004)

- 7:$C1C4-$C1C5 (2 bytes, decode as cli; rti) is now kind Data with Manual provenance. This is an
  explicit user-directed fallback for the last residual bytes, not evidence: no reader, jump,
  pointer or vector reaches them, and the code-vs-data question (stale unvectored interrupt-return
  stub vs stray filler) stays open as L-013. The source note says "generic data, meaning unknown";
  no format, consumer or role is claimed. Evidence-backed classification remains 262158/262160 bytes.
- FixedVectorRti note softened from "unused" to "probably never taken" (IRQs stay masked, no
  reachable cli; a BRK would still land there), since nothing proves it is never entered.
- Other tentative items are unchanged from round 3.
