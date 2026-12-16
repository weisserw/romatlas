# Round 6 commentary handoff (Cowboy Kid, NES MMC3) - pass-006

Status: COMPLETE. pass-006 is 100% classified. All current source is readable, a fresh
byte-identical verification passed, the reading copy is refreshed and the final editorial
audit passed.

## Sync method (same route as rounds 4/5; commentary.py has no rebase, TK-004)
1. The round-5 commentary was moved intact to **analysis/round-05/commentary/** (new subpath;
   analysis/round-05/tools/ untouched).
2. `commentary.py prepare` on pass-006 gave a byte-identical baseline with 1928 regions.
3. notes/, tools/annot.py, uncertainties.md and progress.md were carried; review.json was
   rebuilt by `annot.py review`. Of 1893 same-range entries, all kept status/summary/units
   except 3 touched by this round's edits (16:$99D3, 28:$9100, the PlayersSelectButtons part
   at 28:$93BA). All 35 new/changed L017 entries are reviewed.
- annot.py: Round-6 map comments are suppressed (curated notes replace them); text units now
  end exactly at their region end.

## Edits
- **Labels (all stages named the same way):** Stage1/2/6 EventScriptPtrs, EventScripts,
  TextScriptPtrs, TextStrings (stage 1 split as Stage1TextStrings / Stage1TextStringsPart2);
  Stage7EventScriptPtrs/Stage7EventScripts; Entry9* (area $AB) and Entry10* (special
  screens) in bank 17; Interior* in bank 15 (new notes/bank15.txt); StageMapTextListData,
  StageMapTextPtrs, StageMapTexts in bank 12. Each note gives the pair-table word index
  (checked against ROM), length and reuse of shared strings.
- **Renames:** SharedTextString -> Stage1Msg03_SharedText (stage-1 message 3, reused by
  stages 2/5/6/8 and entry 9); EvtCmd_D6_PickActorByEntryData -> EntryActorMsgIds;
  PlayersSelectButtons_Loop -> PlayersSelectButtons_ShopJump14. DrawStageMapText now loads
  #<StageMapTextPtrs / #>StageMapTextPtrs.
- **Interpreter (verified in code):** RunEventScript (EventScriptActive 1 start, 2 continue,
  script format, jump positions), DF id,mode (mode 1 chains, other than 2 ends), E7 sel posA
  posB (positions read only for sel 0-3), E8 one argument (stage-2/6 conditions), FA one
  argument, D6 with the $C9 fallback (opcode of RunPlayersSelectScreen) caveat, shop position
  $14. SelectObjectDataPair/ObjectPairTable document all 12 entries. Stale "ExecuteEventScript"
  references -> RunEventScript. The stage-2/stage-6 halting-DF $FF bytes are noted.
- **Correction:** the round-5 claim that F2 is unused applied only to stages 3/4/5/8; F2
  occurs in stage-6 and interior scripts (static decode), noted in SearchAreaExit and
  uncertainties.
- Banners of banks 12/15/16/17, uncertainties.md (Round 6), notes/questions.md, progress.md;
  leads.json L017 has a commentary attempt (consumed).

## Verification / audit
- `commentary.py verify`: ok, byte_identical.
- `commentary.py read`: reading-after.asm refreshed.
- `commentary.py audit` (run once): ok, byte_identical, 1928 regions and 2521 units reviewed,
  editorial_audit true.
- input/game.nes unchanged (sha256 f020fe86...). Toolkit neither modified nor rebuilt.

## Remaining open items (not gaps)
- Text character codes not decoded; area $AB role; interior text id $2C unused; F2 under
  ExitSearchMode unchecked; E8 stage-2 condition read from code only.
- Generic remainders with notes: 16:$9429-$9774, 15:$A159-$AE5D, 15:$B69C-$BFFF, 12:$88CB-$8A54.
- Accepted limitations carried over: control-flow-derived local labels, `<Reader>Data`
  tables, raw RAM operands with unknown roles.
