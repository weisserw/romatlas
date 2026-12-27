# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly | pass-001 | incomplete

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

Counts use the physical union in the internal store. The 16-byte header is data outside PRG. Each row is one effective 8 KiB bank. Data includes Image and Text.

| PRG | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|8192|0|
|7|476|7716|8192|0|
|8|6379|1813|8192|0|
|9|1947|6244|8191|1|
|10|4169|4023|8192|0|
|11|167|8025|8192|0|
|12|4076|4116|8192|0|
|13|2941|5251|8192|0|
|14|7523|669|8192|0|
|15|6002|2186|8188|4|
|Full file|33680|97403|131083|5|

No incoming leads. [Baseline](baseline-verification.json) verified once. Internal map validated, saved and exported. [Checkpoint verification](pass-001-verification.json) passed validation, fresh generation and byte comparison for [map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). Map SHA-256 9b1ec28111b817780667e8610c3bce736e6165a35222568b9aa2909959889646. 910 regions carry evidence and 81 labels precede commentary. Execution samples cover 2797 unique opcode positions spanning 5775 bytes, including 1191 positions and 2462 bytes only after edits. Other code is static. [Scenarios](scenarios.json) include ordinary movement and inventory plus edited Period 7-1, final boss and END. [Build logic](pass-001/build.py) and [context observations](pass-001/contexts.json) preserve the accepted structural batch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence and decisions

Use 16 KiB mapper page numbers here. Page k runs at $8000 with effective banks [2k,2k+1,14,15]. Page 7 is fixed at $C000, so its views omit any assertion about low banks. Physical offset is $10 + k*$4000 + (CPU & $3FFF). $CCEA reads the bank index from $FFF0,X and writes the same value. $14 holds the selection. Reset initializes under [0,1,14,15]. Vectors give $CF75 register save and PPU NMI, $C0D0 reset with two vblank waits and RAM clear, and $FFF9 RTI.

- Static discovery with 15000-instruction cap yielded 3548 candidates without truncation. Unknown low-window jump targets from fixed stubs and indirect dispatch are expected. [Build logic](pass-001/build.py) extends from these entry contracts and [sampled instruction offsets](pass-001/contexts.json), using toolkit opcode lengths. Sequential code, both branch paths, direct transfers and ordinary call returns remain physically local or enter fixed space. Fixed code never supplies an assumed switchable target without a separate page contract. No conflicting instruction starts or unofficial paths in the retained graph. The script records initial-pass construction only and guards against running on an annotated store.
- The aligned JMP services at fixed $C000, page 6 $8000, page 5 $8000 and $B000, and page 3 $AF00 have matching callers after selects, separate coherent handlers and common returns. Examples include $C15B to page 3 $AF03, $C17F to page 5 $B000, $C2C8 to page 4 $8000, and $C130 to page 6 $8021. $C49C is the synthetic return from $C48D. Fixed $C573 brackets a timing loop with scroll writes, $CF6C complements $CF63, $E01C scans six object slots like $E045 and calls collision test $E060. $F295 supplies a one-unit entry to the energy adjustment at $F297. Page 6 $A1E0 combines masked position and scroll as in fixed $F06B. $AA6F sets PPU destination and rejoins the screen writer.
- RTS tables store target minus one. $D017 display commands, $DAB0 scroll phase, $E57A item actions, $C493 subscene calls, and page 6 $90EE and $96A8 paired 17-entry draw/update dispatch all have matching stack contracts and handler boundaries. Page 4 $800B bounds seven bosses. $8115 selects initializers and $816A combines ordinal and phase for four states each. Secondary indirect vectors lead to consistently linked movement helpers around $9005, $90CA and $944C. Page 5 $86C2 bounds effect vectors at $9C bytes. $8205 permits a theoretical $ED command, but the nineteenth word at $823E overlaps active handler code and points into music data at $A8AE after RTS adjustment. Only the preceding 18 words form the supported command table. No claim of natural selection of every entry.
- $FB64 and $FBEC resolve pattern lists and transfer sixteen bytes per tile. The 44 five-byte descriptors at $FDB6 cover pages 0 and 1 up to $BFB0 and $BEC0 respectively and portions of page 3. Additional aligned plane runs before uniform tails are structurally similar. $D6D3 switches pages 2/3. The two directories advance by $D0, matching the $D84C 13 by 16 panel loop. Page 3 changes format at $9DE0 where $D647 computes the palette base, so arithmetic directory continuation alone does not prove extra panels. $AF65 reads fourteen staff screen pointers and PPU length packets. Page 5 scores and demo streams, page 6 tile and sprite layouts, and smaller numeric blocks were checked against nearby code, direct operand bases, repeated formats, uniform runs and conflicting control flow. Generic Data avoids asserting complete schemas. The single FF separators after aligned jump stubs and before score offsets agree with the bounded data gaps. Full per-region evidence is in the checkpoint map.
- [Gameplay notes](gameplay.md) cover route selection. [Scenario evidence](scenarios.json) preserves the branch dependencies and trace budgets. These are short aggregate samples. A first long continuous trace hit its time cap, so a fresh session sampled only segment ends. No aggregate drops. Replay branches separately with cleared traces for ordered edges. Further repetition offered little new structural evidence after the terminal page. Shop, treasure and natural clearance await specific questions.

### Deferred questions

The exact residual is $13D9B (page 4 $BD8B) and $1F691/$1F705/$1F77D/$1F7FD (fixed $F681/$F6F5/$F76D/$F7ED). $BD16 branches to $BD8A, followed by another $60 before two seven-value parameter groups at $BD8C. The second byte lacks that branch contract. Distinguish a separate empty handler from a data prefix or separator via other dispatch or repeated boundary evidence. Each of the four rendering loops jumps past two INYs but the clip branch lands on the second. By then Y has consumed two fields and needs one skip. The first INY could serve an earlier clip stage, yet there is no apparent such edge. Investigate the three-field record contract, mirrored orientation routines and any alternate entry to separate reserved two-byte skip code from padding. These questions require independent inference beyond ordinary branch traversal. No terminal rejection is intended.

## Round 1 redirect | pass-001

[Exact complement, structural review and progression probes](redirect/r01-contracts/review.md) · [checks](redirect/r01-contracts/check.txt) · [lead history](leads.json). R001 proposes four Static INYs in fixed bank 15. The previous traversal found no incoming branch. The new evidence combines an exact 164-frame partition with four cursor, flags and stack contracts. R002 remains blocked at physical $13D9B in bank 9. Comparison with other double returns, contiguous vector search and paired damage table bounds do not distinguish an independent RTS from residual data. No map change or new natural reachability claim. Preserve this review if the residual and evidence remain unchanged.
## Round 2 disassembly | pass-002 | incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Physical union of internal regions including 16 header data bytes. PRG rows use effective 8 KiB banks.

| PRG | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|8192|0|
|7|476|7716|8192|0|
|8|6379|1813|8192|0|
|9|1947|6244|8191|1|
|10|4169|4023|8192|0|
|11|167|8025|8192|0|
|12|4076|4116|8192|0|
|13|2941|5251|8192|0|
|14|7523|669|8192|0|
|15|6006|2186|8192|0|
|Full file|33684|97403|131087|1|

[R001 verified, R002 blocked](leads.json). The [independent check](pass-002/verify.py) advanced from $822A by count through 903 sprite parts, ending exactly at $8EAB. All 164 frame bases match the 244-entry directory after resolving aliases. In [12,13,14,15], the normal, vertical, horizontal and double reflection loops each consume Y, X and tile. After Y, cursor 4+3k needs two increments to reach 6+3k. Physical $1F691/$1F705/$1F77D/$1F7FD (CPU $F681/$F6F5/$F76D/$F7ED) provide the first. Both X rejection branches target the second. EmitSprite preserves Y and its caller jumps past both. DEC replaces N/Z before BNE, then another part refreshes registers or the exit restores the stacked page and returns. A one-byte separator would reproduce the exact missing operation inside each loop. Accepted as Static code at 0.96 confidence with no entry claim. Connected paths already mapped.

[Prior rejection review](redirect/r01-contracts/review.md) and [reproduced checks](redirect/r01-contracts/check.txt) stand for $13D9B, CPU $BD8B in [8,9,14,15]. The branch to $BD8A consumes the scan return, both seven-value operands start later and contiguous vector matches cross instructions. An isolated $60 could be an independent return or data. The new INYs only fall through locally. Reopen for independent stack, pointer or separator evidence. [Scenarios](scenarios.json) already include late play, boss, shop, side room, stage advance and END under edits plus ordinary movement and inventory. No new runtime or natural reachability claims. Pass-001 execution samples remain 2797 starts spanning 5775 bytes, 1191 starts and 2462 bytes edit-only in that sample.

All 910 prior regions preserved. 914 regions with evidence and 81 labels. [State](state.json) validated and exported, [map](../maps/pass-002.json) SHA-256 c6d0ab644ecc00a7f6f79e6883067075d364dd753b94e69d6f61b2c8fc3d0c88. [Fresh verification](pass-002-verification.json) matched all bytes from [source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 21 GiB and scratch 464 KiB before and after. Next review current commentary including the four new instructions. Editorial acceptance pending.

## Round 3 disassembly | pass-003 | complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

131,087 bytes have structural evidence. One byte counts only under the user's explicit batch exception. Before editing, the [pass-002 map](../maps/pass-002.json), state and export matched. Their exact physical unknown complement was `[[81307,1]]` (offset and length), below the ten-byte limit. Only physical $13D9B, bank 9, CPU $BD8B in [8,9,14,15] changed. Region 915 uses generic Data via map.annotate, provenance Manual, confidence 0.0, unknown meaning.

[R002](leads.json) remains unresolved on evidence. The [prior review](redirect/r02-boundary/review.md) and [ledger](redirect/r02-boundary/ledger.txt) show the scan returns at $BD8A and the arrays begin at $BD8C. No ordinary call return lands in the gap. The isolated $60 could still be an independent RTS or data. The exception closes map coverage only. R001 stands. No new gameplay, redirect or reachability claims. [Prior scenarios](scenarios.json) sampled 5,775 execution bytes.

Data includes the manual byte and 16 header bytes. PRG banks are 8 KiB.

| PRG | Code | Data | Of which manual exception | Unknown |
|---:|---:|---:|---:|---:|
|0–6 each|0|8192|0|0|
|7|476|7716|0|0|
|8|6379|1813|0|0|
|9|1947|6245|1|0|
|10|4169|4023|0|0|
|11|167|8025|0|0|
|12|4076|4116|0|0|
|13|2941|5251|0|0|
|14|7523|669|0|0|
|15|6006|2186|0|0|
|Header|0|16|0|0|
|Full file|33684|97404|1|0|

All 914 prior regions preserved. Internal and portable validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match SHA-256 67b66e420b02712fb4bfd161bbd2f961a6afd54b4619b12097813b30e3ae67c3. [Fresh verification](pass-003-verification.json) rebuilt all 131,088 bytes identically from [source](../generated/pass-003/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free disk 21 GiB before and after, no new scratch. Next refresh commentary and editorial verification for pass-003.
