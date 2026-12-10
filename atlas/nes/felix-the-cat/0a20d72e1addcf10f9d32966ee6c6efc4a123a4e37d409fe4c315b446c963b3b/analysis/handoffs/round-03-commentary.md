# Round 3 — commentary handoff

Status: **complete**. This was a full current-source readability pass over the whole ROM.
The final editorial audit was not run, by design. Input checkpoint: pass-003
(maps/current.json = analysis/state.json, map sha256 e48bf3fe...; classification
100.00%, 0 unknown bytes).

## Preservation and baseline
- The map changed since round 2, so the entire round-2 commentary was copied to
  analysis/round-2/commentary/ (`diff -r` identical). analysis/round-1/ was not touched.
  A fresh `commentary.py prepare` followed (baseline byte_identical true, 1401 scaffold
  entries).
- notes/ and tools/ were carried over. Names, comments and review are keyed by
  bank:CPU address, which is the physical identity. The rebuild reported no
  instruction-boundary conflicts. Only the regions that pass-003 changed, and the
  notes that depend on them, were invalidated and rewritten.

## Scope covered
- **Records changed by pass-003 and rewritten:**
  - **Bank 8 $86B0 StatusBarTemplate:**
    - The stale "16-byte palette" text was removed, and the palette span now ends at $86AF.
    - It is now documented as the boss-arena bonus display template. The bytes have a
      metasprite layout: count 7, then seven records of X, Y, tile and attribute.
    - The digit tiles follow $C1 + 2n, and the leading digit is set to world + 1.
    - BossDefeated_Tally counts the display down.
    - Dependent text was updated: the RamVramCmd RAM note, the RoundStartMode header and
      its inline comment, and the BossDefeated_FlyAway header.
    - The copy loop is now named RoundStartMode_CopyBonusTemplate.
  - **Bank 1 $A000 and $A001:** $A000 is the terminator of noise drum pattern 9, which
    crosses the bank 0/1 boundary. $A001 is NoiseDrumPattern12. The bank 0 $9F96 note
    now names drum patterns 5-11.
  - **TextFadeStepTable / TextFadeColour1-3:** now split into separate regions, each with
    a one-line role, plus a fade explanation.
  - **SceneNametableRleB:** it is the RLE source of VRAM template $E8CC, which StoryScene
    queues. The sharing of $B780-$B781 is explained at SceneNametableRle.
  - **Blank level columns:** bank 4 $8231, bank 6 $8000 and bank 13 $A8EC are now
    described as unreferenced blank level column definitions ($80 = run entry 0 =
    24 empty rows). The old "stray byte" wording was replaced.
  - **Seven lone RTS bytes:** the code decision is now explained in source (at
    OrphanRts_C9C0, using the L027 reasoning), together with the remaining doubt.
  - **L028:** LevelHeaderTable +30/+31 are $00 $00 in all 24 headers and are never
    read; they are documented as padding.
- **Readability sweep:**
  - Three raw absolute operands that were still left from round 2 were replaced:
    - TitleSetup copy: now `TitleVramCmdB-1,y` / `RamVramCmd-1,y`. The old
      OverlayTableC+255 alias was misleading.
    - ObjDefeatedPlace: now `TypeSizeOffsets+9,x`.
    - DecodeMapColumn_SliceLoop: uses the new data label ColumnSliceTable (bank 11 $A617).
  - Only the deliberate `lda z:$ff` remains; it is commented as a probable bug.
  - Labels with no header comment were scanned. All of them are continuations or
    branch targets inside routines that already have headers.
  - Raw phase-1 evidence dumps on the newly split regions were replaced with short
    role notes.

## Readability assessment
- 942/942 code entry points have descriptive names.
- 825 local labels, 258 data labels and 338 RAM/PRG-RAM symbols; 429 routine/structure
  headers.
- Every data region has a role line or a format header. Generic data keeps short
  boundary notes.
- review.json: 1401 entries + 1198 units, all marked reviewed. editorial_audit is
  pending.
- The current source meets the readability standard; no readability gaps are known.

## Verification
- Fresh `scripts/commentary.py verify`: ok true, **byte_identical true**
  (source sha256 fe013b8e...).
- input/game.nes is unchanged (sha256 0a20d72e...).

## Reading copy
The reading copy was refreshed: commentary/reading-after.asm.

## Remaining questions (details: commentary/uncertainties.md)
1. Which routine draws RamVramCmd ($6F00) as sprites in the boss arena was not found.
   Tiles $D7/$D5 of the template are unidentified. A runtime read-watch in S005 would
   settle both.
2. Who sets boss state 2, and the boss kinds for worlds other than 1, are unconfirmed.
3. Natural reachability of the Static code regions remains open. The lone RTS bytes,
   $A66B and bank 12 $977A were never fetched. This affects classification confidence,
   not readability.
4. Other tentative items (unchanged from round 2):
   - effects that have no PlaySound caller;
   - the effect of BossArenaHelper;
   - DMC output appears unused;
   - SndStreamParamDD/E1 are written but never read.

## Gaps
- No unprocessed source ranges remain.
- Not done: the final editorial audit (reserved) and runtime confirmation of the items
  above.
