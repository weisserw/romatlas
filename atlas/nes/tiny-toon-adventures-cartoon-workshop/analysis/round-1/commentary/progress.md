# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C1 · batch one

Prepared pass-001 with identical baseline. Source edits are kept in analysis/c1, with a source hash guard in edit.py. Header, packed resources, CHR layout, bank five and fixed runtime annotated, including the frame ABI, IRQ dual dispatch tables and overlapping width selectors. First rebuild passed, source ed116677d60f9911f9d68098c6e67682db7e9b238bd03a2b2c5ada6f7d11472a. Remaining physical C010–1E00F and dependency edits to the gateways at 1E7C9–1EBBE, including final review of all source. Gateway target names pending until callees are reviewed. Continue commentary. No lead IDs consumed.

## C1 · batch two

Banks six, seven and ten now cover title, demo, credits, transfer decoder, rectangle and wipe operations, score and effect interpreters. Byte comparison passed at source ea0aea7544969d729f3d4ae127ada37809fa43d5f7b9a79fc87bfda27cc86a40. Remaining physical 10010–1400F and 16010–1E00F plus gateway dependencies and full reading checks. 705 records reviewed. Keep editorial audit pending.

## C1 · batch three

Bank fourteen covers formatting, palettes, map lookup, scrolling, objects, OAM and transfers. Byte-identical source 49f1bd5a2c54b4abe8dd6cd89fbb5bb8ea23a836b6fbcc4234535179b75b17cb, 920 records reviewed. Remaining physical 10010–1400F and 16010–1C00F, plus dependency work, scratch aliases and full reading checks.

## C1 · batch four

Bank eleven covers record sizes, action directories, editing and seek/replay, nested movement, scene initialization and audio requests. Rebuild passed at source ef50235e250015e1bd0329328212a3053cf68052a350df300322a6736b81daae. 1211 records reviewed. Remaining 10010–1400F and 18010–1C00F plus dependencies and reading checks.

## C1 · batch five

Bank twelve covers captions, camera changes, action sound lookup and actor rendering. 1588 records reviewed, source c5a88e7daca8495a9e2713a4fc6ca26a1798fcb0c04b182884932c3fd55ea85d rebuilt identically. Remaining 10010–1400F and 1A010–1C00F plus dependency and reading checks.

## C1 · batch six

Bank thirteen covers scene resources, component decoding, camera work, fades, scenery animation and credits. The scenery format's motion record has three bytes, unlike the editable film's four. Rebuild passed for source 03ec4fab66e11ef3a74b904480604f5c7225278e35401f0c60b604ee652d60e2. 1877 reviewed. Remaining 10010–1400F and dependency, alias and reading checks.

## C1 · batch seven

The tool editor in bank eight is staged from initialization through event dispatch, placement, motion and recording. Source 50a0dd163eeb15ebd511fd4f69908540d4dece250b5da66f9c150ad9911d4af9 rebuilt identically. Remaining physical 12010–1400F plus dependency and reading checks. 2085 reviewed.

## C1 · batch eight and dependency review

Bank nine completes playback, menu and tool operations. The final pass covered all bank gateways, immediate pointer pairs, shared RAM aliases, frame offsets, packed fields, incidental entry points and data dependencies across the image. I checked the refreshed reading copy against the source, including these paths in source/game.asm.

- At 3777 ExpandPackedStream consumes the word SkipCount before emitting units. At 3888 BIT preserves the repeated value in A and distinguishes run and literal cursor updates.
- At 9241 StartMotionEditor waits for release and stages the motion controls. At 10163 CommitActorEdit combines HorizontalDial and VerticalDial into a byte and flips both sign bits before recording.
- At 17241 MergeFilmRecords selects the pending buffer, finds or creates the time marker, counts actor changes and chooses insertion or replacement. At 18468 DecodeFilmTrack resets timing and follow state before processing the stream.
- Compare 16059 NibbleCounts with 27789 PropRecordSizes for the different lengths of motion records. At 36227 EnterStackFrame explains how embedded frame operands alter the return path. At 36399 ReadPointerWord retains its overlapping entry.

All 2296 regions and 2006 review units covered, including explanatory notes for the nine unknown ranges. No deferred source ranges or known remaining readability gaps. See uncertainties.md for unresolved meanings and structural questions. Final verify returned byte_identical true, source 174b23a32b5d857e42f94562bec4f0f4c9f6950d3441ce53b165e6737f2d4dfb. Refreshed reading-after.asm. Editorial acceptance remains pending.
