# Final acceptance (commentary editorial) handoff

Status: editorial acceptance PASSED. Whole-ROM classification is still INCOMPLETE
(99.99%, 131075/131088 bytes; 13 bytes Unknown = L-010 11 B + L-011 2 B). The bytes are
explained but not classified, and that is the correct terminal state.

## Input
maps/pass-002.json (= maps/current.json, sha256 312151d5...a1), unchanged. input/game.nes
and the toolkit are unchanged; configured binary /root/romatlas/target/release/romatlas.

## Changes (via commentary/tools/annotations.txt + apply.py + review.py)
- Redirect findings: GameMode 6/7 share Mode6_ReturnToTitle and have no natural writer;
  there is no overtime (a tie goes to the title); Mode6_ReturnToTitle, the
  SetupFreeThrowLineup body and ShotRelease_StartDunkCutscene (renamed from
  ShotRelease_SetNonCourtScreen) ran only in artificial runs. The L-010 rationale is at
  Unk_8FA2 and the L-011 rationale at 7:$C261; 7:$C689 notes the stream-0 read trace.
- Editorial fixes: stale names in prose (ApplyVelocity, UpdateBallFollow, TryBlock,
  PlayerState_SetPlay, ZoneToCell, MenuRow); wrong FinishPlayerMove, PlayState_LivePlay and
  ShotRelease header claims; about 60 raw RAM/ROM addresses in prose replaced by symbols.
- review.json editorial_audit = reviewed with notes; commentary/editorial-audit.md written;
  uncertainties.md and commentary/progress.md updated. The pre-pass annotations are kept at
  analysis/round-2/commentary-pre-final/annotations.txt.

## Audit / verification
- `python3 /root/romatlas/scripts/commentary.py audit .` -> ok=true, byte_identical=true,
  reviewed_regions 576, reviewed_units 610, editorial_audit true
  (commentary/audit-result.json). It ran a fresh verification (commentary/verification.json,
  game.asm sha256 daa99e73...) and refreshed commentary/reading-after.asm.
- The audit output has no classification field. Classification incompleteness comes from
  the map: 13 Unknown bytes.

## Not produced
analysis/current-audit.json and analysis/annotations.json: the configured toolkit has no
supported NES command that exports them (CLI map: init/validate/normalize; store:
export/get/...; scripts/commentary.py has no such exporter). They were not fabricated.
Names and explanations live in analysis/state.json and commentary/.

## Remaining gaps
- 13 Unknown bytes (L-010, L-011). Reopen only with a reference, an observed fetch or read,
  or a natural full game (S14) trace.
- Tentative semantics as in commentary/uncertainties.md (states $2C/$2D/$33-$35/$08-$0B,
  ball states, sound byte-code L-007, zones, PossessionFlags bits).
- The audit cannot judge prose quality. Some auto-derived branch labels are mechanical
  but accurate.
- No new toolkit issues. Nothing was archived or published.
