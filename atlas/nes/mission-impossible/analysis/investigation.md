# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly • incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Saved [state](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). All 1,415 regions have evidence. No incoming lead IDs. No editorial review in this pass.

[Routes](scenarios.json) and [guide notes](gameplay.md) cover normal Start and HMPR, four further password states by RAM edit, room 49 hazards, puzzle, opening and [artificial credits](towin.png). RAM trampoline excluded. 4,243 distinct observed ROM instruction starts, 8933 bytes including 6076 controller-only bytes. All other code static. No full reachability claim.

Only $16E4B–16E4D in PRG 11 remains. Review the apparent jump adjacent to $AE38 under pair 10/11. [Investigation](investigation.md) details the evidence. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


|Physical bank|Code|Data incl. image|Unknown|
|---|---:|---:|---:|
|PRG 0|2872|5320|0|
|PRG 1|0|8192|0|
|PRG 2|895|7297|0|
|PRG 3|210|7982|0|
|PRG 4|6294|1898|0|
|PRG 5|1213|6979|0|
|PRG 6|1595|6597|0|
|PRG 7|578|7614|0|
|PRG 8|0|8192|0|
|PRG 9|432|7760|0|
|PRG 10|6918|1274|0|
|PRG 11|6127|2062|3|
|PRG 12|4021|4171|0|
|PRG 13|3584|4608|0|
|PRG 14|2984|5208|0|
|PRG 15|5464|2728|0|
|Header|0|16|0|
|CHR 0–127 each (1 KiB)|0|1024|0|
|Total|43187|218970|3|

### Evidence index and review
- [Static traversal](class1.py), [inline list scan](r1static.py), [gap audit](gaps1.py), [annotation decisions](map1.py) and [accounting](count1.py) are R1 records, not resume scripts. Restore the saved state rather than running annotation over existing regions. [RPC helper](r1.py) enforces frame budgets. [Sampling](trace1.py) resets traces, reasserts input after import and retains only aggregates. See [main](r1main.log), [controller](r1v.log), [late](r1late.log), [comparison](r1exit.log), [end](r1end.log) and [finish](r1finish.log). Zero capacity deliberately drops instruction detail, aggregate drops zero. RAM $03E0 IRQ fetches excluded. Earlier erroneous s2 password stayed in menu. Its unproductive context paging loop was interrupted and replaced with a total check. Sampled routes are independent, not a continuous playthrough.
- FE39 initializes the stack, waits for PPU and clears RAM, installs JMP at $03E0. FE91 saves registers and services the PPU. Fixed reset and NMI discovery with [0,1,14,15], static-only budget 160 each gave 15 candidates each, zero diagnostics. Supplemented using direct 6502 flow and observed contextual roots. EC1E writes R6/R7 sequentially, forming even pairs modulo 16. Fixed banks 14/15, null switched slots when unknown. C8C0 calls EC10 selecting pair 12 and dispatches on $20. E206 selects 6 before $3C dispatch. C987 takes the JSR return off the stack, doubles A and indexes consecutive words. No fallthrough. Lists bounded by adjacent state loads, next handlers, repeated vector groups or local data. Exceptions include $8051 thirteen entries then RTS, $17385 ten then constants indexed from $17363/73. Secondary $142A8 list follows indirect vector assembly from object $0428,X with bias ten. IRQ writes $03E1/2 and recurrent register saves and RTI support raster handlers. Decoded branches, calls, tail jumps and connected handler bodies checked for official lengths, competing starts and data overlaps. Physical overlap count zero. Static subroutines use the local active pair contract, not a claim that arbitrary calls preserve mapper state. Examples include $6FA8 setup via $1EDAC, $13E06 actor bounds via $1EE6B and parallel slot scans $7D25/32. Labels describe structure and remain subject to independent commentary review.
- Gap review used references, surrounding control barriers, repeated layouts, masks, command delimiters and possible long instruction paths ending in transfers. Pulled $6FA8..6FE7 out of otherwise patterned sprite records. $414B is a D72D-list target with address, extra transfer fields and terminator, not a call into the middle of FF50. $A6A3 resembles a surplus RTS but is indexed through D65C at $22, encoding destination $2060. Audio stream candidates near $2149/24A7/2504/34CD have repeated note/control patterns. CHR separated by physical iNES partition, 128 pages of 1 KiB. Broader groupings preserve generic non-code when layouts vary. No observed fetch conflicts.
- Residual hypothesis, not a received lead. File $16E4B..4D, CPU $AE3B pair [10,11,14,15], bytes 4C 50 AE would jump to $AE50, the existing tail JMP $88CD. $AE34 BEQ and $AE36 BNE are complementary and skip this fragment. The branch to $AE50 and the nearby jump at $AE38 are positive context, but no direct $AE3B word or independent incoming edge was found. Investigate analogous shared movement tails, especially the preceding sibling using the same $AE3E helper and a paired condition. Distinguish a residual transfer stub from arbitrary embedded data. Repeating button play is unlikely to discriminate. No claim of dead code.
- All ordinary and shortcut visits were bounded. Final puzzle handler $A50E exits through mode 10 and $A7FA chooses opening or credits by $29. The earlier $21=32 patch alone stalled. Setting 33 with opposing $29 values then shortening $0726 produced distinct screens. The mechanical room visit does not certify a specific boss defeat. Unassisted completion and the exact losing transition remain unresolved. Repetitive play had no remaining broad classification target. Disk at handoff 22 GiB free, scratch 48 KiB.

## Pass-002

Round 2 disassembly complete. Full current commentary review pending.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[R1-C1](redirect/r1-c1/handoff.md) verified Static, +3 PRG 11 bytes. [Independent decode](pass2.log) and [annotation](pass2.py) under [10,11,14,15] confirm $16E4B–4D ($AE3B) jumps to $AE50 just like the BNE at $AE36. BEQ takes the attack JMP, which ends immediately before this transfer. Two calls anchor $AE3E. The jump skips the timed actor call, preserving actor X and the existing return through the room check at $88CD. Compare the two exits at $A9D6. The full complementary branch pattern is unique in PRG. A tag and pointer interpretation lacks a local reader or record pattern and leaves the exact relative destination agreement unexplained. Both flag outcomes bypass this transfer. No known entry or execution claim. All linked structures already classified. Reopen only on contradictory evidence.

[State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) equal. All 1416 regions contiguous with evidence, previous 1415 unchanged. Internal and exported maps validated. [Rebuild](pass-002-verification.json) byte-identical. Review [new region 1416](../generated/pass-002/game.asm#L14269) and replace old gap note in commentary. Reused [routes](scenarios.json) through later missions, encounter and artificial credits. Earlier loss unresolved. No new runtime tests as mask outcomes cannot distinguish the claim. R1 disassembly sample remains 4243 instruction starts and 8933 fetched bytes. Natural completion unverified. Disk 22 GiB free, scratch 2.5 MiB. [Report](toolkit-issues.md) — no toolkit issues found.

|Physical bank|Code|Data incl. image|Unknown|
|---|---:|---:|---:|
|PRG 0|2872|5320|0|
|PRG 1|0|8192|0|
|PRG 2|895|7297|0|
|PRG 3|210|7982|0|
|PRG 4|6294|1898|0|
|PRG 5|1213|6979|0|
|PRG 6|1595|6597|0|
|PRG 7|578|7614|0|
|PRG 8|0|8192|0|
|PRG 9|432|7760|0|
|PRG 10|6918|1274|0|
|PRG 11|6130|2062|0|
|PRG 12|4021|4171|0|
|PRG 13|3584|4608|0|
|PRG 14|2984|5208|0|
|PRG 15|5464|2728|0|
|Header|0|16|0|
|CHR 0–127 each (1 KiB)|0|1024|0|
|Total|43190|218970|0|

