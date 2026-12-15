# Investigation ledger

### Initial state before round 1

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • Static graph and execution

No incoming IDs in [leads](leads.json). [Bank counts](pass1/counts.md), [scenario ledger](scenarios.json), [verified map](../maps/pass-001.json) and [verification](pass-001-verification.json). The [vector discovery](pass1/vectors.evidence) verified 12 static instructions before conservative mapper stops. [Graph](pass1/graph.py) reads the configured toolkit opcode metadata and follows direct control transfers, both conditional arms, JSR continuations and bounded dispatcher contracts. Its offsets are PRG-relative internally, with +16 applied at map insertion by [build](pass1/build.py). CPU slots 8000 and A000 switch. C000/E000 use physical 14/15. Unrelated slots remain unresolved in the structural view. Exact trace contexts are preserved by scenario. Static does not imply a natural visit.

* Verified reset FF16 installs bank 4 then jumps to A000. NMI C000 preserves bank shadows, selects 3 at A000 then restores the caller. C068 acknowledges IRQ and returns via RTI.
* Verified 4:A401 dispatches via A417 and C6EA, 4:AD37 initializes room records through C53A and FBAC. C835 temporarily maps A into slot 7 and calls through 7F. D1EE selects bank 6, D222 uses low actor ID bits to pair DF50 addresses with DF96 banks. C712 uses bank 2 with selector 19 hex redirected to 7:A026. Handler contracts include X-indexed actor fields 0600/065A and AA/B4, high nibble state indexing via CD4A or local masks, sparse direction cases 1/2/4/8, shared collision returns and repeated directional siblings. Reviewed paired operand loads, nonzero local targets and instruction flow together. Sparse tables may have code immediately before index 1. Indexed reads alone do not establish table extent. Additional self-contained siblings preserve register setup, branches and shared return contracts. No propagation from switched code into a different unresolved switch slot.
* Static data review checked indexed operands, adjacent terminals, pointer packing, field repetition and competing handler flow. Banks 5, 6, 8, 9, 12 and the prefix of 13 have recurring noninstruction streams, offsets, repeated attributes or sound commands. Roles vary within each generic block. DMC-like bits and screen records in bank 15 remain broadly classified. Three spurious fall-throughs into records were cut after fixed nonzero BNEs at 7:A5E3, 11:B999 and 14:C4A4. Bank 10 A3DD follows complementary branches. C5DD and C667 are explicit BRK paths in command code, unlike an isolated zero with no equivalent control evidence.
* Keep the absolute BIT skip when alternate LDA overlaps its operand. In addition to the [build list](pass1/build.log) at 0:B9D0, 1:B8EA/B91D/BCE3/BEF9, 2:ACE8/BB55/BBA6, 3:A9B3, 4:AE77 and 14:C410, also inspect 1:A14B, 10:A0DF and 14:C5B5. Branch target is BIT+1 and continuation BIT+3. Alternate fetches retained outside emitted view. [Toolkit finding](toolkit-issues.md).
* Runtime evidence comprises 8,451 distinct physical opcode starts, 5,379 on unpatched branches. Zero detail capacity deliberately discards detail, each retained trace summary has zero aggregate drops. See [boot](pass1/run.log), [menu](pass1/game.log), [normal play](pass1/nat.log), [rooms](pass1/rooms.log), [later](pass1/final.log) and [closing](pass1/close.log). Reassert port 1 via buttons arrays on every segment. Bound each step by 100 million ticks and 180 seconds or initial 30 seconds. Boot snapshot at frame 676 has 26 traced frames. Menu cumulative through g2. One 60-frame replay hit timeout after g2, superseded by direct replay from g2 with final six frames traced per segment. Room tests trace first 7 and last 21. Branches in final.py and close.py trace first 4 and last 13, with trace.clear before independent restores. An interrupted preliminary Extra attempt was superseded by close.py from nat0. No coverage inferred during untraced waits. The earlier neutral probe used a singular input key ignored by NES. Only its title identification is used.

### Seven unresolved intervals, physical hexadecimal inclusive

|Physical|Bank and CPU|Missing distinction|
|---|---|---|
|D3|0:A0C3|0F after RTS, preceding setup for a pointer through C8. Check backward indexing or alternate table bases.|
|FE4|0:AFD4|60 after JMP AC7F. Check dispatch aliases and shared return references.|
|54FA|2:B4EA|60 after tail jump to C835. Compare parallel handlers for a specific target.|
|7D2F–7D30|3:BD1F–BD20|00 60 at end of indexed command handlers. BAFF/BB07 contain BD1F. Check sentinel or BRK/RTS contract and effective selector, including BRK skipping its following byte.|
|143C9|10:A3B9|60 after JMP A5E4. Compare directional exits before A3BA.|
|15C44|10:BC34|3C between patched-looking JMP FFB0 and continuation BC35. Inspect trampoline and possible operand fragment.|
|1614E|11:A13E|Second consecutive 60. Need evidence separating a return entry from a leftover byte.|

These are unresolved, not rejected. No specific independent targets for isolated returns emerged from direct and paired dispatch traversal. Resolve with cross-handler comparison and alternate entry analysis in redirect. 11:B133 tests room 100/202 via BE31 for special bank 7 behavior. Defeat and credit transitions remain open. The castle sequence alone did not confirm victory. Avoid repeating identical patches without changed initialization or a more specific transition contract.

## Redirect 1 • pass-001 unchanged

[Evidence, exact complement and rejection review](redirect/r1/handoff.md). The seven intervals above remain unchanged. R1-frame and R1-filter propose Data for $D3 and $15C44 respectively. Four singleton returns and $7D2F–30 remain unresolved. PRG 11 $17AC8–17B97 resolves as packed panel streams, current classification already Data. [Checklist](scenarios.json) now includes the first and last credit pages, artificial only.

## Pass 002 • two verified leads and a bank-specific correction

[Independent disassembly](pass2/review.py) and [results](pass2/review.log). [Reference test](pass2/check.log) matches redirect 1 on unchanged pass-001. [Applied regions](pass2/apply.py), [validation](pass2/apply.log), [per-bank counts](pass2/counts.md), [verified rebuild](pass-002-verification.json).

* R1-frame verified. $D3, PRG 0 A0C3. BNE reaches A0C2 RTS. Case A names A0C4. The eight bytes there exactly match 11:AEEC, whose banked call rejoins A0CC. Decoding at A0C3 would use SLO $54A0 with no supported expansion-space effect and consume LDY #$54 before STY $C8. C4D0 maps 9 before C4EC reads the lower alias. 4:A698 and 11:AAE2 install 5 and 9 respectively. No justified overlap or table extension. Static Data, meaning unresolved.
* R1-filter verified. $15C44, PRG 10 BC34. Fixed 15:FFB7–BA tests $8A with #$3C. This fits BC31–34, leaves the matching byte beyond JMP FFB0 and provides Z to BEQ at BC35 via FFBB. The competing indexed NOP consumes the conditional. Neither proposed unofficial opcode appears in the existing aligned decode. Static Data, likely residual mask, no claim of patch history.
* Corrected region 118 at $94E6–94FA. In PRG 4 the selector at B4B1 excludes index 9, while case 8 at B5BB reaches INC $031E at B51A and thus transitions precisely to 9. After nine scene entries the next aligned word points exactly at the adjacent RTS, one byte before the independently anchored first case. This supplies a null handler consistent with JSR C6EA, which jumps through $7F and expects a normal subroutine return to B4C7 with no handler output required. Retained ten words as Data and mapped $94FA as Static Code. No reachability claim. No other adjacent self-targeting word and RTS in pass-001 data. The four-byte NametableOffsets at 10:BF53 has independent indexed use. PRG 2 shares the CPU address but its C835 tail has no such word or independent incoming edge.
* Reused [scenarios](scenarios.json) and [redirect review](redirect/r1/handoff.md). Gameplay through later boards, special modes, Game Over and artificial credits offers no new discriminant for the four lone returns or the panel pair. No new execution claimed. The PRG 3 handler lacks the state-preserving return of the PRG 4 comparison, and the existing stream evidence does not select the command. Unknowns remain pending an independent contract or evidence of residue.

## Redirect 2 · pass-002

[Review and evidence](redirect/r2/handoff.md) reopens only PRG 3 BD1F as R2-panel-trap after comparison with the two mapped BRKs. BD20 and the four isolated returns remain ambiguous. All six remain unknown pending disassembly. Natural room 61 confirms temporary PRG 4 palette reads and replacement.

## Pass 003 · R2-panel-trap verified

[Independent check](pass3/review.py), [decoded intervals and boundary test](pass3/review.log), [validation](pass3/apply.log), [counts by bank](pass3/counts.md), [verification](pass-003-verification.json). One new Static Code byte at file $7D2F, CPU 3:BD1F. Both stream contexts [9,3,14,15] and [11,3,14,15] follow from B88F–B8AA. No changes to the other 1,329 annotations.

* The two entry calculations share the same list. $BB07 + 2×($FF XOR $F8) and $BAFF + 2×($F XOR 4) both give $BB15. BAF4 changes $46/$48 only, preserving the nibble handler word in $7F/$80 through C6EA's indirect JMP. BA00 calls BB17, fixing the far end. Every preceding nonzero word selects the first instruction after an RTS, JMP or the table itself. The last word follows that same rule, targeting the first byte after the mirror loop restores its pushed value and returns. The next entry BD21 is separately installed through 4:AFC7 and C835. A stale pointer into debris would have to retain the same boundary alignment as all ten earlier callbacks and point to an opcode matching the game's other exceptional paths.
* The C068 IRQ path balances PHA/PLA without rewriting the stacked PC. The C5DD BRK resumes within STA and C667 skips TYA. These paths establish that a safe continuation is unnecessary for this narrow structural claim. The BD1F trap skips BD20 and resumes at BD21, whose BD66–74 writes conflict with the panel cursor. This still argues against an ordinary panel transform. [Parsed commands](redirect/r1/panel3.log) give neither selector. No observed execution, debug intent or recovery claim.
* $7D30 could be a separate return or residual material. BRK stepping over a byte does not decide its role. The other two BRKs skip independent code, with no signature read by C068. [References](redirect/r1/check.log) and [comparison](redirect/r2/contrast.log) give no corresponding entry at BD20. The same comparison and [flank review](redirect/r2/handoff.md) still apply to $FE4, $54FA, $143C9 and $1614E. The new exceptional transfer supplies no independent path to any of these five $60 bytes. No noninstruction pattern distinguishes them as generic data. Reopen on a supported displaced sequence or entry contract.
* Reused [scenarios](scenarios.json), including later play, castle attempts, Extra, Game Over, artificial credits through THE END, and natural room 61. A natural victory remains unverified. Forced trap execution would test CPU mechanics without resolving the skipped byte or natural selection. No further actionable lead in this pass.

## Pass 004 · manual batch exception

[Exact offsets, banks and prior ambiguity](pass4/handoff.md) and [counts](pass4/counts.md). The user authorized generic Data for up to ten remaining bytes in this batch. All five $60 gaps have Manual provenance and unknown meaning. The evidence still leaves an independent RTS possible at each. No new experiments or changed lead outcomes. [Verification](pass-004-verification.json) passed byte-identically.
