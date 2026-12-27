# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No incoming leads. [Progression checklist](scenarios.json) and [gameplay](gameplay.md) give natural and artificial routes. Clean snapshots n2, n4 and n11 precede edits. An early course write was reset and superseded by patching n4. Pilot runs test*, x*, c* were idle title trials because single-button parameters do not supply the NES buttons array. Their coverage was excluded. Use full arrays as in r1/lib.py. The primary evidence consists of the route logs, physical opcode sets in [r1](r1) and immutable physical reads. Zero detail capacity intentionally drops every detail event. Aggregate drops zero, all listed frame budgets reached. Distinct opcode starts 3,714 natural and 1,076 extra artificial, covering 10,180 instruction bytes together. Artificial observations do not establish ordinary reachability.

[Walk](r1/walk.txt) columns give file offset, AxROM window 0 or 1, CPU, length and instruction. [Walker](r1/walk.py) used static discover_context and bounded per-instruction decode traversal with nat late12 finish1 roots. Checked all more runs were contained. The discovery diagnostics include unresolved indirect jumps. Reset and IRQ vectors in both windows point at FFF0 and FFF9. FFF3 selects window 0 before FFF6, whose window 1 counterpart is a retry JMP to reset in the matching slot. No actual retry claimed. NMI entries 9F6D and 8519 handle mode dispatch and banked service. Slots [0,1,2,3] remain across writes of 00/10 outside the bank bridge. At FFDC the bridge writes the low and high target to 05/06 or 07/08, flips windows at FFE4, calls the opposite 8000 indirect stub and restores the caller at FFEC. Graphics entries 8003/06/09/0C transfer to upload, continuation, sprite and map routines. No overlapping decodes or illegal streams in the selected flow.

Static handler roots require the dispatch load pair, transfer and compatible handler operations. Examples include 808A six attract slots, 9FAD mode handlers ending at the separate color table, paired 22-way terrain families B15B/B864, six-byte collision records C5FA with C54D index multiplication, and four tile modes at 82B7 in the upper window. 9568 initializes the same source pointer as 9571 and enters its inner copy with Y zero. A4CC combines two low nibbles into the same packed input byte as its neighbor. CB28/2D parallel CB32 by setting the intermediate channel indices before the shared priority comparison. No actual callers implied. See [annotation recipes](r1/map.py) for physical boundaries, role evidence and labels. [Transfer parser](r1/tiles.py) and [results](r1/tiles.log) show scripts abutting, exact pattern-source union and all 24 regular course record starts. Static non-code blocks are supported by indexed reads, repeated structures, recognizable tile, text and sound runs between independently established code boundaries. Group labels describe dominant roles, without claiming a single homogeneous format.

Remaining file offsets in [0,1,2,3] are 0033C..0033E and 048FB. The first decodes as JSR C96D immediately before the known 832F high-score check. Game Over at 8317 jumps past it and the preceding 8329 also jumps away. C96D resets audio, plausible in a screen transition. Redirect should compare parallel screen transitions and alternate score-check entry conditions to test whether this supports a static preamble over incidental bytes. At C8EB a lone RTS lies between JMP C7DD and CLC/RTS at C8EC. No direct little-endian C8EB in image. Review collision callback flag contracts and indirect entry generation, including whether C8EB can be distinguished from filler. Neither missing natural caller nor successful rebuilding settles these questions.

[Verified pass-001](pass-001-verification.json) and baseline both byte-identical, internal and exported map valid. No supplied lead IDs. Editorial review pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.
ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

| Physical | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5704 | 2485 | 3 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4954 | 1 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |

## Round 2 · Disassembly handoff · pass-002 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

| Physical | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5707 | 2485 | 0 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4954 | 1 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |

16,708 code bytes and 48,843 other classified bytes. All 499 regions have evidence. Prior regions unchanged. [Lead outcomes](leads.json) and [independent decode](r2/verify.log) from [pass-001 check](r2/verify.py). File offsets include header. Both candidates use game slots [0,1,2,3].

R001-audio verified Static at file $033C–$033E, CPU $832C. One JSR fits between observed boundaries 13 and 14. Nine matching reset calls include seven after $A806. The reset loops over Y = 0,4,8,12, clearing the voice tested at $830C. Its RTS restores the dispatch stack with no bank switch. At $832F the ranking call initializes Y, count, A and carry before comparing unaffected page-three scores. This state relationship and repeated screen operation favor code over an isolated tag and pointer. The sole $832C operand at graphics $824C reads the other window [4,5,6,7], base file $833C. Both game routes bypass the preamble. Entry remains unconfirmed. All connected routines already classified.

R001-contact remains blocked at file $48FB, CPU $C8EB. [Comparison](redirect/r001-contracts/check.log), [walk](r1/walk.txt#L6674) and [rejection review](redirect/r001-contracts/review.md) stand. The matching $C864 suffix has a branch to its RTS, $C890 jumps without one, and $C8DF transfers unconditionally. The byte does not set the carry result of a contact test. A leftover return and a spare byte remain plausible. Reopen for independent evidence of an unguarded return convention, alternate entry or non-code structure.

Reused [scenarios](scenarios.json) covering levels 1, 13, 24, weapons, upgrade, trophies, rollover, Game Over and registration. No distinct ending identified or productive new route. No fresh state edits or execution claims. Pass-001 measured 3,714 natural and 1,076 additional artificial starts spanning 10,180 bytes. Redirect traces did not establish either entry.

Internal [state](state.json) and [export](../maps/current.json) validated, identical to [frozen map](../maps/pass-002.json). [Generated source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). Review the new source in commentary and retain the contact question for redirect. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · Disassembly handoff · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This total uses the explicit user batch exception. Structural evidence supports 65,551 bytes. The remaining byte has a user-authorized generic Data designation with unknown meaning, Manual provenance and zero structural confidence. Before annotation the internal state matched both current and frozen pass-002 maps. The entire physical complement was `[[18683,1]]`, within the ten-byte limit. Region 500 alone was added using map.annotate at [18683,18684), file $48FB, PRG 2, CPU $C8EB in slots [0,1,2,3]. All 499 earlier regions were preserved.

[R001-contact](redirect/r002-contact/review.md) remains ambiguous. The preceding unconditional transfer and separate following CLC/RTS leave both a vestigial return and a spare byte plausible. Authorization resolves map treatment only. [Lead history](leads.json) stands. No new research or execution. [Prior scenarios](scenarios.json) measured 3,714 natural and 1,076 additional artificial instruction starts spanning 10,180 bytes.

| Physical bank | Code | Other including Manual | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5707 | 2485 | 0 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4955 | 0 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |
| Total | 16708 | 48844 | 0 |

All 500 annotations have a recorded basis. [Internal state](state.json) and [export](../maps/current.json) validated and match the [checkpoint map](../maps/pass-003.json). [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) with input hash unchanged. Current-source editorial review remains separate. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
