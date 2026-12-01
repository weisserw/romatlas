# Round 3 - commentary handoff

Status: COMPLETE for current-source readability (not editorial acceptance). Classification
unchanged at 100% (Code 15837 = Observed 14877 + Static 960; Data 16164; Padding 783; CHR 8192).

## Checkpoint and preservation
- maps/current.json and analysis/state.json = pass-003 (sha256 7e3ef8bf...8c0b), changed from the
  round-2 frozen baseline (pass-002, 93eae6b1...34c3).
- Entire round-2 commentary preserved at analysis/round-2/commentary/ (moved, per-file sha256
  verified). Round-1 copy analysis/round-1/commentary/ untouched. Fresh baseline prepared with
  `commentary.py prepare`: commentary/before/, reading-before.asm, manifest.json (456 regions,
  byte_identical).

## Carry-over method
Round-2 generator (commentary/tools/annotate.py + spec/*.txt + review_update.py) re-run on the new
baseline. pass-003 only changed provenance (L-010) and split 23 regions at instruction boundaries,
so names/comments carry by physical/CPU address; annotate.py re-asserted every spec address, and
the output differed from round 2 only in region header/.org/.reloc lines before the L-011 edits.

## Edits applied (L-011, now status applied in analysis/leads.json)
- SkyPaletteAux ($6D) / HourPaletteAux ($A786) / SetSkyColor: vestigial write-only variable, table
  of 16 zeros.
- BossLogic ($D4A5): all four bosses runtime-confirmed; BossFlags 0 -> $40 -> $C0 -> $F2/$D2 -> $F0;
  BossYTable values $B8/$B8/$98 for bosses 1-3.
- Data block notes: pointer groups in $A1C7-$A63C and $B8BD-$C818 tile exactly, no padding;
  ItemPageLists/ItemLayoutPointers have 16 entries; LastPageCells/LastPageData group shapes
  (8 records via PickRandomBox AND #7; shared empty boss group); ObjectPlacements empty set
  $C29F; MetaspritePointers entry 20 = PowerItemTiles.
- GetItemLayout ($9F3C): bonus-B overflow quirk (pointer $0201 = PaletteBuffer+1, layouts from
  $0000/$9000) on every bonus-B entry.
- ObjectAux5F8 role, @part10_setup note ($942C), CheckMidGate/TakeMidGateItem runtime confirmation.
- commentary/uncertainties.md: 4 items moved from "Still open" to "Resolved in round 3".

## Coverage
456/456 review scaffold entries reviewed, 643 units; 330 global + 589 local labels; no Sub_/Mid_
fallback names; only raw operand is the documented `ldy $18a2` skip trick. No remaining ranges.
editorial_audit pending (final acceptance only; audit not run).

## Verification
`commentary.py verify`: ok, byte_identical=true, game.asm sha256
f2b5ba42e0a9f93bdd2cc884b250565e4200ab0cc7ca9d75411945f1f3bd9a7b.
Reading copy refreshed: commentary/reading-after.asm.

## Open meanings (commentary/uncertainties.md "Still open")
ScrollStatus intent, life-icon tile assumption, projectile lifetime scaling, enemy identities per
object type, music/SFX identities.

## Questions for redirect
None blocking. Optional: what the bonus-B garbage item records look like on screen (if anything).

## Toolkit
No new issues; toolkit not modified.
