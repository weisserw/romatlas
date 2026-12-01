# Round 3 commentary handoff

Status: COMPLETE for current-source readability on pass-003.  Editorial audit (final
acceptance) not run, by design; whole-ROM classification is a separate gate.

## Scope / baseline
- maps/current.json == maps/pass-003.json (sha256 5d50f0ad...) differed from the round-2
  baseline, so the whole round-2 phase dir was moved to analysis/round-2/commentary (+ tools in
  analysis/round-2/tools); fresh `commentary.py prepare` (1314 scaffold entries, byte-identical).
- Build: analysis/tools/commentary/annotate.py `build` (before/ + commentary/annotations.txt ->
  source/game.asm); review.py refreshes review.json.  Edit annotations, rebuild, verify.

## Carried vs new
- Carried: all round-2 labels/symbols/headers/notes (bank:CPU / physical keys).  Old vs new
  before/ instruction streams identical; changes were 47 NtPage* splits + bank 14 provenance
  splits (R2-1), which only add "(Observed/Static code from ...)" markers.
- Rewritten: banks 0-5 screen notes (one per page group, consumers named; stale "not split",
  "$A000 ROOKIE defense" and "$B400 team select" wording removed); page-loader headers name
  their NtPage (two wrong bank numbers fixed).
- New: R2-2 OfferRobotUpgrade purchase (SPEND $30,000..., funds in units of 100 dollars, YES =
  left/choice 2, -300 units, QbCondition -> 5, < 3 = smoking; observed only in RAM-patched r2-a
  e9); R2-3 BehaviorScripts $F2 run = placeholder entries for unproduced ids $97-$EF + stumble
  id $F0 (writer domain listed); R2-4 headers for the 22 unreferenced islands (743 B),
  mechanical, "reachability unresolved", not dead; $92FB documented as sfx effect-2 handler.
- Defects fixed: SetPpuAddrHiddenNametable (was ...Visible...), SubtractAFromPtr07 (was
  Subtract16FromPtr07 with a wrong formula), SelectOfTwo Left/Right, *_Unreferenced tails.

## Readability assessment
All classified code has named, commented routine entries (602 explicit labels, 842 header
lines, `todo` empty, no address-named labels in source); every data/padding/CHR block and every
NtPage has a note or group note; 5 explained numeric operands remain.

## Verification / reading copy
`commentary.py verify`: ok, byte_identical true (game.asm sha256 a1054152...).
`commentary.py read` refreshed commentary/reading-after.asm.  review.json 1314/1314 reviewed,
588 units; editorial_audit pending.

## Unresolved meanings (commentary/uncertainties.md)
Tentative play-book kinds, GetPlaySelectMode, SideIsB, which sides OfferRobotUpgrade serves by
PlayerMode/PortTeamA; ids $8D-$96 scripts without writer; no reader for ScreenBaseAddrs/
ScreenAttrAddrs, bank 5 $A749-$A7FF, bank 11 $BCED-$BCFF; reachability of the 22 islands and
whether sfx effect 2 (handler $92FB) is ever started.

## Structural questions for redirect
None blocking.  Optional: (1) bounded watch of PlaySfx A=2 to settle effect 2/$92FB;
(2) watch behavior field +3 for ids $8D-$96 (fall-through from $8C) in a normal match.

## Remaining gaps
None in current-source readability.  Final editorial audit and whole-ROM acceptance remain.
Toolkit: no new issues (TK-001..TK-003).

## Disk
~2.0 GB free; commentary/ 8.9 MB, analysis/round-2/ 8.6 MB; scratch /tmp/c3 removed; no
processes started/left running.
