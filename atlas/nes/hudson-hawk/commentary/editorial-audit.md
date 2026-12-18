# Editorial audit

## Current state (round 4)
Final audit passed against pass-003: 1,612 regions and 1,375 units reviewed, byte-identical rebuild. See audit.json.
The sections below are history, newest first. Their limits still apply unless a later section lifts them.

### Checks made in round 4
- Source: every .asm and .inc file is identical to the copy in analysis/round-2/commentary/source/, except for one comment
  in bank4.asm.
- Evidence: the comments of the 72 regions with new evidence text were compared with it. One was corrected.
- Review records: label offsets were taken from an assembled copy, and each unit was compared with the label that covers its
  range. 16 units had the wrong name and are corrected. None is left.

### Limits that remain
- One reader for banks 4 to 7 after the first writing, plus a second reader for 140 sampled routines.
- Banks 0 to 3 and long data tables were not reread. No emulator run was made in round 4.
- 39 short labels inside larger routines have comments in source/ but no review unit of their own.

## Round 3, full second reading of banks 4 to 7
Scope: all code in banks 4 to 7, because sampling had passed a comment that was wrong.

### Method
- Read in file order, bank 7 first, since the other banks call it. The text showed every instruction with its comments.
- Each routine's behavior was compared with its comment, labels and constant notes. The points checked were branch sense,
  signs, 16-bit pairs, counts, limits, masks, alternating frames and what the returned flags mean to callers.
- Touch and ball handlers in bank 7 were checked against the state tables of the same objects in bank 6.
- Small tables were read where a comment depends on them, and camera and patrol parameters were taken from the spawn lists.

### Result
- 23 wrong and 16 imprecise comments or names, listed by routine in progress.md. All are corrected.
- One wrong note stood in 41 room headers of banks 0 to 4. It counts once, under bank 4.

### Limits
- One reader, reading code with the existing comments in view. Some errors may remain.
- Long data tables (music patterns, metasprites, hitboxes, order lists) were not compared value by value, and banks 0 to 3
  were not reread apart from that note.
- No emulator run was made. New statements come from the code only.

## Round 3, corrections only
Scope: the eleven places of LEAD-009 and their neighbors. The map is unchanged, so all other review credit is carried over.

### Second reader (round 2 redirect)
- 140 routines sampled from banks 4 to 7 were compared with their comments: none wrong, six imprecise. Three wrong comments
  were then found next to them. See analysis/investigation.md, "Round 2 - redirect".
- Limits: it was a sample. Labels stayed visible, and routines under seven instructions, far-call stubs, data tables and
  banks 0 to 3 were not drawn. Comments outside the sample can still be wrong.

### Checks made
- Every LEAD-009 item was compared with the instructions before it was applied. None was rejected.
- Read again in full: object creation, removal and chasing in bank 7, and the parachutist and hover soldier routines in
  both banks. This found six more places to correct, listed in progress.md. None was in the second reader's sample, so
  the sample result does not show that the remaining comments are free of errors.
- All spawn records were scanned by script for the stack case described at ReadSpawnVertical. None triggers it.
- Every review record still points at the same instruction as before, and every unit at its own label.
  Round 4 correction: the second half was wrong for 16 units, see above.
- No emulator run was made. "Confirmed in the emulator" refers to redirect evidence of rounds 1 and 2.

## Round 2

Scope: source/ against pass-002. No emulator run was made; "Confirmed in the emulator" refers to round 1 evidence.

## Checks made
- Coverage: source items cover 0 to 262,160 with no gap or overlap. All 1,612 region starts fall on a source item, and
  every split part has its own label.
- Review records: every unit name exists as a label, and every unit's line number points at it.
- Comments against code: the routines of banks 4 to 7 were read next to their comments. This found the errors
  listed in progress.md, so the reading was widened from a sample to the rest.
- Far-call stubs: 87 short ones were checked by script for target name and bank instead of being read.
- Evidence text: 53 regions whose evidence changed in pass-002 were compared with their comments. One needed a change.
- Exits: all 103 exit comments name the room and bank stored in their bytes.
- Music: the ten patterns marked as having no order list are the ones that no list names.
- Names: no name in a comment is undefined. The audit command found no name built from an address.
- Wording: no comment claims that something is unreachable, only that no path, caller or reader was found.

## Limits
- The stale routines in bank 4 and the per-bank copies of the MMC1 and reset code were not reread one by one.
- Maps, palettes, metasprites, music and tile images were not viewed again. Their round 1 review was carried over.
- The reading was done by one reader. A second reader sampled it afterwards; see round 3 above.

## Accepted as they are
- Thirteen symbols have no use in the code. They document values seen only in data or in unused handlers.
- `sta $00,x` in the reset copies and `jsr $815d` in stale bank 4 code stay numeric on purpose.
- Sound tracks inside a group rely on the comment above the group.
