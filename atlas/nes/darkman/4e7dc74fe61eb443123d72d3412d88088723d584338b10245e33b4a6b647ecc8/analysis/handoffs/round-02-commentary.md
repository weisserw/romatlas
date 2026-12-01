# Round 2 - commentary handoff

## Scope covered
Input checkpoint pass-002 (maps/pass-002.json = maps/current.json = analysis/state.json, sha256 a862f9f8...).
The map changed since round 1 (pass-001, 0542e7bc...), so:
- The complete round-1 commentary was preserved verbatim under analysis/round-1/commentary/ (checksummed copy;
  plus analysis/round-1/tools/ with the round-1 cm.py/cm_review.py and a README).
- A fresh baseline was prepared (`commentary.py prepare .`: 1090 regions, byte-identical).
- Names/comments were carried by physical address (annotation database commentary/annotations/*.txt). Every annotation
  address was compared between the old and new baselines: 54 labels and 40 block comments sat on ranges that changed
  (unknown -> data/code); their text was rewritten. Carried edits were re-verified by rebuilding.
- review.json: 902 unchanged entries keep round-1 credit (`review_round: carried from round 1`); the 188 entries
  that changed in pass-002 were re-reviewed (`changed in pass-002; re-reviewed in round 2`).
Then the whole current source was brought to standard, including the round-1 backlog (generic table names, @skip labels).

## Readability assessment
Complete for all classified source of pass-002. Remaining unreviewed ranges: none.
- 473/473 routine entries descriptively named (0 fallback Sub_ names); 753/753 referenced RAM addresses symbolic.
- 0 generic Tbl_/Loc_ data names (all 120 round-1 ones replaced by consumer-derived names).
- Generic @skip branch labels: 2 left (from ~111); the rest got structural names.
- New pass-002 code fully named/commented; every L011 data piece and every remaining unknown byte carries a note.
- 1090/1090 scaffold entries status=reviewed, 1194 units; editorial_audit pending (final acceptance only).
Depth limits (documented, not skipped): bank 4 fighting-enemy phases and bank 3 rope physics remain described per
routine/phase (rope work bytes RopeVar03D6+n unnamed); some RAM keeps address-suffixed names where the role is unresolved.

## Verification / artifacts
- `python3 /root/romatlas/scripts/commentary.py verify .` -> ok=true, byte_identical=true, source sha256 ec805b59...
  (commentary/verification.json, copy commentary/verification-round02.json).
- Reading copy refreshed: commentary/reading-after.asm (`commentary.py read .`). Frozen baseline: commentary/reading-before.asm.
- Source: commentary/source/game.asm, rendered by tools/cm.py from commentary/before/game.asm + commentary/annotations/*.txt
  (new directives `dexpr`, `split`); review inventory by tools/cm_review.py. Notes: commentary/progress.md, uncertainties.md.

## Examples
- Bank 6 driver: PatternCmdAddrLo/Hi etc. rendered as `.lobytes/.hibytes PatCmd80_EndPattern, ...`; operands shown as
  `lda PatternCmdAddrLo-$80,x`; sound effects run as virtual channels X=$7C-$7F (Sfx* = music array + $7C);
  envelopes (SndAttackPeriod/Step, SndDecayTime/Param, SndRelease*), pitch slides, arpeggios, DMC sequence explained.
  Round-1 errors corrected: order commands $F3 (channel transpose) / $F4 (global transpose) were swapped; $10/$11 is the
  DMC order pointer (was "MusicTempo").
- HiScoreScreen: "derm" name-entry stage-select cheat (CheatNameDerm), default name "kevin", ScoreRatingThresholds -> RatingWords.
- DPCM samples identified in the fixed bank: DpcmSample0 $F680 (513 B), DpcmSample1 $F880 (1297 B) from DmcSampleAddr/Length.
- InitSectionMap per-map-set tables (MapSetPalettes, MapSetChrBank*, MapSetMetatilePtrs, MapSetCollisionPtrs, MapSetDataBank).
- Corrected misleading names: ObjHomeYLo/Hi -> ObjAuxA/B (per-type work bytes), SpriteTextX/Y, HiScoreRating.

## Unresolved meanings
See commentary/uncertainties.md: object-type identities, control scheme per section, TimerSet vs mask time, HudMode 0,
map-event visuals, InstrumentTableAlt users and exact extents of SfxChannelMap/InstrumentTableAlt, rope physics bytes,
role of bank 2 $AF6E/$BD47, bank 7 $F643-$F67F/$FD91-$FF5F, bank 6 $A6FB-$BF5F.

## Structural questions for redirect (consumer-anchored, bounded checks)
Q1. Bank 7 DPCM samples: $F680-$F87F and $F880-$FD90 are the targets of DmcSampleAddr/Length (bank 6 $88FD/$88FF:
    codes $DA/$20 and $E2/$51). They are currently generic data split at L011 boundaries ($F84A, $FB78, $FBD3, $FCDA).
    A specific label/merge (L004-style labelling) is justified by the consumer; check: no other code reads them.
Q2. Bank 6 $A6FB-$BF5F (6245 B generic data): parse the DMC order lists (SongTable bytes 8-9) and DMC patterns
    ($80/$81 dd/$82+n dd) with music.py to see whether DMC patterns or more song data cover it.
Q3. Bank 7 $FD95-$FDAA looks like delta-modulation bytes but lies after sample 1; check for a third DMC address code
    in any other table.
Q4. The 9 unknown bytes (L012) have no reference; no further check suggested beyond L012.

## Deferred work
- Per-branch depth for bank 4 enemy phases / bank 3 rope physics; naming of remaining address-suffixed RAM.
- Final editorial audit (`commentary.py audit`) at final acceptance only.

## Toolkit findings
None new; prepare/verify/read worked as documented. analysis/toolkit-issues.md unchanged.
