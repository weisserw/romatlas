# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 (still valid)

- Fixed-bank calls into $8000-$BFFF without a preceding `ldy #n / jsr SwitchBankSave`
  are labelled as bank-0 targets (the NMI maps bank 0 before RunGameMode). This is an
  assumption for 14 targets that also exist as instruction starts in bank 1. The same
  applies to FindOpenCellAhead reading DirCellOffsets.
- Court cell format (column in bits 0-4, row bits above; second byte ObjCellHi) and zone
  numbering (CourtZone) are read from code; zone semantics are tentative.
- PossessionFlags ($50): bit 3 = team 2 in possession, bit 6 = attacking direction;
  other bits unknown.
- Sound driver byte-code (bank 1 $817F-$8493): command dispatch and channel arrays
  named; exact command semantics not decoded (lead L-007).
- RAM bytes reused between screens (object arrays in intro/menu/ending/half-time) carry
  the in-game name; local comments explain the reuse. State constants are only applied
  in banks 0 and 7 for that reason.
- Data blocks VramStream_* and metasprite records are described by format only.

## Round 2

- Player state constants/handler names (ST_*, PlayerState_*) describe the handler code;
  the basketball meaning is inferred. States $2C, $2D, $33-$35 and $08-$0B keep numbered
  names. States $42-$44 are named "inbound" from round 1, but $43 hands the role-0 player
  of the other team to ST_JUMPBALL_SETUP, so they may be part of the jump-ball restart.
- Ball state names (BALL_*) follow the round-1 handler interpretation; e.g. StartPass
  stores BALL_HELD at pass start, which suggests state 0 also covers "ball attached to a
  player for the throw".
- L-009 fragments are code by structure, reachability unknown; names describe what they
  would do (no caller to confirm intent).
- PatchWinnerPalette writes PpuBuffer-37+X; the exact record position inside VRAM string
  $20 is inferred from the string layout, not traced.
- Unused1E/Unused24/Unused37/PlayerSetup2D are only written and PauseLock only read by
  decoded code; they may be used by code paths not decoded or be leftovers.
- The 16-byte generic block 0:$8BE8 after DirCellOffsets has no reader.
- 13 Unknown bytes (L-010 lone RTS values, L-011 2-byte LDA #imm candidate) stay
  unclassified with per-site notes.

## Final acceptance (round-2 redirect findings applied)

- Fixed-bank calls into $8000-$BFFF: the bank-0 assumption is supported by round-1 runtime
  evidence (analysis/redirect/r1-a1/fixedcalls.txt).
- GameMode 6 and 7 share Mode6_ReturnToTitle and have no natural writer. They look like
  leftovers. Mode6_ReturnToTitle, the SetupFreeThrowLineup body and
  ShotRelease_StartDunkCutscene ran only in artificial RAM-patch scenarios (r2-a1), so their
  game context is inferred from code plus those runs, not from natural play.
- There is no overtime: a tie at the end of period 4 returns to the title (static + r2-a1).
- L-010/L-011 rejection rationale is summarised at Unk_8FA2 and at the 7:$C261 block;
  full review in analysis/handoffs/round-2-redirect.md. A natural full game (S14) is the
  only untried runtime check.
