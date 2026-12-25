# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 structural evidence

[Vector discovery](r1/vectors.json) used reset $FFE0, NMI $C68F, IRQ $C7B0 in initial [0,1,14,15]. Validated interrupt prologues and reset SEI/PPU setup jumping $CCC6. Static-only 23 candidates, no diagnostics, conservative stops on mapper effects. $C000/$C00F select slots 0/1 with MMC3 R6/7, NMI $C758 area temporarily selects bank 11 and restores shadows $1D/$1E. $24 used for CHR inversion, fixed slots 14/15 across observed execution. [Classification script](r1/classify.py) extends contextual roots with direct calls, ordinary returns, jumps and both branch successors. [Paths](r1/paths.json) maps physical instruction starts to PC, working banks (null means unspecified), first observation file stem or null, and incoming static parent offset or fetch. For manually seeded entries the parent can indicate representative dispatch group or self for local contract. Use map views for minimum required static bindings. Static flow is structural only. Never infer cross-window execution from a bank-select write alone.

- $CDFD doubles $0456,X splitting at carry to $E5A4/$E6A4, paired loads feed JMP ($4B). 167 words to physical $1E702, exclude self-table $E5A4 placeholders as handler roots. Handlers access indexed object fields and state flags, return/tail-call or branch through common updates. $CD8E loop saves shadow $D2/$D3 to arrays after handler. Similar bounded dispatch in bank 4 $9263, $9392, $9EC6 and bank 5 $A5DB (split); bank 7 $8420, bank 11 $82E2 masked 32 commands, fixed $C7C0 and $CB55. Tested targets against instruction boundaries, coherent subroutine tails, neighboring data and register contracts. Candidate $F087 rejected as additional cinema pointer because it targets inside $8342 instruction. No exotic opcodes required. Five overlaps physical $9914/$9B61/$9E21/$9FB7/$A7F6 enter BIT operands to execute INC/LDA/ORA/LDA/TYA and converge. Linear map retains BIT, paths retain both.
- Fixed $C617/$C61A/$C61D use bank 4 routines with bank 6 stage tables. $C204/$C20D reach scrolling at $862C. $C5B3 reaches $88F2, which selects bank 6 while retaining 4. $C661 calls $8BB5 for stage $2F. Other narrow contracts in map include bank 4 $8C9B palette loop, bank 5 $A52C bitset, bank 11 $8649 INY/JMP $8203 stream skip in command-handler run. Static role, no claim of actual selection.
- Data review [check](r1/check.py), [gaps](r1/gaps.py), [review](r1/review.py), [region rules](r1/build.py). Compared indexed references, runs, repeated byte fields and candidate official-code stretches to control flow and surrounding verified boundaries. Examples of false decodes include attribute bytes 01/41/81/C1 at $331E, F8 grids at $127D1 and repeating F7/F8 music at $18678 and $1A5D8. Bank 4/5 switch among room data banks 0–3 and stage index tables in 6. Cinema driver 7 uses 8–10 with records, grids and English fragments. Audio 11 uses 12/13 with repeated note streams. Generic blocks include heterogeneous formats, FF tails and unresolved semantics. Code-adjacent data anchored by returns, jumps, direct operands, regular strides, parallel arrays or explicit vector consumers. Header and CHR by iNES extent and pattern usage. No inferred natural coverage.
- Residual physical $1D30E ($D2FE, bank 14) and $1E3CB ($E3BB, bank 15) each $60 after JMP $8016, followed by independently entered code. Neither has supported direct entry or fall-through. PRG word search for $D2FE gave only unrelated bank 9 grid $12D4E, none for $E3BB. Both fit a repeated handler ending, but whether redundant epilogue versus intervening data remains unresolved. Redirect should compare the 44 physical occurrences of 4C 16 80 60 in the object engine, distinguish independently entered returns from unentered suffixes, test handler boundaries, stack contracts and adjacent dispatch states including $D2E3→$D2FF and $E39F beside shared $E3BC. Need independent structural support beyond a lone RTS. Not a terminal rejection. No unchanged gameplay retry recommended.

### Pass 001 • disassembly handoff
No incoming leads. [Internal store](state.json), [portable export](../maps/current.json), [checkpoint](../maps/pass-001.json), [verification](pass-001-verification.json), [source](../generated/pass-001/game.asm). RPC validation, save and export succeeded [log](r1/validation.log). pass-001 verifies byte-identical, input SHA256 49846b57fee22ae0e3ad86db5b9220f5f78b94317316135cbd71f12de4fb6458, map SHA256 7b75420f717051050bf3838a7558cfafc3ea002cb2dbe442bc65896a8b3beaeb. 25,330 code, 236,828 data incl. header and CHR. Confidence 1 for fetch and .97 for static classification, meanings less certain. All 760 regions have evidence, 33 initial labels. Commentary and full source review pending.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) record inputs and gains. NES-01 confirmed API documentation mismatch, full buttons arrays work, no blocker or other findings [report](toolkit-issues.md). Bounded instruction windows, capacity zero by design, detail discarded but aggregate drops zero, each restore clears trace. First 180-frame startup attempt timed out at cycle 2071588, pre-reset contextual pages probe/probe2 retained. Reproduce that prefix via cycle budget rather than wall clock. Then idle 230 frames from reset and replay recipes. Raw calls in r1/routes.json through test used ignored button/pressed form. From real onwards use buttons. r1/cin.snapshot is a clean same-build local snapshot. JSON per scenario contains RAM, summary, state and fetched contexts, cumulative until next clear.

Normal inputs reached 1-1A and combat. From cin at [7,8,14,15], patch stage $5F before Start exits cinema via $81AB and returns through $C281 to $C587. $CB55 dispatch and $CC05 initialization, bank 4 indexes bank 6 with $5F. Ten separate loads confirmed by distinct HUD, playfields and sampled execution, including later stages and boss rooms. See r1/stage*.ppm and r1/boss.ppm. From title [4,5,14,15] set $E2=$12 before $AA5C increments it. $E52F/$E539 pair last victory $2F with scene $13. r1/credits.json confirms $0402=$13, cinema [7,8,14,15] and r1/credits.ppm shows opening of ending. No natural victory, full credits or manual late-stage clears claimed. Diminishing new roots (stage5 zero, stage29 36), additional ordinary play unlikely to separate remaining one-byte cases.
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Incomplete. 760 regions with evidence. 4843 unique physical instruction starts cover 10317 bytes in bounded traces, including RAM-edited branches. 10315 bytes represented as Observed in the map (overlapping BIT alternative at $9FB7 retained separately in paths).

|8 KiB bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|7669|523|8192|0|
|PRG 5|2989|5203|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4170|4022|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1737|6455|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|7339|852|8191|1|
|PRG 15|1426|6765|8191|1|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

### Pass 002 • structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Independent decode and comparison](r2/review.log) in MMC3 [4,5,14,15] plus [redirect conflicts and references](redirect/r01-tails/review.md) support both [leads](leads.json). JSR $CDFD leaves the return to $CDB6 across indirect dispatch. An RTS here requires no additional register setup. The jumps to $8016 bypass both bytes. Neither has known entry. Their exact positions between independently bounded blocks, longer matched handler structures and 42 analogous branch-targeted exits favor redundant code over isolated literals. No reader or alignment pattern supports data. An indirect reader remains theoretically possible.

- Verified R1-D2FE at physical $1D30E in PRG 14, Static RTS (.83). Unlike $D453, no conditional exit here. $D43C demonstrates that the jump alone predicts no particular suffix. Stronger evidence spans both sides of the gap. Like $D975, this follows aim, face, state and animation setup. The separately dispatched next state $2A consumes the timer. Its first 21 bytes agree with $D976 through JMP $8DF7 except the displacement to the local return.
- Verified R1-E3BB at physical $1E3CB in PRG 15, Static RTS (.89). $E39F matches $E2F6 through its conditional return across 29 bytes with four changed immediates and a branch displacement. The branch now goes to $E3D3. $E34A and $E380 establish the next block at $E3BC. Revisit either only on conflicting structural evidence.

[Validation and export](r2/validation.log), [state](state.json), [current map](../maps/current.json), [pass-002](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Map SHA256 e0f4df40f5d1f49abb452f2618019727e09b71e9f99116adc4fc84f8eb66b82c. All prior regions preserved. Interval union covers full input, 762/762 regions with evidence, 35 labels. Code 25,332 and data including header and Image 236,828. Each listed bank has 8,192 classified and 0 unknown. Header has 16 data, 0 code and 0 unknown.

|Bank|Code|Data|
|---|---:|---:|
|PRG 0–3, 6, 8–10, 12–13 and CHR 0–15 each|0|8192|
|PRG 4|7669|523|
|PRG 5|2989|5203|
|PRG 7|4170|4022|
|PRG 11|1737|6455|
|PRG 14|7340|852|
|PRG 15|1427|6765|

Reused [scenarios](scenarios.json) through boss and ending entry with RAM shortcuts. No new execution. Forcing entry cannot resolve these bypassed returns. 4,843 instruction starts, 10,317 traced bytes, 10,315 mapped Observed. [NES-01](toolkit-issues.md) remains one confirmed documentation mismatch with buttons workaround, no blocker or new findings. 22 GiB free, scratch 284 KiB. Commentary unchanged. Migrate the two raw singleton intervals and refresh full review before editorial completion.
