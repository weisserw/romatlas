# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized input only. No prior checkpoint or leads. Inspection and baseline pending.


## Round 1 disassembly, incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. map.validate, save to analysis/state.json, export to maps/current.json succeeded. Map SHA-256 82e17ce947c46359595b9bf7aa7b89839a4a5fb92fc71638f1fa9cdc83c98ebb. Input still matches workspace identity. No pre-existing leads or attempted redirect IDs. Full commentary and editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Evidence in analysis/d1. Vector-only analysis.discover_context with rpc.py entries, budget 1000, use_observed false gave 44 candidates, no diagnostics, stopping conservatively around mapper changes. The fixed vectors point to $FA53/$FF70/$F204. Reset clears RAM and sets PPU, NMI and IRQ save registers before hardware work. Broader graph.py traversal merges all sampled contextual ROM instructions and bounded static paths. paths.tsv gives physical file offset, CPU alias and one predecessor file offset or seed type in hex. Script indices for PRG exclude the header, add $10 for physical. build.py describes annotation construction on empty initial state, do not reapply over existing map.

The two indirect dispatchers at $F859 and $F236 consume the caller return and index inline words. Contiguous entries terminate at adjacent code or distinct fields. The primary mode table has 23 handlers, the object table at file $14CD6 has 95 entries before $8D84. $F99F writes X as MMC3 selector then A as effective bank with mode preserved. Physical bank 10 usually pairs with 11, but $99E9 replaces $A000 with bank 6 before stubs jump there. Bank 0 audio uses bank 1 and restores slots. $BFFF and $9FFF boundaries require individual inspection, including the JSR spanning 10/11. Static views keep unspecified slots null. Data inspection included operand references, contiguous record and tile patterns and scans for competing executable sequences. No universal table shape asserted for mixed records.

Contract roots include bank 0's zero-and-store branch into the preceding audio loop, bank 3 result selectors, bank 9 repeated motion integrations, bank 10's four direction-specific four-byte record scans with $FF sentinel, and the bank 11 wrapper restoring X before the object tail. Fixed-bank helpers include two-byte negate, indexed low-byte addition with carry, eight-round multiply and fixed-point divide, paired effect flag updates, sprite setup, and controller-driven stage/room selection with its own inline dispatch. These establish structural code only. The BCS at bank 6 $B0A1 points into INC's operand. The map follows the linear INC path, with no claim for an alternate instruction view. Three BNE instructions after loading nonzero sprite IDs skip pairs $2A $2C, held unresolved. $E892 follows a known nonzero immediate and branches over tile data.

[Scenario ledger](scenarios.json), [game notes](gameplay.md), [step summaries](d1/steps.log), [gains](d1/gains.txt) and per-route JSON roots in d1. Route strings are play.py arguments, use a fresh server and unique output names when replaying. @ imports a local same-build snapshot, ! exports, + address=value edits internal RAM in hex, plain decimal counts hold the listed buttons for that many frames, bare count releases all. Each segment replaces held buttons including on restore. Limit 30 million operations and 60 s per call. t enables tracing until c collects paged contexts. Capacity zero intentionally drops all instruction details, no aggregate losses. A separate startup 180-frame traced attempt hit timeout and was discarded. The first menu session reached frames 360/600/728/856 with slots [4,9,14,15] switching to [4,2,14,15] at 856. Normal reached 996/1124/1139 with [4,2,14,15] then 1159 with [4,13,14,15]. Other endpoint banks in steps.log, full fetch contexts in JSON. gains.txt columns give sampled ROM instruction addresses then incremental union in ledger order. Earlier captures with reused prefixes were replaced during exploration, use the preserved route and named snapshots. Natural street and jump/attack variants, later bosses, both bonus mechanics, stage clear and credits covered. Corruption on state $16 makes it unsuitable for ending evidence. State $0D from ordinary street play plus slide timer edits gave a legible final message. The next gains are mostly structural, since repeating play will not settle alternate code fragments.

Redirect opportunities in physical offsets, no inherited lead IDs. Compare $0F034, $10AFF, $13702, $19BE1, $1ADCA against the accepted actor and interrupt code via alignment of RAM operands, local jumps and repeated routine boundaries. These look like overlapping versions with displaced absolute calls, so the effective CPU slot and surviving fragment endpoints need independent reconstruction before normal graph following. $1FB8B appears to duplicate the live sound wrapper with shifted addresses and incomplete edges. Compare $1FF50 mapper writes similarly. $0BDFC and $17D50 include short code-like fragments between repeated fields. Distinguish torn edges from intact functions. Single returns and tiny pairs remain uncertain where no independent extent or entry is evident. Also review room list and CHR references in commentary. No claim of terminal exhaustion.
ROM classification: 93.30% (244593 / 262160 bytes classified; 17567 bytes unknown).

52146 code and 192447 data bytes. All 1173 annotations include evidence. 68 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4374 | 3815 | 3 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 7680 | 512 |
| PRG 6 | 7462 | 724 | 6 |
| PRG 7 | 0 | 4370 | 3822 |
| PRG 8 | 485 | 2314 | 5393 |
| PRG 9 | 4601 | 2218 | 1373 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 5738 | 1750 | 704 |
| PRG 12 | 2432 | 4865 | 895 |
| PRG 13 | 2562 | 952 | 4678 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 5974 | 2037 | 181 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 07E28–07E2B (3)
- 0BDFC–0BFFC (512)
- 0DB5C–0DB5E (2)
- 0DC0D–0DC0F (2)
- 0DCBE–0DCC0 (2)
- 0F034–0FF22 (3822)
- 10AFF–12010 (5393)
- 1334C–1334F (3)
- 136CF–136D3 (4)
- 13702–13C58 (1366)
- 17D50–18010 (704)
- 195C2–195C3 (1)
- 19BE1–19F5F (894)
- 1ADCA–1C010 (4678)
- 1FB8B–1FC10 (133)
- 1FF50–1FF80 (48)

Sampled 5132 unique ROM opcode addresses including 3837 ordinary and 1295 additional artificial. Static paths carry no reachability claim.

## Round 1 — commentary active

Input [pass-001](pass-001-verification.json), [disassembly handoff](d1/handoff.md). No lead IDs consumed or produced.

## Round 1 — commentary complete

[Handoff and redirect questions](c1/handoff.md). Full pass-001 source covered, byte-identical verification and reading refresh complete. No lead IDs consumed. The three skipped actor frame pairs have direct indexed reads. The structural complement remains unchanged at 17,567 bytes in 16 intervals. No editorial audit.

## Round 1 — redirect active

Input pass-001, [commentary handoff](c1/handoff.md). No inherited lead IDs.

## Round 1 redirect complete

[Handoff](redirect/r1/handoff.md), [ledger](redirect/r1/ledger.tsv), [leads](leads.json). On unchanged pass-001, 17,567 unknown bytes. Alternate lower-slot analysis and exact internal branch checks resolved substantial fragments. Nine ready proposals totaling 17,535 bytes, 32 bytes deferred, no acceptance here. IDs r1-cells, r1-frames, r1-actors, r1-objects, r1-scenes, r1-coordinates, r1-final, r1-alternate, r1-fixed. Reels spin and exit tested. No toolkit issue encountered.

## Round 2 — disassembly active

Input pass-001, nine proposals from [redirect r1](redirect/r1/handoff.md).

## Round 2 disassembly, incomplete

[Handoff](d2/handoff.md), [verified checkpoint](pass-002-verification.json), [ledger](leads.json), [audit](d2/audit.txt), [toolkit report](toolkit-issues.md) — no toolkit issues found. Restored pass-001, validated and saved state, exported current map and verified byte-identical rebuild. All gains Static. Reused [scenarios](scenarios.json) including later bosses, reels and ending. No new execution claims. All nine leads verified.

- r1-cells verified 512. Maxima $90/B9/DA and $72/56/53 fit the successive four-byte and five-byte ranges exactly. Last cell ends before the shifted selector. File $1B1B1 saves and restores the bank around both calls. $BFD3 wraps at 40 then shifts twice, identifying prior $BFFC data as two ten-element sprite arrays.
- r1-frames verified 6. Identical AND 1, TAX, LDA absolute X, STA absolute Y, BNE series. Both possible values preserve nonzero through the store.
- r1-actors verified 5077. Bank 7 and 9 lower views align 47 local absolute controls and 281 branches. Timer, direction and signed coordinate pairs support actor roles.
- r1-objects verified 5392. Indexed position pairs and frame groups fall behind jumps and returns. Three DCE1 calls precede aligned word lists, two vectors at $116FC/$11712 feed record handling. Sparse fields remain generic.
- r1-scenes verified 115. The $A0 displacement from $1362F matches through $1376E except the relocated jump operand and call word. $1334C matches scene counter exits.
- r1-coordinates verified 695. Subtract chains at $17D51 and $17D5E recur at $17D79 and $17D7E. Three frame selectors relocate all three indexed origins each time.
- r1-final verified 893. Two complementary eight-byte patterns end at $19BE3 exclusive. $19C40 reads the signed sixteen-byte field between returns and motion updates.
- r1-alternate verified 4677. Three FD23 calls with 18, 4 and 19 words, both return transfers, indexed stage fields, RAM and PPU row increments and paired motion paths agree.
- r1-fixed verified 168. $7C shift differs only at six relocated writer operands within the wrapper. Both mapper paths converge at $FF4E. Additional two bytes at $1FF7D accepted separately. SEI CLD with following A9 occurs only twice in PRG, directly adjacent, following FF separator after a tail jump and matching the reset vector entry. This supports the two complete instructions without claiming the missing immediate or another live reset.

For redirect, compare nested tail displacements at $1FC07 against $1FC06 and the repeated selector loops. Test whether the overwritten sites establish a structural residue independently of the BPL destinations, which fail as current local control. Similar operand-only residues at $136CF, $17D66, $17E45 and $1FB8B match counterparts but lack intact starts. Distinguish an orphaned operand from a complete executable instruction or data. $7E28 and $17D50 include extra returns. $195C2 is bypassed by the adjacent BCS and tail jump. $1376F could be LDY #6 or an operand suffix. $19BE3 may continue the row field or precede STA as an immediate. $1200F, $1800B, $1C00F and $1FF7F meet independent starts without supported continuations. No terminal review claimed. Next full commentary then redirect.

ROM classification: 99.99% (262130 / 262160 bytes classified; 30 bytes unknown).

67289 code and 194841 data bytes. All 1271 annotations include evidence. 94 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4374 | 3815 | 3 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3835 | 1 |
| PRG 9 | 5971 | 2218 | 3 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6088 | 2095 | 9 |
| PRG 12 | 3307 | 4883 | 2 |
| PRG 13 | 6758 | 1433 | 1 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6142 | 2039 | 11 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 07E28–07E2B (3)
- 1200F–12010 (1)
- 136CF–136D0 (1)
- 1376F–13771 (2)
- 17D50–17D51 (1)
- 17D66–17D68 (2)
- 17E45–17E46 (1)
- 1800B–18010 (5)
- 195C2–195C3 (1)
- 19BE3–19BE4 (1)
- 1C00F–1C010 (1)
- 1FB8B–1FB8C (1)
- 1FC07–1FC10 (9)
- 1FF7F–1FF80 (1)

Sampled 5263 unique ROM opcode addresses including 3837 ordinary and 1426 additional artificial. Static paths carry no reachability claim.


## Round 2 — commentary active

Input [pass-002](pass-002-verification.json), [handoff](d2/handoff.md). All nine r1 IDs verified.

Round 2 commentary complete, [handoff](c2/handoff.md). Reviewed 1,285 regions and 2,144 units, byte-identical and refreshed. No new lead IDs.

## Round 2 — redirect active

Input pass-002, 30 residual bytes.

Round 2 redirect complete on pass-002. [Handoff](redirect/r2/handoff.md), [ledger](redirect/r2/ledger.tsv), [leads](leads.json). Reconsidered broken controls separately from shifted instruction fragments, isolated torn operands and derived PC-relative frame table spacing. 22 Static bytes proposed, 8 deferred, all 30 still unknown pending independent disassembly. [Counts](d2/counts.md) and execution unchanged. No toolkit issues found ([report](toolkit-issues.md)).

## Round 3 — disassembly active

Input pass-002, [r2](redirect/r2/handoff.md), nine ready proposals.

## Round 3 disassembly incomplete

[Handoff](d3/handoff.md). [Pass-003](pass-003-verification.json) rebuilt byte-identically. Restored pass-002, validated, saved and exported [current](../maps/current.json), SHA-256 b2ddd22e42df5abf700f923db8df411e08ded0b875c3dd812edc2bd1bf33bf5f. [Counts](d3/counts.md), [checks](d3/check.py), [audit](d3/audit.txt), [annotations](d3/apply.py), [redirect references](redirect/r2/audit.txt), [leads](leads.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Reused [scenarios](scenarios.json) through later stages, boss, duel, bonuses, reels and final message. No new execution or edits to RAM. No supported gameplay selector distinguishes these remnants. Forced entries would assume their alignment. All gains Static, 11 code and 11 generic data, no new reachability claims. Physical hex below unless CPU specified.

- r2-07e28 verified 3. Exact INC operand and return ending after paired $0366 exits, terminating at tile data. No independent carry setup for rotating the palette flag. Only the return is intact.
- r2-136cf verified 1. First 25 bytes against 1362F differ only at the relocated jump low byte. The STA high byte cannot begin SLO without swallowing JMP.
- r2-1376f verified 2. Both timer compare sequences match five bytes. 13893 targets the displaced indexed load site. LDY supplies neither the comparison input nor a used index.
- r2-17d66 verified 2. Exact 18-byte match from 17D30 including high store and following addition. LDY would replace the actor index and leave the difference uncomputed.
- r2-17e45 verified 1. Both masked selectors agree for 33 bytes except relocated indexed addresses. Threshold 3 explains the guard and frame choices.
- r2-1800b verified 3. Four matching load sites predict PC+$1B and the two following store bytes. The load ends at CPU $BFFD. No claim for the indexed target.
- r2-19be3 verified 1. The repeated display value and possible immediate both imply a noninstruction byte. EOR would absorb the established store.
- r2-1fb8b verified 1. Only two relocated writer operands differ over 15 bytes. LDX #1 in the counterpart supplies the upper sound bank. ORA would absorb JSR.
- r2-1fc07 verified 8 starting at 1FC08. Five-byte and three-byte tails repeat the same selector exit against the pattern boundary. NOP would discard DEX. Both signed backsteps enter prior operands at 1FBFC and 1FBFF. Keep numeric branches and separate fragment boundaries. This supports the two encoded exits without intact relocated loops.

Retain seven blocked r2-*-open IDs per [R2 review](redirect/r2/handoff.md). Additional check for 1800E–0F found no PRG bank starts with 03, even before constraining MMC3 mode. This excludes the sibling store destination across the slot, leaving a torn prefix versus a different store unresolved. At 1C00F the next fixed byte would target zero page $20 but the alternate branch still enters a field. At 1200F the JSR partner and return are unestablished. 1FF7F would overlap reset and immediately lose the loaded value. For redirect consider whether a torn instruction prefix known from independent alignment has a defensible structural representation without consuming bytes of the following region. The lone returns at 17D50 and 1FC07 lack the matching operation suffix at 7E2A. Both would require an extra one-byte displacement independent of the following shifted match. At 195C2 the branch skips the return and SendSound consumes the caller's return. No positive discriminator against leftover bytes. Next full commentary and redirect.

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

67300 code and 194852 data bytes. All 1283 annotations include evidence. 94 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4375 | 3817 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3835 | 1 |
| PRG 9 | 5971 | 2221 | 0 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6091 | 2098 | 3 |
| PRG 12 | 3307 | 4884 | 1 |
| PRG 13 | 6758 | 1433 | 1 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6149 | 2041 | 2 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 1200F–12010 (1)
- 17D50–17D51 (1)
- 1800E–18010 (2)
- 195C2–195C3 (1)
- 1C00F–1C010 (1)
- 1FC07–1FC08 (1)
- 1FF7F–1FF80 (1)

Sampled 5263 unique ROM opcode addresses including 3837 ordinary and 1426 additional artificial. Static paths carry no reachability claim.

Pass-003 non-code total includes 63,217 Data, 131,072 Image and 563 Padding bytes. No explicit Unknown regions. All eight unresolved bytes are gaps.

## Round 3 — commentary active

Input [pass-003](pass-003-verification.json), [handoff](d3/handoff.md).

Round 3 [commentary](c3/handoff.md) complete. 2,149 units reviewed, byte-identical rebuild and refreshed reading copy. No lead IDs changed.

## Round 3 — redirect active

Input pass-003, seven r2 open IDs, eight residual bytes.

Round 3 redirect complete on pass-003. [Handoff](redirect/r3/handoff.md), [ledger](redirect/r3/ledger.tsv), [leads](leads.json). 67,300 code, 194,852 non-code, 8 unknown unchanged. Cross-slot partner and overlap review proposes five Static generic data bytes in r2-{1200f,1800e,1c00f,1ff7f}-open. Isolated returns r2-{17d50,195c2,1fc07}-open remain blocked. Zero accepted here. Reused later gameplay and ending coverage, no new execution. Next independent disassembly review. No toolkit issues found ([report](toolkit-issues.md)).

## Round 4 — disassembly active

Input pass-003, [r3](redirect/r3/handoff.md), four improved proposals.

## Round 4 disassembly incomplete

Restored pass-003. Validated and saved internal state, exported current map and verified byte-identical [pass-004](pass-004-verification.json), map SHA-256 e2801db948fa779face427443a839697bcd9058ffb5c060be23d3f6d3722b23a. All 1,283 prior regions preserved. Added five Static generic Data bytes. No reachability changes. Reused [scenarios](scenarios.json) through later stages, boss, duel, reels, credits and final message. No new gameplay or RAM edits. No supported route distinguishes these isolated bytes and forcing entry presupposes code. No toolkit issues found ([report](toolkit-issues.md)). See [handoff](d4/handoff.md) and [checks](d4/audit.txt).

- r2-1200f-open verified. Bank 8 $9FFF, 1 byte. Three scan exits converge on the final JSR. The caller at $11E5F suggests an index load, but the physical neighbor starts title dispatch. Only bank 11 aligns +1. That code replaces X and flags immediately and indexes $9927 in a demonstrated [10,11,14,15] crossing from JSR $C17D. Bank 8 there supplies object fields instead of the bank 10 Boolean lookup. Neither service aligns in 11. Only bank 0 aligns both, with audio operations and a jump into the lower slot. Combined evidence supports residue whether inline or a torn LDX. No specific operand inferred.
- r2-17d50-open blocked. Bank 11 $BD40. Previous RTS ends the high store. Shifted subtraction predicts SEC here. Direct word matches span audio operations. No independent exit sequence supports another return versus surviving data.
- r2-1800e-open verified. Bank 11 $BFFE, 2 bytes. Four matched load/store pairs predict 99 04 03 BD. No slot provides 03. Fixed $20 would yield a PPU write followed by INX and NOP inside a probe call. Bank 11 would yield a mapper write followed by unrelated actor setup. Keep the torn prefix as residue.
- r2-195c2-open blocked. Bank 12 $B5B2. SendSound consumes the return after JMP $FB25. The branch skips this byte. This precludes ordinary fallthrough but leaves a redundant explicit return versus residue. No parallel sound exit establishes it.
- r2-1c00f-open verified. Bank 13 $BFFF, 1 byte. Caller copies horizontal speed after input and jump handling. A mask isolates direction before 85. No slot supplies AltFacing $6C. Fixed $20 aliases the saved return low at $1B834 and skips the probe opcode. $C088 lands in a field. Only bank 11 aligns both continuations, reloading the actor index and preparing graphics instead. Torn store residue, target uncertain.
- r2-1fc07-open blocked. Fixed $FBF7. Preceding RTS closes the selector loop. The shifted exit would require F0 at $1FC06 where 60 stands. The later backsteps enter operands elsewhere. A separate return and unrelated residue still fit.
- r2-1ff7f-open verified. Fixed $FF6F, 1 byte. Both copies of 78 D8 A9 are adjacent at the reset vector destination and just before it. An overlapping immediate consumes SEI and loses A/N/Z to the reset load after CLD. This supports a bounded cut before $FF70.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

67300 code and 194857 data bytes. All 1287 annotations include evidence. 94 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4375 | 3817 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3836 | 0 |
| PRG 9 | 5971 | 2221 | 0 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6091 | 2100 | 1 |
| PRG 12 | 3307 | 4884 | 1 |
| PRG 13 | 6758 | 1434 | 0 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6149 | 2042 | 1 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 17D50–17D51 (1)
- 195C2–195C3 (1)
- 1FC07–1FC08 (1)

Sampled 5263 unique ROM opcode addresses including 3837 ordinary and 1426 additional artificial. Static paths carry no reachability claim.


## Round 4 — commentary active

Input [pass-004](pass-004-verification.json), [handoff](d4/handoff.md).

Round 4 [commentary](c4/handoff.md) verified, reading refreshed. 1,290 regions and 2,149 units, no lead changes.

## Round 4 — redirect active

Input pass-004. Three remaining possible returns.

Pass-004 [R4 review](redirect/r4/handoff.md) compared exits, shift lengths and sound skip paths. Three blocked, zero ready. No toolkit issues found.

Pass-004 [panel reassessment](redirect/r4-panel/handoff.md). Checked A074, saved returns, phase words and palette boundary. Correction r4-panel-withdraw ready for independent review. No changes to classification here. No toolkit issues found.

## Round 5 — disassembly active

Input pass-004. Review [r4-panel-withdraw](redirect/r4-panel/handoff.md) for consistent treatment of isolated return opcodes.

## Round 5 disassembly incomplete

Verified r4-panel-withdraw on pass-004. Superseded r1-alternate only at file $1B1D7, PRG 13 $B1C7 in [?,13,?,?]. Shortened Static region 1253 from 375 to 374 bytes through file $1B1D6. All other regions and views unchanged. Validated and saved state, exported current map and verified a byte-identical [pass-005](pass-005-verification.json).

Reproduced the [panel audit](d5/audit.txt) and independently [checked](d5/apply.py) raw branch encodings and direct transfers ([results](d5/results.txt)). Even allowing arbitrary instruction boundaries, no local relative branch encodes this target. The three absolute transfers at $06F00, $06F07 and $06F75 execute in the bank 3 window under the mapped contract. Phase $B133 calls $B1B7 with saved $B145. The palette load masks to 32 entries beginning at $B1C8. JMP $A074 enters ADC with palette A, bypassing CLC and LDA. Under unchanged upper mapping and ordinary nonoverlapping queue operation, $A633 balances its temporary push and inner calls, returning to $B146. No supported reason to resume at $B1C7. A computed entry remains possible. The lone 60 fits a redundant return or spare data, without enough structure to choose either.

Retain r2-17d50-open, r2-195c2-open and r2-1fc07-open as blocked per [R4 comparison](redirect/r4/handoff.md). Removing an unsupported analogy adds no independent alignment. Reused [scenarios](scenarios.json) including ordinary street play and artificial boss, balloon duel, reels, credits and final message. No new execution claims or edits to running state. Forcing entry cannot distinguish these roles. Next full commentary should retire ReturnFromPanel, preserve the uncertain service description and review the raw gap. Redirect can reconsider on independent exit alignment, bank-correct reference or non-code evidence. No toolkit issues found ([report](toolkit-issues.md)).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

67299 code and 194857 data bytes. All 1287 annotations include evidence. 94 labels. 10795 bytes of fetched instructions including operands across samples.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4375 | 3817 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3836 | 0 |
| PRG 9 | 5971 | 2221 | 0 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6091 | 2100 | 1 |
| PRG 12 | 3307 | 4884 | 1 |
| PRG 13 | 6757 | 1434 | 1 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6149 | 2042 | 1 |
| CHR 0–15 each | 0 | 8192 | 0 |

Unknown physical file intervals in hex, upper end excluded

- 17D50–17D51 (1)
- 195C2–195C3 (1)
- 1B1D7–1B1D8 (1)
- 1FC07–1FC08 (1)

Sampled 5263 unique ROM opcode addresses including 3837 ordinary and 1426 additional artificial. Static paths carry no reachability claim.


## Round 5 — commentary active

Input [pass-005](pass-005-verification.json), [handoff](d5/handoff.md).

Round 5 [commentary](c5/handoff.md) verified, 2,149 units, refreshed reading. No changed lead IDs.

## Round 5 — redirect active

Input pass-005, four isolated bytes including withdrawn panel return.

Round 5 redirect complete, ROM incomplete. [Review and exact complement](redirect/r5/handoff.md) on pass-005. Tested saved return encodings using the panel's paired pushes. No bank-correct continuation emerged. Added blocked r5-1b1d7-open and updated blocked r2-17d50-open, r2-195c2-open and r2-1fc07-open. No ready leads or changes to D5 totals, four unknown bytes. No toolkit issues found. 22 GiB free, no scratch created.

## Round 5 terminal handoff — classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Coordinator review](terminal.md) accepts the [R5 rejection review](redirect/r5/handoff.md) after checking primary transfer, shift, sound and panel evidence. No ready leads. The four unresolved IDs remain recorded for reopening if independent evidence appears. [Pass-005](pass-005-verification.json) is the current checkpoint. The internal store and stock map validate. Direct interval accounting confirms 67,299 code and 194,857 non-code bytes. Frozen state and map digests match current inputs.

[Editorial acceptance](../commentary/editorial-audit.md) passed on the current source. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the final source hash and input image. The refreshed [reading copy](../commentary/reading-after.asm) contains that source. Checked 1,291 regions, 2,149 units and all 30,936 instructions. No toolkit issues found ([report](toolkit-issues.md)).

[Document selection](../archive-options.json) includes 36 additional final documents, retaining the round handoffs, counts, investigation plans, prior reviews and conclusions. The 12 omitted files are byte-identical copies of the three commentary instruction files from four earlier rounds. No archive or publication performed. Disk check showed 22 GiB free and no scratch directory.

## Round 6 disassembly — user-authorized exception

Pass-005 state, map and ROM hashes matched. Independent physical coverage and sorted region boundaries agreed on exactly [[97616,1],[103874,1],[111063,1],[130055,1]] in decimal [file offset including header, length], four bytes within the ten-byte limit.

| File | PRG | CPU | Prior unresolved lead |
|---|---:|---|---|
| $17D50 | 11 | $BD40 | r2-17d50-open |
| $195C2 | 12 | $B5B2 | r2-195c2-open |
| $1B1D7 | 13 | $B1C7 | r5-1b1d7-open |
| $1FC07 | 15 | $FBF7 | r2-1fc07-open |

Each $60 could be an RTS or spare byte. The user explicitly authorized generic Data with Manual provenance for these four bytes only. Meaning and code versus data remain unresolved. No structural proof, reachability claim, new research or lead resolution. See [prior assessment](terminal.md).

Map coverage including exceptions

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed structural count unchanged at 67,299 code and 194,857 non-code, excluding four exceptions

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Annotation](d6/apply.py) added IDs 1288–1291 at zero confidence without labels or execution views. The first comparison overlooked the automatic next_id increment. [Resumed verification](d6/finish.py) confirmed that increment and all prior records unchanged before export. [Validation](d6/results.txt) passed. Saved state, current export and [byte-identical checkpoint](pass-006-verification.json) share map SHA-256 e1c25f71fecd7587584b120bc0bf6b563b98dea2ba8df36ef53492bcc4de573e. No toolkit issues found ([report](toolkit-issues.md)).

Each bank has zero unmapped bytes. Proven counts stay separate from Manual exceptions.
| Bank | Proven code | Proven non-code | Manual exception |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4375 | 3817 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3836 | 0 |
| PRG 9 | 5971 | 2221 | 0 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6091 | 2100 | 1 |
| PRG 12 | 3307 | 4884 | 1 |
| PRG 13 | 6757 | 1434 | 1 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6149 | 2042 | 1 |
| CHR 0–15 each | 0 | 8192 | 0 |

[Round 6 handoff](d6/handoff.md)

## Round 6 commentary

[C6](c6/handoff.md) reconciled pass-006 with the [prior review](round-5/commentary/editorial-audit.md). All regions and units reviewed. Byte-identical rebuild and refreshed reading copy. Input and output checkpoint pass-006. No lead changes.

## Round 6 redirect closure

[Pass-006 check](redirect/r6/handoff.md) confirmed contiguous coverage of all 262,160 bytes. The four Manual Data exceptions remain separately blocked on structural evidence. No new research, proposals, lead updates or map changes. Editorial acceptance pending coordinator review.

## Round 6 terminal handoff under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map covers the whole ROM under the user-authorized exception. Structural evidence covers 262,156 bytes. The four Manual Data entries remain ambiguous between RTS and spare bytes. See [D6](d6/handoff.md) for exact ranges and [R6](redirect/r6/handoff.md) for the four unresolved [lead IDs](leads.json). No structural finding supersedes the [prior assessment](terminal.md).

[Pass-006](pass-006-verification.json) and the [commentary rebuild](../commentary/verification.json) both matched the original ROM. State and portable map validated. The [strict audit](../commentary/audit.json) and [editorial review](../commentary/editorial-audit.md) passed with 1,291 regions and 2,149 units. The [reading copy](../commentary/reading-after.asm) is current. No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) retain the fallback, game profile and 42 additional documents. All 15 omissions are identical copies of commentary instructions. Disk check showed 22 GiB free with no scratch directory. No archive, cleanup or publication performed.
