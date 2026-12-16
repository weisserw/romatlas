# Final acceptance (commentary editorial audit) — COMPLETE

Scope: final editorial acceptance of commentary/ for checkpoint pass-005 (maps/pass-005.json =
maps/current.json, sha256 0201ad25...; 262160/262160 bytes classified, 0 unknown). No change
to the classification map, analysis/state.json, input/game.nes (sha256 7d473354... unchanged)
or the toolkit. Pre-final snapshot: analysis/final/commentary-pre-final (untouched).

## Resumed work
The interrupted worker (20:48) had written tools/ann44_final.txt and edited ann12/14/20,
gen_notes.py and review.py but had not regenerated ann41 after its last gen_notes.py edit.
Regenerated and reviewed: PIC_*/CH_* constants, LordTurn/ObjectTick/ConquestMenu stage
comments, L-021 extents/leftover labels, $A1F2 3-entry bound (checked against
analysis/redirect/r3-a1/ft_raid_s*.json: only frames 0-2 observed). All verified.

## Findings fixed in this pass
- Stale copies (ROM byte comparison): bank 10 $832C, $8724 (bank-3 picture screens, $1430
  shift), bank 12 $87ED (bank 11 same address), $9C6C-$9C80 (ShapeSet17Gfx +$180), bank 13
  $8464 (bank 12 song bytes), bank 14 $AFC0 (Picture00Chr); bank 13 $889B " WHO " fragment;
  weak bank-3 matches at bank 11 $8368/$8994 marked "possibly".
- Wrong label extents: RowAttrTablesHi, MenuZonesHi (now separate RowAttrLists, MenuZoneLists).
- Contradictory name: TerritoryValue -> TerritoryVassals.
- Stale numeric aliases: ShowMapMenu (6 record addresses), PrintNumberAtTile (NumberRecord).
- Missing structure notes for ~25 fixed-bank tables; false "each is explained" region phrase.
- Stale comment names (ObjWaitFn/Cont, TextCharMap, obsolete B<bank>_/Sub_ header note,
  PointerStep pad bits).
- Certainty: leftover-block notes say "no consumer found", origins as "probably"/"possibly".

## Verification / audit
`python3 /root/romatlas/scripts/commentary.py audit <workspace>`: ok=true, byte_identical=true,
reviewed_regions=718, reviewed_units=751, editorial_audit=true (commentary/audit.json,
commentary/verification.json). source/game.asm sha256
7bb7c33a3bdfdabc06c230e751459e1dd49029730de3cbce63655aa756a10a94. Reading copy
commentary/reading-after.asm refreshed by the audit (15754 lines).

## Unresolved meanings / remaining gaps
See commentary/uncertainties.md: generic blocks without consumer or match (e.g. bank 11
$821B, $868D, $8C00, $B4AF, $B778; bank 14 $8297, $86C3, $A480, $BFFE), guessed origins of
stale copies, picture/portrait names not checked visually, LordRelations semantics,
vassals' game meaning. No pending review entries; no toolkit issues found in this pass.
Individual object-script programs are documented by format, not opcode by opcode.
