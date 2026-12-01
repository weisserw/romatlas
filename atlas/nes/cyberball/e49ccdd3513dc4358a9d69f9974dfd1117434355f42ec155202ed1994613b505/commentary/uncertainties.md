# Commentary uncertainties (round 4 / final acceptance, baseline pass-004)

Earlier records: analysis/round-1/, round-2/ and round-3/commentary/uncertainties.md.

Resolved since round 3 (commentary text only; no byte or structure change):
- Sound effect 2 / SfxSweepDown ($92FB, lead R3-1): effect 2 is
  [$92D0, 60][$92E6, 120][$92FB, stop], so its third step is due ~182 NMI frames after the
  start.  The only starter is ShowYardMarkerSprites (lda #$02 / jsr PlaySfx), whose fixed
  NmiCountdown-paced sweep ends after ~154 frames (sooner with A/B) with PlaySfx 0.  So the
  handler is apparently never reached in ordinary play (natural run r3-a: replaced at frame
  154).  It stays Static code as a normal SfxScripts handler; reachability unresolved.
- Behavior ids $8D-$96 (lead R3-2): not reached by fall-through.  Script_RotateFacing ($F1)
  never advances the script position, and id $8C's script ends F3 00 | F1, so it parks there
  (id $86 ends the same way).  With no writer of those ids, $8D-$96 look unused; Data
  classification unchanged, reachability unresolved rather than disproved (RAM corruption
  excluded).  RunRobotScript's header now gives real command lengths (1-3 bytes, $F1 and
  the chase/follow opcodes never advance) instead of "each command is 3 bytes".
- PlaySelectHeadingTexts (pass-004 label, bank 13 $B339): five text records, "BLUE TEAM" /
  "RED TEAM" for the play-select and formation headings and the attract-demo slogan.

Still open (explained in source, tentative wording kept):
- Game meanings marked tentative: the run/pass/option reading of the play-book kinds
  (SelectRunPlays/SelectPassPlays/SelectOptionPlays, NtPage* names), GetPlaySelectMode's
  three arrangements, SideIsB as home/away, the pre-series reading of
  ShowYardMarkerSprites, and which sides OfferRobotUpgrade serves by PlayerMode/PortTeamA
  (probably only a human-controlled side).
- No reader found: ScreenBaseAddrs / ScreenAttrAddrs ($F745/$F765), bank 5 $A749-$A7FF and
  bank 11 $BCED-$BCFF (generic data with notes).
- Unreferenced code (lead R2-4): 22 islands, 743 bytes, with no call/branch/jump/pointer
  reference (list in analysis/round-3/commentary/uncertainties.md and in each island's
  header).  Described mechanically; not declared dead, reachability unresolved.
- Static-only code (8839 bytes) is classified from static structure; "Observed" provenance
  includes RAM-patched experiments (upgrade offer/purchase, period ends), which prove the
  decoding, not natural reachability.
- RAM reuse: $80-$85, $0611/$0612/$48, $27/$28/$63 and $062E carry more than one role
  (documented on the symbols).
