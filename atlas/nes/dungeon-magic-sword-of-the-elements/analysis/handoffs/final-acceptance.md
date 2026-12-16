# Final acceptance handoff (round 2, checkpoint pass-002)

- **Audit: PASSED.** `python3 /root/romatlas/scripts/commentary.py audit <workspace>` -> ok, byte_identical=true,
  reviewed_regions 1380, reviewed_units 963, editorial_audit true (commentary/audit.json; source sha256 9f9eab09...17ea).
- **Verification: OK.** Fresh `commentary.py verify` byte_identical=true (commentary/verification.json). Checkpoint pass-002
  still holds: maps/current.json = maps/pass-002.json = analysis/state.json (sha256 1089e01a...5605); `romatlas map validate`
  ok for both maps; generated/pass-002 re-verified byte_identical, and a fresh `generate` from maps/pass-002.json (scratch,
  deleted after use) verified byte_identical (analysis/final-acceptance/regen-verify.json). input/game.nes sha256 unchanged.
  ROM classification unchanged: 100.00% (262160/262160; 0 unknown). Map/classification not touched.
- **Reading copy:** commentary/reading-after.asm (refreshed by the audit).

## Editorial changes (scripted gap scans; valid review credit reused, no whole-source reread)
Authoritative inputs: analysis/tools/commentary/spec/*.txt -> annotate.py -> commentary/source/game.asm; review via
review_update.py (now also applies spec/82 notes and analysis/final-acceptance/editorial_audit.json). Pre-edit copies of
spec, review.json, game.asm, index.json, review_update.py: analysis/final-acceptance/pre-edit/.
1. 279 global labels had no comment/header (unit summaries "named by mechanical role"): each now has a one-line role
   comment (VBlank view/panel jobs, sound driver envelope/note-stream helpers, wall-slice helpers, building/shop/guild
   steps, message-window entries, command menu, effects). No unit keeps a mechanical summary.
2. Auto-suffixed cross-scope names replaced: Shop_SellCancel, Equip_SellCancel, UseQuickItem_CheckA8, TakeInventoryItem,
   Spr_FrontObjectArea21, ComputeViewCells_OutdoorCell, Snd_EnvToRelease (were *_Check_b, *_Check_a8, *_Take_item, ...).
3. 400 phase-1 data regions only had the generic "format/consumer not identified" summary. New generator
   analysis/tools/commentary/gen_r1_datanotes.py -> spec/82_r1_datanotes.txt: 294 tied to their enclosing round-2
   structure, 39 to their labelled tables, 6 to literal bank-7 readers, 10 curated (area map pages, exit pointer sets,
   bank-5 building/shop tables, RAM template copies, effect-code table - tentative bank context), 51 honestly marked
   "no consumer identified". Source banners of noted regions now point at the note.
4. Raw operands named: PanelWorkA/B ($6100/$6200), TemplateRam ($7800) and their save copies, AreaMap+$66 (spec/83_final.txt).
5. Stale comment symbols fixed (Var7C->TalkOrItemId, Var80->CommandIcon, Var87->IconLabelReq, Stat4B, BlkPpu,
   MovementLock (now CommandMenuOpen/B held), AreaWallPal->AreaLevel, DestTable->RamTemplateDests, DrawWallsNear*).
6. Uncommented RAM symbols described (Flags69, EventFlag6B/6C, InventoryB0/F0); '?' guesses resolved (CommandIcon list
   from the CommandDispatch table; MMC1 control $1E mirroring = vertical).

## Residual uncertainties
See commentary/uncertainties.md (final-acceptance section added): game names of effect codes and the Event62 trap,
InventoryF0 packing, equipment slot roles, L-011 fragment reachability, byte-level content of gap-fill data, 51 data
regions without an identified consumer, bank context of the curated data notes. Long helper families keep header-level
rather than line-level comments; sound/message/item ids remain numeric. The audit cannot judge prose quality.

## Gameplay coverage (analysis/scenarios.json)
14 of 15 milestones visited (S01-S11, S13-S15: boot/title, attract story, new game, town walk/talk, icon menus, overworld,
battle, death/game over, ending, shops/inn, dungeons, natural ending trigger, level-up, final area $8B); several reached
with RAM patches (artificial). S12 continue/save deferred (PRG-RAM not writable by the debugger). Coverage is separate
from classification; no full compatibility claim.

## Unresolved
Nothing blocking. No toolkit changes; no new toolkit issues.
