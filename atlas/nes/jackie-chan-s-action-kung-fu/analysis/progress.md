# Disassembly progress

At initialization, baseline and classification had not run. See the final section for the latest handoff.

## Round 1 — disassembly active

Input initialized workspace fc9a9d84, no baseline or incoming leads. Output and verification pending.

## Round 1 disassembly result, incomplete

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

| Physical | Code | Other classified | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 02 | 1685 | 6507 | 8192 | 0 | 229 |
| PRG 03 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 05 | 626 | 7566 | 8192 | 0 | 171 |
| PRG 06 | 2365 | 5827 | 8192 | 0 | 831 |
| PRG 07 | 1342 | 6850 | 8192 | 0 | 208 |
| PRG 08 | 2203 | 5988 | 8191 | 1 | 896 |
| PRG 09 | 7732 | 458 | 8190 | 2 | 73 |
| PRG 10 | 208 | 7984 | 8192 | 0 | 0 |
| PRG 11 | 2727 | 5464 | 8191 | 1 | 761 |
| PRG 12 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 13 | 6115 | 2069 | 8184 | 8 | 1535 |
| PRG 14 | 7686 | 506 | 8192 | 0 | 2148 |
| PRG 15 | 7609 | 583 | 8192 | 0 | 3247 |
| CHR 00 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |

40,298 code and 221,850 other classified bytes. All 1136 regions have structural evidence. 10,099 instruction bytes from 4,956 distinct accepted opcode sites including assisted runs. Observed describes the sampled union only. Full commentary review pending.

Verified [baseline](baseline-verification.json) once and [pass-001](pass-001-verification.json) after map.validate, map.save, map.export and checkpoint. Assembly rebuilt byte-identically to fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. [Checkpoint map](../maps/pass-001.json) SHA256 491f47b51b5977bedfe0b03f4fc22426190e692459031bbc44d22337b9fe9f5b. No incoming lead IDs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios and incremental gains](scenarios.json) and [game notes](gameplay.md) cover ordinary title, waterfall, mountain and assisted ice enemy, forest, lava, castle, special stage, cloud battle and reunion. Credits timing deferred. Frame-only detail intentionally discarded, aggregate drops zero. Natural continuation farther added 19 sites in sorted trace union. Other representative visits after cloud combat added as few as 0–49. Residuals center on bypassed bytes with no clear additional gameplay trigger.

[Static scan](r1/scan.py), [instruction evidence](r1/scan.json), [pattern check](r1/check.py) and [annotation logic](r1/apply.py) document the first pass. Scripts represent this historical batch against the initial empty state. Do not reapply over a populated map. Discovery with the three vectors in fixed bank 15 yielded 105 candidates, supplemented by bank-local flow from accepted trace roots and service contracts. C26E/C27C select MMC3 registers 6/7 in normal mode, C276/C284 compare identity bytes. Stored views resolve the executing slot and fixed pair. Other slots left null unless required. Exact sampled contexts retained in r1/*.trace. C055/C068 and C294 fetch indexed targets, and C2AC consumes its caller's return word, fencing inline dispatch data. Bank 8 at 803E selects object handlers. D227 maps bank 9 or 13 via $30 and 8028, distinguished by matching LDX $20 routines vs aligned JMP stubs. Paired indexed loads and indirect jumps identify nested state tables. Fixed and banked alternate jumps align between established handlers and converge on specific local action tails. Reachability remains open for static paths.

Checked gap boundaries, local indexed references, repeated record layouts and candidate opcode runs. Area banks have directory words, tile grids, command fields and tails. The C353 sprite chain and BA72 audio service explain large non-code blocks in 10–13. Generic data claims cover mixed payloads without inferring a single schema. The bank 10 constant BNE at 9FA4 skips following data. CHR is physical PPU pattern storage. Recheck boundaries on conflicting evidence.

Redirect frontier in hex file offsets, sizes one unless noted. 10065 and 1B36E are EA immediately skipped by synthetic RTS frames. Compare 804C in bank 8 with B35x in bank 13 to determine structural role. 13DEE, 13EED, 1A0DB, 1A922, 1B1E3 and 1B290 are isolated 60 bytes. Test routine-end duplication and neighboring alternate entry contracts. 173E2 is 68 before a shared cleanup, requiring stack analysis. 1A013–1A015 resembles a JMP to BB36 at bank 13 A003 but also sits at a service directory origin. Inspect callers, alternate slots and directory layout. No decision from opcode validity alone. These short gaps remain materially ambiguous under the direct flow scan.

## Round 1 — commentary active

Disassembly output pass-001 verified, incomplete. No lead IDs consumed or produced. Input to commentary is pass-001, all source pending.

## Round 1 — commentary handoff

[Commentary](handoffs/round-1-commentary.md) reviewed all 40,298 code and 221,850 other classified bytes. All 12 unknown bytes annotated. The [verification](../commentary/verification.json) matched the original SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791 and the reading copy was refreshed. Final editorial audit pending. Static review only, no new gameplay scenarios or structural edits. Redirect should inspect the busy NMI audio call. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary follow-up checked all 370 direct-call targets, repaired labels at shared destinations and synchronized actor and video constants. [Source inventory](../commentary/review.json) carries 1,510 refreshed unit records. Fresh [verification](../commentary/verification.json) matched the original SHA-256 and the reading copy was refreshed. Structural map and redirect frontier unchanged.

## Round 1 — redirect active

[Commentary](handoffs/round-1-commentary.md) pass-001 → unchanged map, full inventory reviewed and repaired including direct calls and shared joins. [Verified](../commentary/verification.json) source d1047915, reading copy refreshed. No formal lead IDs yet. Redirect input pass-001, ten gaps and busy NMI finding.

## Round 1 — redirect complete

Pass-001 unchanged. [r1-contracts](redirect/r1-contracts/review.md) checked all gaps using cross-bank caller, stack and repeated tail comparisons beyond direct flow. [Handoff](handoffs/round-1-redirect.md) proposes nine bytes R1-A through D, E/F blocked. [Scenarios](scenarios.json) extended through end inscription and area $22. No toolkit issues.

## Round 2 — disassembly active

Input pass-001 and R1-A through D for independent review. E/F retained for evidence review.

## Round 2 disassembly, incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

| Physical | Code | Other classified | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 1685 | 6507 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 626 | 7566 | 8192 | 0 |
| PRG 06 | 2365 | 5827 | 8192 | 0 |
| PRG 07 | 1342 | 6850 | 8192 | 0 |
| PRG 08 | 2203 | 5989 | 8192 | 0 |
| PRG 09 | 7734 | 458 | 8192 | 0 |
| PRG 10 | 208 | 7984 | 8192 | 0 |
| PRG 11 | 2727 | 5464 | 8191 | 1 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 6120 | 2070 | 8190 | 2 |
| PRG 14 | 7686 | 506 | 8192 | 0 |
| PRG 15 | 7609 | 583 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

40305 code, 221852 other, all 1143 regions have evidence. Static changes only. Observed annotations unchanged at 10,099 bytes including assisted runs. Reused [scenarios](scenarios.json) through assisted reunion, end inscription and $22 shortcut. Staff text unconfirmed. Late samples added no opcode outside the prior decode. No new play or forced entries would discriminate these bypassed bytes.

[Review windows and validation](r2/verification.log), [annotation script](r2/apply.py), [prior reference audit](redirect/r1-contracts/audit.log) and [stack and bank analysis](redirect/r1-contracts/review.md). File offsets hex, banks decimal.

* R1-A verified 1A013–15. The literal X pair at 1E181 selects [12,13,14,15] before JSR A003. BB36 at the independent tick word A00B and balanced channel return confirm a tail jump. The zeros and directory beginning A006 remain data. The tick and caller paths were already classified.
* R1-B verified 10065 and 1B36E as Data. Bank 8 $8055 and bank 13 $B35E are encoded as synthetic return words. Both EA slots make the word point immediately after JMP indirect, and RTS advances to the established PLA or RTS. The consistent placement with different stack continuations favors spacers over separately entered NOPs.
* R1-C verified 13DEE and 13EED in [8,9,14,15]. The exact AnimateActor/RTS, RTS, LDX $20 boundary at 13160 has adjacent dispatch words B150/B151. The independent destinations at 10150 and 1016A fix the right boundaries. Another double return before LDX at 12578 takes a local BNE. The common synthetic frame and same-bank full template support return stubs. Ordinary single RTS/LDX seams require no pad and these starts have opposite parity. The other 60 data examples lack this prologue and have indexed reads.
* R1-D verified 1B1E3 and 1B290 in [8,13,14,15]. Distinct masks in otherwise identical 11-byte flag gates reserve the fourth byte after BEQ at both exits. The independent JMP A53C at 1A546 confirms a local RTS precisely after JMP B336. The two alternatives with three-byte exits at A0CC onward show no alignment requirement. A spare byte cannot be excluded absolutely, but exact repeated epilogues on matching actor frames favor code. No actual selection claimed for C or D. Revisit A–D on conflicting control or data evidence.
* R1-E stays blocked in bank 13. 1A0DB shares a short 60 60 A6 20 seam, but the clear-three-fields retirement path lacks the longer bank 9 animation match or another analogous bank 13 retirement boundary. At 1A922 the previous JMP A894 already reaches RTS. The related phase exit at 1A8CE jumps to the same return without an extra RTS. No matching gate as in D. A redundant exit versus incidental spare remains open. Seek a homologous exit or independent alternate contract.
* R1-F stays blocked at 173E2 in bank 11. Cancellation paths select B3D3 or B3D7 without an extra stack byte. PLA would consume the return address on those frames. Reopen for evidence of a distinct stacked path or data use. No unchanged retry proposed.

[Pass-002](../maps/pass-002.json) after map.load, map.validate, map.save and map.export from pass-001. [Checkpoint verification](pass-002-verification.json) matched original SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. Current source commentary refresh and residual review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input verified pass-002 after R1-A through D. Preserve pass-001 commentary, refresh changed ranges and dependencies.

[Round 2 commentary](handoffs/round-2-commentary.md) pass-002 unchanged. All 1,146 entries reviewed, reading refreshed, [verification](../commentary/verification.json) byte-identical, source 9a5d2227. No new IDs.

## Round 2 — redirect active

Input pass-002, R1-E/F remaining. Compare accepted control templates and alternative inferences.

## Redirect 2 on pass-002

[Frame review](redirect/r2-frames/review.md) and [handoff](handoffs/round-2-redirect.md). Comparing retirement effects across banks reopened 1A0DB as R2-E1. Nested phase and stack escape controls leave 1A922 and 173E2 unresolved. Three unknown, one proposed, no classification changes.

## Round 3 — disassembly active

Input pass-002 and R2-E1 for independent review.

## Round 3 disassembly, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

| Physical | Code | Other classified | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 1685 | 6507 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 626 | 7566 | 8192 | 0 |
| PRG 06 | 2365 | 5827 | 8192 | 0 |
| PRG 07 | 1342 | 6850 | 8192 | 0 |
| PRG 08 | 2203 | 5989 | 8192 | 0 |
| PRG 09 | 7734 | 458 | 8192 | 0 |
| PRG 10 | 208 | 7984 | 8192 | 0 |
| PRG 11 | 2727 | 5464 | 8191 | 1 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 6121 | 2070 | 8191 | 1 |
| PRG 14 | 7686 | 506 | 8192 | 0 |
| PRG 15 | 7609 | 583 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

40306 code, 221852 other, all 1144 regions have evidence. Static changes only. Observed annotations unchanged at 10,099 bytes including assisted runs. Reused [scenarios](scenarios.json) through assisted reunion, end inscription and $22 shortcut. Staff text unconfirmed. Late samples added no opcode outside the prior decode. No new play or forced entries would discriminate these bypassed bytes.

[Byte checks and validation](r3/verification.log), [annotation](r3/apply.py), [reference audit](redirect/r1-contracts/audit.log), [frame review](redirect/r2-frames/review.md). Hex offsets, decimal banks.

* R2-E1 verified as Static Code 1A0DB, $A0CB [8,13,14,15]. Behavior words 100B2/DA select A02B/A019, jumping to A066/A0CC. Between them the retirement call at 1A0CE invokes a nine-byte clone of 109A3, clearing flags and type. The three extra stores preserve A=0 and the stack, as corroborated by shorter store extensions at 1A12D and 1A139. This corrects the prior focus on matching the animation tail. BNE at 12572 skips retirement and RTS to a second RTS before a separately dispatched slot reload. Independently B150/B151 at 100EC prove the same separate return before a slot reload without needing a branch. The 8055 synthetic frame resumes at 8056 PLA TAX, already mapped. 10186 shows a single retirement return directly before LDX, so no spacer is required. A spare byte remains possible but lacks the independent placement evidence of the EA spacers or indexed fields. This supports the separate return only, with no selection claimed. Revisit on conflicting data or entry evidence.
* R1-E blocked only at 1A922 $A912 [8,13,14,15]. JMP A894 reaches an RTS from each of three nested phases, only one followed by 60. No retirement or actor reload match. A spare and standalone exit remain plausible pending comparable nested exit or data evidence.
* R1-F blocked 173E2 $B3D2 [?,11,14,15]. B3CF jumps away. On the known cancellation paths a PLA would consume the low return byte because no save follows dispatch. Seek an independent saved-byte path or data evidence. Neither isolated byte has a clear non-code pattern or indexed consumer.

[Pass-003](../maps/pass-003.json) after map.load, map.validate, map.save and map.export from pass-002. [Verification](pass-003-verification.json) byte-identical SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. Commentary refresh pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — commentary active

Input verified pass-003 after R2-E1. Preserve pass-002 work and refresh affected commentary.

[Round 3 commentary](handoffs/round-3-commentary.md) complete for current source. Verified byte-identical and refreshed reading copy. Two unknown bytes unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 23 GiB and scratch 4 KiB.

## Round 3 — redirect active

Input pass-003, source 9c785add. No new commentary IDs. Review R1-E remainder and R1-F under current accepted standards.

[Round 3 redirect](handoffs/round-3-redirect.md) complete on pass-003. [Review](redirect/r3-exits/review.md) corrects the nested frame comparison at 12578, expands equivalent shared exits and checks post-JMP pulls. No ready lead or map change. Two isolated bytes remain ambiguous, 173E2 and 1A922. Coordinator rejection review pending. No toolkit issues.

## Round 3 — coordinator rejection decision and final editorial acceptance pending

I accept the [rejection review](redirect/r3-exits/review.md) after checking the [comparison ledger](redirect/r3-exits/check.log), its generating logic, the [reference ledger](redirect/r1-contracts/audit.log), [retirement controls](redirect/r2-frames/check.log) and current source. At 1A922 a nested JSR permits RTS, as it does at StartHighArc. This corrects the earlier frame distinction without invalidating the established retirement bypass at 12578. The three phase words at 1AA59 instead select paths already converging on A894, and the comparable ChildAttack phases also need no extra exit. Neither the independent slot reload nor a recurring gated retirement distinguishes this byte from a spare. At 173E2 the second-window JSR sits above any saved caller values. Seven branches or jumps select the following clear, with no matching extra push. The next load destroys the pulled value and flags. That excludes an inserted pull on known paths only. No separate saved-byte path or repeated layout identifies a detached cleanup. Neither isolated byte has positive non-code evidence like the encoded return spacers. Forcing entry would assume the missing contract. No supported revised test remains. Classification stops incomplete on pass-003. Final editorial check and archive selections follow.

[Final editorial review](../commentary/editorial-audit.md) and [automated audit](../commentary/audit.json) passed on pass-003. Rebuild byte-identical and reading copy refreshed. Map and state unchanged. No toolkit issues found. Free 23 GiB and scratch 4 KiB.

## Terminal handoff — round 3, incomplete classification

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. Pass-003 has 40,306 code bytes and 221,852 other classified bytes. Observed annotations cover 10,099 bytes including assisted runs. [Scenarios](scenarios.json) include the end inscription, with staff text unconfirmed. The [lead history](leads.json) has five verified proposals and two residual questions. R1-F at file 0x173E2 ($B3D2, bank 11) and R1-E at 0x1A922 ($A912, bank 13) each remain one byte unknown. The [final review](redirect/r3-exits/review.md) and coordinator decision above exhaust supported methods. Reopen on distinguishing evidence such as a separate local save, a comparable redundant phase exit or a specific data read. Historical source line numbers refer to their respective review snapshots. Use the [current locations](../commentary/uncertainties.md) after editorial changes.

[Pass-003](pass-003-verification.json), current map, store and both frozen inputs agree on digest 6b740145151836bc7ae3ac47ebee8db72d24a3d07c4fbf24a501a82a1d01bc94. Configured store and map validation passed. [Final editorial findings](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 1,146 entries and 1,526 unit records. All classified code bytes have reviewed coverage. [Verification](../commentary/verification.json) matched the original ROM byte for byte. [Current source](../commentary/source/game.asm) SHA-256 a422d6beb187e7f40f4bcf28d77e35cc4b65b11c5fe27dc109f171912318211c matches the audited file and the body of the [reading copy](../commentary/reading-after.asm). Address-based historical map identifiers are preserved in the frozen evidence only where applicable. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) account for all 24 additional Markdown documents. Preserve the 18 handoffs, plans, reviews and prior progress and uncertainty records. Omit six superseded instruction copies. No archive, cleanup or publication performed. Free disk 23 GiB, scratch 4 KiB.

## Round 4 — pass-004 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes two user-authorized exceptions to structural proof. Independent evidence still supports 262158 bytes, with two structurally unresolved. Of 221854 other bytes, 221852 have structural evidence. All 40306 code bytes remain unchanged. Observed annotations still cover 10099 bytes including assisted runs. No research, gameplay or new reachability claims.

The physical complement of pass-003 was exactly `[[95202,1],[108834,1]]` in decimal offset and length, within the ten-byte cap. Only these two one-byte ranges were assigned unlabeled generic Data via map.annotate with Manual provenance and confidence 0.0. Their meaning and code-versus-data role remain unknown. All 1144 prior regions survived unchanged.

* R1-F, region 1145, [0x173E2, 0x173E3), PRG 11, $B3D2 [?,11,14,15]. Known paths bypass the byte and lack a saved byte for a separate pull.
* R1-E, region 1146, [0x1A922, 0x1A923), PRG 13, $A912 [8,13,14,15]. The shared return leaves a separate exit and a spare byte plausible.

The [prior review](redirect/r3-exits/review.md) and [lead outcomes](leads.json) stand. Both structural questions remain blocked absent distinguishing evidence. Neither exception proves data or execution.

[Application](r4/apply.py) and [validation log](r4/verification.log) cover map.load, map.validate before and after annotation, map.save and map.export. Internal state, current export and [pass-004](../maps/pass-004.json) agree on SHA-256 82bcfe9745de5ff92e009bd5dea960daa69d17dbc3acf447641146ab518001cf. Checkpoint map validation passed and [rebuild](pass-004-verification.json) matched unchanged input SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free disk 23 GiB and scratch 4 KiB. Commentary refresh pending.

| Physical bank | Code | Other incl. exceptions | Manual subset | Map unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 0 | 0 |
| PRG 01 | 0 | 8192 | 0 | 0 |
| PRG 02 | 1685 | 6507 | 0 | 0 |
| PRG 03 | 0 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 |
| PRG 05 | 626 | 7566 | 0 | 0 |
| PRG 06 | 2365 | 5827 | 0 | 0 |
| PRG 07 | 1342 | 6850 | 0 | 0 |
| PRG 08 | 2203 | 5989 | 0 | 0 |
| PRG 09 | 7734 | 458 | 0 | 0 |
| PRG 10 | 208 | 7984 | 0 | 0 |
| PRG 11 | 2727 | 5465 | 1 | 0 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 6121 | 2071 | 1 | 0 |
| PRG 14 | 7686 | 506 | 0 | 0 |
| PRG 15 | 7609 | 583 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |

[Disassembly handoff](handoffs/round-4-disassembly.md)

## Round 4 redirect — pass-004

[Terminal reconciliation](handoffs/round-4-redirect.md) confirmed 262,160 bytes mapped, zero unknown, including two Manual Data exceptions with unresolved structure. [Leads](leads.json) R1-E and R1-F remain blocked, five verified, none added, updated or ready. Zero additional bytes proposed or accepted. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 4 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](handoffs/round-4-disassembly.md) moved pass-003 to [pass-004](pass-004-verification.json). [Commentary](handoffs/round-4-commentary.md) then reconciled the two previous gaps with the map, retained all unchanged review credit and completed readability without consuming or producing new leads. [Redirect](handoffs/round-4-redirect.md) retained pass-004 unchanged. The accepted round 3 rejection decision still applies. The user authorized Manual generic Data for exactly [[95202,1],[108834,1]]. R1-F lacks a demonstrated save for a pull and R1-E could be an extra exit or spare byte. Both meanings remain unknown. Structural support covers 262158 bytes. Only the two exceptions depend on authorization. No further actionable [leads](leads.json).

Final store and map validation passed. Current map, state, checkpoint and frozen commentary inputs match SHA-256 82bcfe9745de5ff92e009bd5dea960daa69d17dbc3acf447641146ab518001cf. After redirect the strict [audit](../commentary/audit.json) passed for 1146 regions and 1526 unit records. Reviewed units cover every one of the 40306 code bytes. [Editorial findings](../commentary/editorial-audit.md), [source](../commentary/source/game.asm) and refreshed [reading copy](../commentary/reading-after.asm) agree. [Rebuild](../commentary/verification.json) and checkpoint both match unchanged input SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791.

[Archive options](../archive-options.json) preserve the fallback record, game details and 24 additional documents. Nine superseded instruction copies are omitted. No unaccounted Markdown, archive execution, cleanup or publication. Free disk 23 GiB, scratch 4 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
