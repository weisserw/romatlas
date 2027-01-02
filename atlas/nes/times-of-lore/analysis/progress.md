# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no prior checkpoint or incoming leads. Baseline pending.

## Round 1 · pass-001 · incomplete

ROM classification: 99.99% (131080 / 131088 bytes classified; 8 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2536 | 5653 | 8189 | 3 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2225 | 5964 | 8189 | 3 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29747 | 101333 | 131080 | 8 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Pass map SHA256 49a29438bb39686a641877acc07cd753d06f1db3bc2a8ce68c213ce32dcf33c5, [internal](state.json), [export](../maps/current.json), [frozen checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). 208 annotated structural regions, all Static. No incoming leads. No editorial review claimed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Vector and bank dispatch analysis plus local record and lookup inspection. [Scenarios](scenarios.json) link physical opcode aggregates with effective banks. Unedited routes sampled 3,455 unique opcode starts spanning 7,222 instruction bytes. Combined with artificial branches, 5,624 starts spanning 11,738 bytes. Encountered inn, menu, world, two dungeon layouts, later interiors, Abbot removed by Sphere, medallion pickup, ending including final loop, and death. [Gameplay](gameplay.md) and [ledger](investigation.md) retain recipes and open questions. Exact unresolved file intervals inclusive are $002DF–002E1, $0AAC2–0AAC4, $1F1F3, $1F728. Redirect should evaluate the alternate tail contracts and check indirect selection before deciding the two standalone returns.

### Round 1 · commentary active

Input pass-001, no lead IDs consumed or produced. See investigation.md for four residuals. Coordinator checked baseline identity and assisted ending evidence.

### Round 1 • pass-001 • commentary handoff

All classified source reviewed, including the whole earlier backlog. [Scope and source locations](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [byte-identical verification](../commentary/verification.json), [open questions](../commentary/uncertainties.md). The 212 review records include four unresolved ranges. Classification and execution totals remain those of pass-001. Redirect should evaluate the two possible alternate tails and the two isolated bytes in the ledger. No lead IDs consumed or produced and no toolkit issues found, see [report](toolkit-issues.md). Final editorial review pending.

Round 1 commentary follow-up corrected stage placement in the hierarchy and other complex routines, shared region and cursor aliases, and temporary-item distance interpretation. [Review locations](../commentary/progress.md) refreshed. [Fresh verification](../commentary/verification.json) byte-identical, source SHA256 96f777f53783221d198a9c795984e195491ff65441abee0f9d330db2726af8de. Same pass-001 map, no new lead IDs, no toolkit issues found.

### Round 1 · redirect active

Input pass-001 plus verified commentary 96f777f5. Coordinator traced resume encoding, map lookup, pattern masks and stacked actor dispatch. Returned misplaced directory and quadrant notes for repair, confirmed stage alignment after repair and fresh verification. No incoming IDs. Review the four intervals in uncertainties.md.

### Round 1 • redirect r01-exits complete

pass-001 49a29438 with verified 96f777f5. [Review and exact residuals](redirect/r01-exits/review.md), [lead records](leads.json). No incoming IDs. Added R01-A/B ready for independent Static review, six bytes proposed. R01-C/D blocked, two bytes. Combined stack, continuation and indexed dispatch checks beyond the original direct graph. No new execution, map edits or accepted bytes. Eight unknown remain. No toolkit issues found.

### Round 2 · disassembly active

Input pass-001 and R01-A/B. Preserve blocked R01-C/D pending rejection review. Reuse existing gameplay and frozen commentary.

## Round 2 · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29753 | 101333 | 131086 | 2 |

[Independent checks](pass002.py) and [results](pass002-check.txt) from pass-001. The initial scratch assertion for A omitted the low window base subtraction. Corrected before applying any annotations. Static analysis only. [Prior gameplay evidence](scenarios.json) including the edited ending loop remains unchanged. Deferred routes have no known mechanism to distinguish either singleton. No execution or natural entry newly established.

- R01-A verified at file $002DF–002E1, CPU $82CF [0,1,14,15]. With X restored at $812C, Y at the operand, the jump matches the $EB handler at $82CC for every Y. It preserves stack and X, reads the next event at Y+1 and advances to Y+2 modulo 256. Three exact jumps converge on $8113 immediately before the multiplier called at $8727. The cursor contract and independent upper bound favor an alternate skip over padding. No command $E0–FF selects this copy.
- R01-B verified at file $0AAC2–0AAC4, CPU $AAB2 [4,5,14,15]. After PHP at $AA96, the right test balances its optional Y save and call. PLP SEC RTS restores status then forces carry, completing clear, preserve and set for either saved carry. $FC26 saves results through bank restoration for BCS at $C757. Calls from $AA91 and $AAA6 fix $AAB5 as the next entry. This exact stack and result convention supports code over a literal. Branches select only the other exits.
- All adjacent handlers and downstream continuations already classified. [R01-C/D](redirect/r01-exits/review.md) stay blocked in [null,null,14,15]. File $1F1F3 ($F1E3) follows a complete return, file $1F728 ($F718) follows the sixth element of the fourth pickup array. Neither single $60 distinguishes code from detached data. Preserve the rejection review unless new control or layout evidence emerges.

210 Static regions. All pass-001 regions preserved. map.validate succeeded. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA256 dbcdf78705807655f4bbee1fcff314b026d9c73365a44ab025e1ee015b7a3483. [Fresh verification](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically. Commentary refresh pending for the two new labels SkipSoundArgumentAlt and ForceTileCarrySet, then redirect review. [Report](toolkit-issues.md) — no toolkit issues found.

### Round 2 · commentary active

Input verified pass-002, R01-A/B accepted, R01-C/D unresolved. Preserve pass-001 commentary and carry unaffected review.

### Round 2 • pass-002 • commentary handoff

[Prior commentary](round-1/commentary/progress.md) preserved. [Current review and examples](../commentary/progress.md) covers all classified source, including R01-A/B, with [reading copy](../commentary/reading-after.asm) refreshed and [byte-identical verification](../commentary/verification.json) cbe52aed. R01-C/D still unknown. No new execution, lead IDs, deferred source or toolkit issues. Redirect should retain the [rejection review](redirect/r01-exits/review.md) unless new discriminating evidence emerges. Final editorial acceptance pending.

### Round 2 · redirect active

Input pass-002, verified commentary cbe52aed. Compared carried reading copy with round 1, checked both exits, status restoration and token path. R01-C/D require final consideration under the same structural standard.

### Round 2 • r02-boundaries redirect complete

[Review and exact complement](redirect/r02-boundaries/review.md), [results](redirect/r02-boundaries/results.txt), [leads](leads.json). Input pass-002 dbcdf787 and verified commentary cbe52aed. R01-A/B accepted previously, C/D still blocked. New ready R02-E corrects the replay default claim and reassesses EE80. No classification bytes proposed or accepted here. 131086 classified and two unknown. No new execution or toolkit issues. Return for independent evidence correction and review.

### Round 3 · disassembly active

Input pass-002, R02-E correct the replay dispatch evidence. Retain R01-C/D review and prior commentary.

## Round 3 · pass-003 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29753 | 101333 | 131086 | 2 |

**R02-E verified, correcting pass-001.** Only evidence in regions 177 and 178 changed via map.annotate, fixed [null,null,14,15]. [Independent check](pass003.py) and [results](pass003-check.txt). Replay at $EDC7/$EDCB pushes high then low from the nine split pairs at file $1EE7E–$1EE8F. RTS adds one. Slots 0, 2 and 5 give $E676, slots 3 and 4 give $EE81. The earlier statement that defaults demand $EE80 is false. None of 0–15 gives that address, including the seven hypothetical overruns. Index 6 branches away before TAX. [Direct edge review](redirect/r02-boundaries/results.txt) and the generated source supply no direct selection.

Retain file $1EE90 ($EE80) as Static code. The live and replay interpreters put a continuation ($E604 or $EDD5) below the target, pass A as operand and Y as slot, and share seven of nine command destinations. Live and behavior tables both encode $E676. Both blocks end in RTS immediately before a separately selected TAX handler ($E677 or $EE81). This precise parallel supports an alternate no-op return over an isolated literal. Selection remains unresolved. All handlers and continuations already classified. Commentary should qualify IgnoreInitialCommand and identify the shared default.

[R01-C/D review](redirect/r02-boundaries/review.md) remains applicable. File $1F1F3 ($F1E3) follows a balanced return. File $1F728 ($F718) follows the fourth six-entry column. Neither has a matching dispatch contract or a data pattern distinguishing the isolated $60. Reopen only with independent layout or transfer evidence. [Prior scenarios](scenarios.json) include the assisted ending loop. Deferred routes lack a mechanism to distinguish these bytes. No new execution. Unedited coverage remains 3,455 starts / 7,222 bytes and combined coverage 5,624 starts / 11,738 bytes.

210 Static annotations. map.validate succeeded. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) SHA256 2f94b26c80013714cef58c42a57f0b6b2c4ed70a34b651441618481ee18b2619. [Verification](pass-003-verification.json) rebuilt [source](../generated/pass-003/game.asm) byte-identically. [Report](toolkit-issues.md) — no toolkit issues found.

### Round 3 · commentary active

Verified pass-003. Update replay default and alternate return evidence in source and review, preserving pass-002 work.

### Round 3 • pass-003 • commentary handoff

[Review and examples](../commentary/progress.md) complete across current classified source. [Round 2 preserved](round-2/commentary/progress.md). R02-E corrected in source and inventory. Replay uses the shared default, while AlternateReplayReturn has no known caller. [Fresh verification](../commentary/verification.json) byte-identical d84fb0e7, [reading copy](../commentary/reading-after.asm) refreshed. No deferred source, new leads, execution or toolkit issues. R01-C/D remain unknown. Final editorial acceptance pending.

### Round 3 · redirect active

Input pass-003, verified commentary d84fb0e7. Coordinator compared the changed stages, including replay timing, stack order, slot choices and gauge limits. R02-E addressed, R01-C/D pending terminal assessment.

### Round 3 · redirect r03-review and terminal incomplete handoff

Input and output [pass-003](../maps/pass-003.json), map SHA256 2f94b26c80013714cef58c42a57f0b6b2c4ed70a34b651441618481ee18b2619. No new IDs, proposed bytes or execution. [Lead history](leads.json) closes R01-A/B and R02-E as verified. R01-C/D remain unresolved. [Rejection review](redirect/r03-review/review.md) carried the earlier tests after confirming that only two evidence strings changed. No ready lead or discriminating next test remains.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The percentage rounds up. 29,753 code and 101,333 other classified bytes. Both unknown bytes are in fixed bank 15. I checked the [transfer scan](redirect/r01-exits/results.txt), [boundary comparisons](redirect/r02-boundaries/results.txt), parallel replay tables and current source. At file $1F1F3 (CPU $F1E3), the preceding return already closes the coordinate calculation and two calls enter at $F1E4. The apparent pointer sits in an ascending resource sequence. At $1F728 ($F718), index five ends the four pickup columns at $F717 and the destination conversion starts independently at $F719. The shape index mask excludes the proposed distant read. Neither byte has the parallel command structure that supports $EE80. The checked transfers exclude those particular uses only. Both a separate RTS and a detached literal remain plausible. A new transfer construction, matching routine contract or independent data layout could reopen either. Forced entry would give the same return for either interpretation.

[Scenario record](scenarios.json) includes the assisted terminal loop and separately records deferred gameplay. [Checkpoint verification](pass-003-verification.json), internal store and exported map validation passed. [Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed across 212 regions and 1,267 units. [Current reading copy](../commentary/reading-after.asm) refreshed after a byte-identical rebuild. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) retain all substantive additional Markdown, omitting only duplicate phase instructions. Local handoff only.

### Round 4 · disassembly active

Resumed [pass-003](../maps/pass-003.json). State and export match. Exactly 131,086 distinct bytes covered once. Confirmed physical complement [[127475,1],[128808,1]] for the user-authorized batch exception.

## Round 4 · pass-004 · disassembly complete under batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic Data with Manual provenance and unknown meaning only for the exact pass-003 physical complement [[127475,1],[128808,1]], subject to a ten-byte cap. Verified two bytes, then added regions 211 and 212 via map.annotate. All 210 Static records unchanged. Manual confidence 0.5 reflects the unresolved interpretation. In fixed bank 15 [null,null,14,15], R01-C at file $1F1F3 ($F1E3) follows a balanced return and R01-D at $1F728 ($F718) follows four pickup columns. Either $60 might be a standalone RTS or a detached literal. The [prior review](redirect/r03-review/review.md) stands. No further research or execution. Unedited coverage remains 3,455 starts / 7,222 bytes and combined 5,624 starts / 11,738 bytes.

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1212 | 8192 | 0 |
| Total | 29753 | 101335 | 131088 | 0 |

Internal and exported validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) share SHA256 5b0f433c0b1819457af23f4033ec6c33178773dfcb9efccbea9e23e55a7f47a3. [Verification](pass-004-verification.json) rebuilt [source](../generated/pass-004/game.asm) byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary should retain both uncertainties.

### Round 4 · commentary active

Reconciling pass-004 with the pass-003 reading copy. Manual Data 211 and 212 retain unknown meaning.

### Round 4 · pass-004 · commentary complete

Preserved [round 3](round-3/commentary/progress.md) before refreshing. [Readability checks](../commentary/progress.md) cover all 212 regions and 1,267 units. No deferred source. [Reading lines](../commentary/reading-after.asm) 19752 and 20618 retain unknown meanings for Manual Data 211 and 212. Expanded comments on palette staging, actor arithmetic and quest messages. Fresh [byte-identical verification](../commentary/verification.json) passed and reading copy refreshed. No new evidence or toolkit issues. Final editorial audit pending.

### Round 4 · pass-004 · redirect closed

Verified [pass-004](../maps/pass-004.json) against state and current export. All 210 prior regions match pass-003. Only the two [Manual Data exceptions](manual-fallback.md) were added in disassembly. Coverage is 131,088 / 131,088 bytes with no overlaps or gaps. Unknown complement `[]`. [Redirect](leads.json) proposed and accepted zero additional bytes. No ready leads.

The [round 3 review](redirect/r03-review/review.md) still applies. In fixed bank 15, the prior return at $F1E2 and pickup boundary at $F717 leave the following bytes [R01-C](../commentary/reading-after.asm#L19752) and [R01-D](../commentary/reading-after.asm#L20618) ambiguous. Neither has new evidence distinguishing a separate RTS from a detached literal or establishing reachability. No experiments repeated. [Commentary verification](../commentary/verification.json) passed. Proceed to final editorial audit and verification.

### Round 4 · pass-004 · terminal handoff under user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The 131,086 evidence-backed bytes remain distinct from the [two Manual Data bytes](manual-fallback.md) at [[127475,1],[128808,1]]. The user explicitly waived structural proof only for these bytes. R01-C/D remain ambiguous between a separate RTS and a literal. No new lead IDs or execution. See [lead history](leads.json) and [prior rejection review](redirect/r03-review/review.md).

The internal store, exported map, [checkpoint](../maps/pass-004.json) and both frozen commentary inputs match. Store and map validation passed. Both the [checkpoint](pass-004-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. I compared the revised boundaries and traced the packed formats, branch paths and state changes in the [reading copy](../commentary/reading-after.asm). The [editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 212 regions and 1,267 units. The input SHA256 remains b24b931316a300a4337794090634a0755fe676ec6541a5c7c54f4dd2094a6ea2.

Checked the toolkit document selection against all 33 Markdown files. [Archive options](../archive-options.json) retain 14 additional records, omit nine duplicate instruction files and preserve the game profile and fallback. The [release sources](gameplay.md) confirm the US NES year. Local handoff ready. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
