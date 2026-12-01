# Commentary progress (round 4, final acceptance, baseline pass-004)

Earlier rounds: analysis/round-1/, round-2/, round-3/commentary/progress.md (round 3 preserved
whole under analysis/round-3/commentary with its tools in analysis/round-3/tools).

## Baseline
- maps/current.json == maps/pass-004.json (sha256 4de09ec8...) differed from the round-3
  baseline (pass-003) only by labels/evidence on 40 Data regions (R3-3).  Round-3 commentary
  moved to analysis/round-3/commentary; fresh `commentary.py prepare` (1314 scaffold entries,
  byte_identical).  Old/new before/ differ only by 40 inserted map labels; instruction streams
  and block boundaries are identical, so all names/comments/review carried by physical range.
- Build: analysis/tools/commentary/annotate.py `build` (before/ + annotations.txt ->
  source/game.asm); review.py refreshes review.json.

## Changes this round
- Carried: all round-3 annotations.  Dropped the 39 `data` lines that now duplicate map labels
  (annotate.py takes map labels from before/ as MAPLABELS automatically).
- PlaySelectHeadingTexts (new map label, bank 13 $B339): records decoded ("BLUE TEAM", "RED
  TEAM", demo slogan "THE EXPLOSIVE SPORT OF THE FUTURE!", then BLUE/RED for formation
  headings); DrawPlaySelectTitle/DrawFormationTitle headers say which record each case uses.
- R3-1: SfxSweepDown and ShowYardMarkerSprites headers (effect 2 started only by the yard-marker
  sweep, replaced after ~154 frames, third step due at ~182; reachability unresolved).
- R3-2: BehaviorScripts note ($F1 never advances, id $8C parks; $8D-$96 have no entry path),
  RunRobotScript header (real per-opcode advance lengths, verified against the source),
  AdvanceScriptPc header (no longer claims 3-byte commands).
- Numeric operands: the last five are symbolized (StackPage/RamPage5/RamPage6 for the reset RAM
  clear, `PowersOfTen-1,x` via a new `operand` directive in annotate.py; same encoding).
- Stale numeric aliases in prose: 31 header lines named RAM variables by raw address although
  symbols exist, and 14 named routines by address; now use the symbol names.
- Tentative play-book wording made explicit in SelectRunPlays/SelectPassPlays headers.

## State
- 2409 labels, no address-named labels, `todo` empty; every data/padding/CHR block has a block
  or group note.  review.json: 1314/1314 regions reviewed, 589 units; editorial_audit reviewed
  (findings recorded there).
- Final `commentary.py audit`: ok, byte_identical true (game.asm sha256 9de38e19...), 1314 regions
  and 1475 units reviewed, editorial_audit true; reading-after.asm refreshed by the audit.
