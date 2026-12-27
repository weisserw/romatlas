# Disassembly 3 incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

[Pass-003](../pass-003-verification.json) rebuilt byte-identically. Restored pass-002, validated, saved and exported [current](../../maps/current.json), SHA-256 b2ddd22e42df5abf700f923db8df411e08ded0b875c3dd812edc2bd1bf33bf5f. [Counts](counts.md), [checks](check.py), [audit](audit.txt), [annotations](apply.py), [redirect references](../redirect/r2/audit.txt), [leads](../leads.json). [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Reused [scenarios](../scenarios.json) through later stages, boss, duel, bonuses, reels and final message. No new execution or edits to RAM. No supported gameplay selector distinguishes these remnants. Forced entries would assume their alignment. All gains Static, 11 code and 11 generic data, no new reachability claims. Physical hex below unless CPU specified.

- r2-07e28 verified 3. Exact INC operand and return ending after paired $0366 exits, terminating at tile data. No independent carry setup for rotating the palette flag. Only the return is intact.
- r2-136cf verified 1. First 25 bytes against 1362F differ only at the relocated jump low byte. The STA high byte cannot begin SLO without swallowing JMP.
- r2-1376f verified 2. Both timer compare sequences match five bytes. 13893 targets the displaced indexed load site. LDY supplies neither the comparison input nor a used index.
- r2-17d66 verified 2. Exact 18-byte match from 17D30 including high store and following addition. LDY would replace the actor index and leave the difference uncomputed.
- r2-17e45 verified 1. Both masked selectors agree for 33 bytes except relocated indexed addresses. Threshold 3 explains the guard and frame choices.
- r2-1800b verified 3. Four matching load sites predict PC+$1B and the two following store bytes. The load ends at CPU $BFFD. No claim for the indexed target.
- r2-19be3 verified 1. The repeated display value and possible immediate both imply a noninstruction byte. EOR would absorb the established store.
- r2-1fb8b verified 1. Only two relocated writer operands differ over 15 bytes. LDX #1 in the counterpart supplies the upper sound bank. ORA would absorb JSR.
- r2-1fc07 verified 8 starting at 1FC08. Five-byte and three-byte tails repeat the same selector exit against the pattern boundary. NOP would discard DEX. Both signed backsteps enter prior operands at 1FBFC and 1FBFF. Keep numeric branches and separate fragment boundaries. This supports the two encoded exits without intact relocated loops.

Retain seven blocked r2-*-open IDs per [R2 review](../redirect/r2/handoff.md). Additional check for 1800E–0F found no PRG bank starts with 03, even before constraining MMC3 mode. This excludes the sibling store destination across the slot, leaving a torn prefix versus a different store unresolved. At 1C00F the next fixed byte would target zero page $20 but the alternate branch still enters a field. At 1200F the JSR partner and return are unestablished. 1FF7F would overlap reset and immediately lose the loaded value. For redirect consider whether a torn instruction prefix known from independent alignment has a defensible structural representation without consuming bytes of the following region. The lone returns at 17D50 and 1FC07 lack the matching operation suffix at 7E2A. Both would require an extra one-byte displacement independent of the following shifted match. At 195C2 the branch skips the return and SendSound consumes the caller's return. No positive discriminator against leftover bytes. Next full commentary and redirect.

Pass-003 non-code total includes 63,217 Data, 131,072 Image and 563 Padding bytes. No explicit Unknown regions. All eight unresolved bytes are gaps.
