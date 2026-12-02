# r2-a: reachability review of the remaining Static code (pass-002)

Input: analysis/round2/static-code-after-pass-002.txt (40 regions, 631 bytes, never fetched in
natural real play A/B/C). CPU context [0,1,0,1] (NROM-128, fixed). Source: commentary/source/game.asm.
Structural verdict for every item: code (each is a branch target, fallthrough or alternate entry
inside an established routine, or a contiguous decode bounded by established code; no item is
contradicted by any trace; 0 natural fetches outside static instruction starts in A/B/C).
This review only re-checks the REACHABILITY status; it changes no classification.

Categories:
- N  = no static route (no caller/reference; redirect r1-a SF-2/SF-4).
- I  = guarded by a state that is invariant under all direct writers (unreachable in practice).
- G  = ordinary condition-gated tail; the gate is reachable in principle but was not met in A/B/C.
- R  = gated by a natural route recorded in this attempt (see handoff).

| Range | Bytes | Routine / guard | Cat. |
|---|---|---|---|
| $C016-$C072 | 93 | RunPpuQueue / EnqueuePpuTask, no enqueuer (SF-2) | N |
| $C161-$C176 | 22 | CopyToOam alternate entry (SF-4) | N |
| $C1EC-$C1F6 | 11 | DrawScoreField: high-score digit path when Tmp3 bit 0 set | G |
| $C252-$C25B | 10 | PpuBufferCheckSpace overflow abort (buffer index >= $3A; pla/pla) | G (overflow never occurred) |
| $C25D-$C260 | 4 | SubtractPoints entry, only via PpuTaskHandlers (SF-2/SF-4) | N |
| $C273, $C287-$C28A, $C2B2-$C302 | 86 | AddPoints subtract / negative-score cases (only SubtractPoints sets them) | N (follows $C25D) |
| $C36F-$C372 | 4 | UpdateHighScore: player score digit compare when high-score digit is 0 | G |
| $C47B | 1 | DrawMetaspriteExit rts (taken only for a zero OBJ_SIZE nibble) | G (all templates have nonzero size) |
| $C55A-$C55B | 2 | @flipVertical (vertical mirroring of a tile block; no caller sets the flag seen) | G |
| $CA9E-$CAA0 | 3 | IRQ/BRK handler (no IRQ source on NROM, no BRK in code) | I |
| $CBA9-$CBAA | 2 | game-over high-score save, GameModeB branch (`ldy #$07`) | R (2P game B game over, L8) |
| $CC5D-$CC5E | 2 | TitleStateUpdate_buttonPressed | G |
| $CCF1-$CCF2, $CD2D-$CD2E | 4 | wave bonus multiplier capped at 8 (WaveNumber >= 8) | G (bot reached wave 7) |
| $CD93-$CD97 | 5 | enemy bullet 3 lifetime expiry (@killShot) | G |
| $CDC5-$CDD5 | 17 | EnemySlots2+$60 record aligned with the ship: fire shot type $23 | G |
| $CE47-$CE50 | 10 | PlaySoundFromY alternate entry (SF-4) | N |
| $CEE0-$CEE1 | 2 | score field draw for player 2 (`ldx #$F1`) | G |
| $D16C-$D16D | 2 | 2P game, player 2 turn/game-over screen (`ldx #$05`) | R (L8) |
| $D235-$D238 | 4 | menu: Up held moves the cursor back (dec MenuCursor x2) | R (menuup.py, L8) |
| $D331-$D347 | 23 | ScreenGameOverP2 ("GAME OVER" for player 2) | R (L8) |
| $D641-$D654 | 20 | DrawSmartBombs player-2 branch | G |
| $D6A9-$D6B9 | 17 | SweepScoreIndex alternate entry (SF-4) | N |
| $D792-$D79D, $D7A9-$D7B0 | 16 | SteerRecordTowardShip: camera stopped random VX; Y wrap | G (special records) |
| $D7B4-$D7C0 | 13 | SteerRecordTowardShip off-screen return (Obj0620) | R (L7 segment) |
| $D86E-$D8C7 | 89 | SteerObj0540 body (Obj0540 alive) | R (L7 natural route) |
| $D8C8-$D8CC | 5 | SteerObj0540 off-screen VX for sectors 1-2 | G |
| $E1D4-$E1DC | 9 | MutantSteerHorizontal zero-VX path, MutantHoldFlag $A9 only ever written 0 | I |
| $E7CB-$E7CC | 2 | counter wrap ($3C -> $14) | G |
| $E897-$E8CB | 53 | ScoreAreaSwap @showA/@pending, $A1 invariant 0 (SF-3) | I |
| $F8A5-$F8A6, $F8D1-$F8D3 | 5 | SetPulse2SweepVol / SetPulse2AndNote alternate entries (SF-4) | N |
| $F8F2-$F8F3 | 2 | note-period helper: shift result 0 -> `inc Tmp1` | G |
| $F9AB-$F9FF, $FA46-$FA4B | 91 | sound 1 routine + its jump stubs; no requester of sound 1 | N |
| $FDB4-$FDB5 | 2 | triangle volume when MusicPos3 = 0 for songs >= 2 | G |

Totals: N 328 bytes, I 65 bytes, G 238 bytes (sum 631).
None of the G items carries a classification question: each is a short tail of an Observed
routine whose decode is fixed by the surrounding observed instruction stream. Natural fetches
would only upgrade provenance (Static -> Observed). Recording them is optional.

Update (same attempt): R = natural input-only route recorded here (leads L7/L8): 133 bytes
(89 + 13 SteerObj0540/SteerRecordTowardShip; 4 menu Up; 2 + 2 + 23 P2 game over). Remaining G
after L7/L8: 105 bytes, not pursued (provenance only; each needs a specific rare state such as
wave >= 8, PPU buffer overflow, side-pair Y wrap, bullet-3 expiry).
