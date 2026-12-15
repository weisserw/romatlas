# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 • disassembly handoff, incomplete

ROM classification: 100.00% (196617 / 196624 bytes classified; 7 bytes unknown).

Rounded percentage only. Internal state has 268 Static regions. Code 23,611 and non-code 173,006 (Data 20,825, Text 18,841, Image 132,800, Padding 540). No incoming lead IDs. No natural reachability inferred from static structures. Counts by physical 8 KiB bank follow.

|Section|Classified|Unknown|Code|
|---|---:|---:|---:|
|Header|16|0|0|
|PRG 0|8189|3|7035|
|PRG 1|8191|1|4430|
|PRG 2|8192|0|2806|
|PRG 3|8192|0|85|
|PRG 4|8192|0|2806|
|PRG 5|8192|0|85|
|PRG 6|8189|3|5883|
|PRG 7|8192|0|481|
|CHR 0–15 each|8192|0|0|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically to 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. RPC map.validate passed, [state](state.json) saved and [current](../maps/current.json) exported. Verified [map](../maps/pass-001.json) SHA256 c861f152928f552aab38e475f531abb3ac2d069d7ee4b7daffd593333bc3f255, [source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document natural Rookie gameplay and pause, then artificial quarter advancement to overtime and both win and loss, salary, initials and title return. Sparse aggregate windows produced 2,453 unique physical ROM starts, all reconciled against instruction boundaries. No aggregate drops, detail intentionally disabled. Observed contexts [0,1,6,7] and [2,3,6,7]. No direct edits of ROM or registers. [Flow](flow1.py) and [mapping](map1.py) document static inference, not resume commands. See [investigation](investigation.md) for residuals, table contracts and overlap caveats.

Redirect questions in physical half-open hex intervals, all still unclassified. $1572–1575 (CPU $9562) SEC/BCS to $9577 loop tail after signed table, $2426–2427 ($A416) isolated RTS between JMP and taken branch target, $C22A–C22D ($C21A) apparent JMP $5000 beside callback thunk. No supported entry or data pattern established for these fragments. Revisit possible alternate entry conventions and related copies. Further routine gameplay offers little leverage here.

### Structural evidence and limits

Physical coordinates include the 16-byte header. In flow1.py and map1.py only, internal p is file offset minus 16. MMC1 lower pairs map at $8000, upper 6/7 at $C000. Header and CHR layout checked against file size, 32 pattern pages each with 86–248 distinct aligned tiles. Static discover_context on $FF00, $FF70 and $FF89 with [0,1,6,7], observed disabled and budget 500 yielded 12 candidates, no diagnostics, stopping at bank changes and calls. $07FD NMI is RAM, installed as JMP $FF70 at reset, indirect $0013 initialized to $C187. $FF3B calls $0100 after copying 22 bytes from $FF5A. $C9B1 serial writes select PRG. $FF8D synthetic return and inline triple contract has no direct JSR sites found. Alternate reset images are classified under upper-slot views only, with no assertion of power-up in those banks. Bank pairs 2/3 and 4/5 are byte-identical, only 2/3 seen called by the $E2F6 wrappers.

After direct closure, $C220 and $C412 consume four bytes by stacked return +5, $C3DE takes a destination and FF-terminated stream. Excluded 35 inline records before promoting paths. $C296 split arrays cover $F8–FE by explicit comparisons. Gameplay $A904 and $AC94 skip zero and load biased split arrays before $A8FF, 15 pairs each constrained by bases and adjacent handler code. $B0DC dispatch uses seven pairs. Four audio channel interpreters stack high then low and RTS, so add one to each encoded word. Parallel bases spaced 18 and aligned handlers delimit each block. All 13 instruction overlaps are BIT absolute skipping alternate two-byte loads. Source prints the enclosing BIT, alternate starts documented in map evidence. Unreferenced routines assessed by their interfaces and downstream tails, not legal decoding alone. $9018 HUD callback fetches covered the principal omission of direct flow. Further mixed data checked for adjacent code, references and patterns including signed pairs, counted PPU transfers, recurring 251-byte encoded credits and audio command streams. See individual region evidence for limits.

The $0527 quarter counter is initialized at $8148, incremented at $836D and compared with five before testing $0600..03 for a tie. $826E tests $04F7, $8F27 initializes the countdown. $8747 overwrites direct RAM score edits before statistics, motivating the successful decimal-source patch. Natural play confirms court action only, not the late outcomes. Sparse traces are [court](../traces/court.json), [combined overtime setup](../traces/final.json), [winning advance](../traces/ending.json) and [losing advance](../traces/loss.json). Each stores contextual instruction roots with hits and summary. Disabled detail dropped 270228, 450354, 270923 and 180608 events respectively. First exploratory 120-frame continuous trace hit the 120s bound, discarded. Replay from clean pre.sav after correcting end-of-page handling used new aggregate windows. Disk at handoff 24 GiB free, scratch under 6 MiB.

For $9562, the preceding two five-element mirrored step sets are covered by $9532/$953A and $9551. The following three bytes could be a force-branch into DEY/BPL with Y and $38 supplied, but the established entry $9565 initializes both separately. For $A416 the nearby JMP ends immediately before it and BNE skips over it. For $C21A the adjacent $C21D thunk is independently called from $C1E8, while $5000 is outside ordinary onboard PRG and RAM. No cross-reference, replicated stub or repeated data signature was found for the three intervals. These are investigative questions, not rejected structural facts.

## Round 2 · disassembly handoff, incomplete

ROM classification: 100.00% (196620 / 196624 bytes classified; 4 bytes unknown).

[Pass-002](../maps/pass-002.json) follows pass-001. RPC map.load restored the previous store. map.validate, save and export passed. [State](state.json), [current](../maps/current.json) and checkpoint match SHA256 81f51ab8baecac259c962043260268c8e0226ce4630cb558fe8e2a6cbf08cecc. Stock validation and [byte-identical rebuild](pass-002-verification.json) of [source](../generated/pass-002/game.asm) passed, ROM 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. All 277 Static regions have evidence. Non-code includes 19,791 Data, 18,841 Text, 133,834 Image and 540 Padding.

|Physical section|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7038|1154|8192|0|
|PRG 1|4430|3761|8191|1|
|PRG 2|2806|5386|8192|0|
|PRG 3|85|8107|8192|0|
|PRG 4|2806|5386|8192|0|
|PRG 5|85|8107|8192|0|
|PRG 6|5883|2306|8189|3|
|PRG 7|481|7711|8192|0|
|CHR 0–15 each|0|8192|8192|0|
|Total|23614|173006|196620|4|

[Edits and independent checks](map2.py), [results](map2.log), [lead history](leads.json), [prior structural evidence](redirect/r1-contracts/review.md). File ranges below exclude the end. Effective slots [0,1,6,7].

* **R1-SCAN verified** · File $1572–1575, CPU $9562. The mirrored steps occupy only indices 0–9. The ordinary scan stores X at $38 and returns a hit Y with carry clear. Pair comparisons preserve both indices and scratch. SEC and BCS skip initialization to precisely $9577 DEY. Entering one byte later would restart the scan on clear carry. SEC ensures exhaustion at Y=0, where no new comparison intervenes. Checked the eleven formations and [abstract scan](redirect/r1-contracts/check.py) against the loader and pair returns. Independent width/depth model with asymmetric widths and 1,372 coordinate cases covered 32 hit sets, 48 distinct continuations and 12 final-slot hits. Inactive slot zero can return false clear carry via CPY, limiting this contract to active players. No known resume call or fetch. Retain Static unless contrary evidence appears.
* **R1-GRID verified** · Replaced seven prior regions with 15 intervals covering the same 1,313 bytes. $CB3B through $CB97 supply four X by Y rectangles and one sparse grid. $CA0F handles Y wrap. $CA41 advances both indices even over blank cells, reads $CA8B attributes only for 50 occupied cells within 63 available slots. File $CA9B–CB2B is OpeningSpriteAttributes. Eight genuine 36-byte sound tables unchanged. $E8AA–EB3E holds 660 tile indices. $EB3E–EB45 remains generic zero Data before the credit motif. The $23C0 transfer counts 64 and the fade copies 32 descending. Badge, caption and portrait loops give 7×6, 14×7 and 8×12 grids with 7/8 badge and 28/64 portrait OAM slots used. Further change needs conflicting consumer evidence.
* **R1-GUARD and R1-HOOK remain blocked**, no unchanged retry. $2426–2427 ($A416) lacks the exit convention of the [branched return comparators](redirect/r1-contracts/compare.log). The tail transfer and branch around this byte permit a spare literal or old return. $C22A–C22D ($C21A) could encode an external jump or literals. $5000 lacks onboard storage and the installed hook uses $C21D. No independent data pattern in either gap. Reopen on a discriminating stack/entry contract, matching replica or reader.

[Scenarios](scenarios.json) already cover court play, pause, artificial overtime and both outcomes, salary and title return, natural attract credits and demo. No distinct campaign or unvisited terminal route indicated. No new play or debugger edits. Deduplicating the four prior gameplay and three attract samples gives 2,843 physical ROM instruction starts across mixed natural and artificial windows. None selects the new entry. No broader reachability inferred. Commentary still on pass-001 pending full pass-002 review. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 24 GiB free, scratch 5.2 MiB.

## Round 3 · pass-003

[Manual fallback record](manual-fallback.md) and [counts by bank](progress.md#round-3--disassembly-handoff--pass-003). Only the verified complement at file $2426 and $C22A–$C22C inclusive changed under explicit user direction. R1-GUARD and R1-HOOK remain structurally ambiguous. No leads retried. PRG 1 now has 4430 Code and 3762 non-code bytes, PRG 6 has 5883 and 2309. All other banks unchanged. Zero unknown bytes. [Byte-identical verification](pass-003-verification.json) passed.

## Round 3 final disposition

The [user-authorized fallback](manual-fallback.md) closes the pass-002 complement as Manual Data of unknown meaning. File $2426 could be a former return or a literal. File $C22A through $C22C inclusive could be an external jump or literals. No new evidence resolves either interpretation. All 196,620 prior Static bytes retain their classifications. [Pass-003](../maps/pass-003.json) covers all 196,624 bytes. The [final audit](../commentary/audit.json) and byte comparison passed.
