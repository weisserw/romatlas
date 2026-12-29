# Investigation ledger

## Context
MMC1 with 32 KiB PRG. Control writes $1C-$1E select PRG mode 3 (fixed upper bank), and the only PRG-register writer ($961D) has no known caller. Recorded states showed prg_banks [0,1,2,3], which is used for all code views.

## Methods and results
- BRK is a system call: dispatcher $9372, 12 handlers at $EC3B. Each handler returns its operand count, giving counts 0,2,0,0,0,2,2,2,2,3,5,2. Calls 1 and 5-8 pass code pointers.
- Indirect dispatch resolved: sound commands $88EB (24), wheel modes $A516 (6), arrows $BC2A (4), duck $C1AD/$C218 (2 each), dancers $EEB4/$F0E3 (4 each), bubbles $F9CB (3), piece steps $C9EA/$CA69, and pushed return addresses such as $90CA, $94D4 and $C143.
- Music: 26 songs x 4 voices. The parser in analysis/tools/sound.py consumes $8C65-$902B and $9734-$A388 with no gap, overlap or bad command.
- Machine pieces: 18 records at $CC1A-$E10F. Length $EE + path count + optional 30 mirrored tiles ends exactly at the next object. Bath frames are 15 x 40 bytes.
- Every recorded PRG fetch (5896 distinct addresses) falls on a statically decoded instruction boundary. Tracing was sampled, so missing coverage does not mean unreachable.
- CHR banks were rendered as 2bpp tiles and inspected.

## Weaker classifications to review
- No caller found, classified as code from complete decoding, exact fit and use of proven routines: $85BF, $92E0, $936C, $961D, $AC93, $ACD1, $B2F3, $BED1, $C675, $F558, $F7DE.
- $B1E3 (one RTS after a tail JMP): code at confidence 0.8. evidence-policy.md says a lone unreferenced return opcode is insufficient by itself; position between proven code is the added constraint. A reviewer may reasonably return it to unknown.
- Data without a known consumer, classified as non-code because it runs into a following table without a terminator: $B078-$B079, $B3CC-$B3D1, $E110-$E111.
- Routine and table names come from reading code and frames. Low-confidence names include the sound-effect labels and BigDuckPart sprites.

## Remaining unknown
- File 25491 (CPU $E383), value $60: lead L-001.

## Round 1 redirect
- Weak classifications were reviewed with one rule for all of them: analysis/redirect/round-01/review.md. The three small data blocks stand. $B1E3 is proposed back to unknown. $E383 stays unknown.
- Both table overruns happen in ordinary play (L-005). Map name corrections are ready in analysis/redirect/round-01/map-proposals.json.

## Round 2 disassembly (pass-002)
- The batch in analysis/redirect/round-01b/map-proposals.json is applied. The entry for $B1E3 under "Weaker classifications" is superseded: the byte is now unknown.
- Remaining unknown: file 12787 ($B1E3, L-007) and file 25491 ($E383, L-001), both $60. Each is bounded exactly, but neither has a reference. Reopening needs source, a listing, or a build that uses the byte or shows its neighbor in another form.
- $B078-$B079, $B3CC-$B3D1 and $E110-$E111 stay data, because as code they would run into proven tables.
- Pass-003 corrects ten more names (L-008). Side codes run 0-3 = bottom, left, top, right, as the offset tables at $E112, $BC32 and $BA57 show. No name question is open.

## Round 3 disassembly (pass-004)
- No byte is unknown in the map, but files 12787 ($B1E3) and 25491 ($E383) are Data only by the user's authorization of 2026-12-28. This is not a finding. The fallback record is in progress.md.
- Whether each byte is code or data is still unresolved. The reviews in analysis/redirect/round-01/ and round-01b/ stand, and so do the reopening conditions of L-001 and L-007.
- L-009 is applied: $ACF2 is AnimateLetterToSlot.
