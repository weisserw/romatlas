# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Initialized workspace, no checkpoint or leads consumed. Inspect and baseline pending.

Inspect and baseline verified against workspace.json. MMC3 Might and Magic Book I. Reset and natural gate trace saved. Found active map $9e, request $9d, supported 01..37 by A178, bank/slot dispatch A186 via C2C4. Artificial Astral via A345 return override confirmed. Structural review underway.

## R1 disassembly — incomplete
Inspected mapper 4, baseline and pass-001 then pass-001b verified byte-identical. Final [verification](pass-001b-verification.json), [map](../maps/pass-001b.json), [source](../generated/pass-001b), state.json and maps/current.json validated. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No editorial review yet.

[Scenarios](scenarios.json) and [research](gameplay.md). Natural startup, new game and walking. Artificial map and input-return changes bypassed progression through $A345 or $A186 with preserved caller. Soul Maze alien, Astral Inner Sanctum reward and return to town, Poltergeist combat confirmed by framebuffer inspection. No natural completion claim. Bounded traces in reset1, walk1, soulTrace and battle1 JSON files, gateAstral intermediate subset. 3876 physical opcode sites, 8248 instruction bytes Observed. No aggregate drops or step limits. PRG RAM execution excluded. Do not combine branch traces as one timeline.

Static evidence in class1.py and plus1.py (historical recipes, do not rerun on current map). Discovery FF70 reset, FFEF indirect NMI via $067E, DB8D IRQ via $0204 and A000. Initial [0,1,30,31], C000 sets [22,29,30,31]. MMC3 register 6 and 7 writes and saved $0207/$0208 explain C2C4 and C2F2 far calls, $04BC holds XY. Static traversal uses stable windows under return-to-caller contracts, no speculative low window targets from fixed code, null slots for unspecified banks. CHR selection preserves PRG. Field redraw [23,24,30,31] and audio [15,21,30,31] separately traced. Explicit bank and stub dispatch A186 after A178 1..55 check, all 55 JMP stubs match, direction reversal A225 twice. Descriptor array +74 indexes all 55 pairs copied by D7A8. Field menu, action and effect vector tables checked against adjacent handlers and coherent tails, bank 15 synthesized RTS via $8329 table. Additional isolated service routines inferred from matching register saves, buffer loops, PPU or APU operations and shared exits. All candidate widths checked via toolkit, no overlapping instructions. No inferred reachability. Repeated encoded text, records, plane, tile and numeric runs checked against adjacent code boundaries and representative consumers. Generic data boundaries may include multiple formats.

Further work needs local review of short gaps around branch exits and inline constants, audio bank 15 $1E870/$1E914 channel updates and command routing, fixed $3C851 buffer setup and $3D814 mixed string and service calls. Examine tiny bank 8/9 inter-handler islands for shared local exit patterns and $FF00 jump into zero run for intended BRK versus stale transfer. Broad inputs now mostly revisit classified paths, small islands require individual contracts. Preserve actual aliases, especially uploaded PRG RAM source unknown.

ROM classification: 99.42% (521289 / 524304 bytes classified; 3015 bytes unknown).

111427 code, 409862 data including header 16 and CHR banks 0–31 each 8192 data, zero unknown. 1215 annotated regions. [Physical gaps](r1-unknown.txt) hex start, exclusive end.

PRG | Code | Data | Classified | Unknown
---|---|---|---|---
0 | 5100 | 3092 | 8192 | 0
1 | 5488 | 2566 | 8054 | 138
2 | 5244 | 2817 | 8061 | 131
3 | 4242 | 3887 | 8129 | 63
4 | 4834 | 3284 | 8118 | 74
5 | 3816 | 4314 | 8130 | 62
6 | 4498 | 3670 | 8168 | 24
7 | 4182 | 3986 | 8168 | 24
8 | 4830 | 2822 | 7652 | 540
9 | 4511 | 3078 | 7589 | 603
10 | 3275 | 4836 | 8111 | 81
11 | 4545 | 3576 | 8121 | 71
12 | 1837 | 6339 | 8176 | 16
13 | 1524 | 6650 | 8174 | 18
14 | 924 | 7264 | 8188 | 4
15 | 2309 | 5729 | 8038 | 154
16 | 997 | 7195 | 8192 | 0
17 | 7307 | 809 | 8116 | 76
18 | 6253 | 1921 | 8174 | 18
19 | 5472 | 2693 | 8165 | 27
20 | 2647 | 5512 | 8159 | 33
21 | 96 | 8096 | 8192 | 0
22 | 5388 | 2761 | 8149 | 43
23 | 1921 | 6228 | 8149 | 43
24 | 0 | 8192 | 8192 | 0
25 | 0 | 8192 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 0 | 8192 | 8192 | 0
28 | 0 | 8192 | 8192 | 0
29 | 6806 | 1146 | 7952 | 240
30 | 7318 | 585 | 7903 | 289
31 | 6063 | 1886 | 7949 | 243

## Round 1 · commentary active
Input pass-001b verified byte-identical. No redirect leads consumed. Full current-source reading and verification pending.

R1 commentary complete on pass-001b. [Full scope](../commentary/progress.md), [verified](../commentary/verification.json), reading copy refreshed. No map change. 214 potential referenced spans in [questions](../commentary/uncertainties.md). No toolkit issues found.

## Round 1 · redirect active
Input pass-001b, 351 gaps, no incoming lead IDs.

Redirect r1 checkpoint in [plan](redirect/r1/plan.md). Signature write unavailable (NES-01). Frame 6 diversion stalled during erase. Earlier frame 5 PC override showed the complete even-address BRK path from $FF00 to reset in [artificial trace](redirect/r1/boot2.json), conflicting with 110 previously classified data bytes (55 opcode positions). $6010 build found at $E357. Preparing combined static and artificial handoff.

## Round 1 redirect handoff

pass-001b, full R1 commentary, no prior leads. [Attempt](redirect/r1/findings.md) and [exact complement](redirect/r1/ledger.json), 351 intervals in 363 split rows, 3,015 unknown. No map changes or accepted gain. [Combined leads](leads.json) r1-reset, audio, encounter, event, mixed, indexed, glyph, service and bridge ready for review (3,005 unknown bytes proposed). r1-hold blocked (10 bytes in nine intervals). Artificial signature-bypass [trace](redirect/r1/boot2.json) additionally contradicts 55 prior data bytes at even $3FF12..3FF7E, requiring independent replacement review. Confirmed all candidate direct branch, JMP and JSR targets reached known or proposed instruction starts with ledger slots. [Scenarios](scenarios.json) reviewed. [NES-01](toolkit-issues.md) one nonblocking missing feature, no bugs found. No editorial or completion claim.

## Round 2 · disassembly active
Input pass-001b. Review nine r1 proposals above and conflicting reset annotation.

## Round 2 disassembly · incomplete

ROM classification: 100.00% (524294 / 524304 bytes classified; 10 bytes unknown).

Rounded percentage. 112163 code, 412131 data including text, 16 header and 32 CHR banks each 8192 data. 1679 evidence-bearing regions. 8304 Observed bytes including 56 artificial BRKs. Reused [scenarios](scenarios.json), no additional play. [Verified byte-identical](pass-002-verification.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002), state.json validated and maps/current.json exported. New source review pending. [Toolkit report](toolkit-issues.md) NES-01 remains nonblocking, no new findings.

[Checks and remaining questions](r2-review.md), [leads](leads.json). Verified r1-reset +2 and 55 former data bytes corrected to code, audio +149, encounter +1361, event +155, mixed +294, indexed +663, glyph +68, service +309 and bridge +4. r1-hold blocked. Unknown physical bytes (hex) 1E016, 3B121, 3CBD9, 3CC4B, 3CFD2, 3D21A, 3D684, 3D685, 3DAF0, 3E4CD.

PRG | Code | Data | Classified | Unknown
---|---|---|---|---
0 | 5100 | 3092 | 8192 | 0
1 | 5519 | 2673 | 8192 | 0
2 | 5266 | 2926 | 8192 | 0
3 | 4276 | 3916 | 8192 | 0
4 | 4850 | 3342 | 8192 | 0
5 | 3827 | 4365 | 8192 | 0
6 | 4498 | 3694 | 8192 | 0
7 | 4206 | 3986 | 8192 | 0
8 | 4879 | 3313 | 8192 | 0
9 | 4514 | 3678 | 8192 | 0
10 | 3306 | 4886 | 8192 | 0
11 | 4574 | 3618 | 8192 | 0
12 | 1840 | 6352 | 8192 | 0
13 | 1534 | 6658 | 8192 | 0
14 | 928 | 7264 | 8192 | 0
15 | 2434 | 5757 | 8191 | 1
16 | 997 | 7195 | 8192 | 0
17 | 7312 | 880 | 8192 | 0
18 | 6253 | 1939 | 8192 | 0
19 | 5475 | 2717 | 8192 | 0
20 | 2661 | 5531 | 8192 | 0
21 | 96 | 8096 | 8192 | 0
22 | 5394 | 2798 | 8192 | 0
23 | 1921 | 6271 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 0 | 8192 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 0 | 8192 | 8192 | 0
28 | 0 | 8192 | 8192 | 0
29 | 6844 | 1347 | 8191 | 1
30 | 7429 | 756 | 8185 | 7
31 | 6230 | 1961 | 8191 | 1

## Round 2 · commentary active
Input pass-002 verified. Carry R1 review by unchanged evidence and update dependencies.

R2 [commentary](../commentary/progress.md) reviewed all 1688 regions and 2561 units. [Verified](../commentary/verification.json) byte-identical, reading copy refreshed. NES-01 remains nonblocking.

## Round 2 · redirect active
Input pass-002, r1-hold plus comparisons in r2-review.md.

## Pass-002 redirect handoff
[New comparison](redirect/r2/handoff.md) of display loop exits and caller pairs reopens r1-hold for four static bytes. [Ledger](redirect/r2/results.txt) nine spans, ten bytes unknown, no acceptance or runtime change. Six bytes remain blocked. NES-01 nonblocking.

## Round 3 · disassembly active
Input pass-002, r1-hold reopened on four bytes.

## Round 3 disassembly · incomplete

ROM classification: 100.00% (524297 / 524304 bytes classified; 7 bytes unknown).

112166 code and 412131 data including header 16 and CHR 0–31 each 8192 classified, zero unknown. PRG 0–14 and 16–28 each 8192 classified, zero unknown. PRG 15, 29, 31 each 8191 classified, one unknown. PRG 30 has 8188 classified, four unknown. Remaining physical offsets $1E016, $3B121, $3CBD9, $3CC4B, $3CFD2, $3DAF0, $3E4CD.

[r1-hold](leads.json) verified three Static returns D20A and D674/5, blocked seven including CFC2. [Evidence and handoff](r3-review.md). Reused [scenarios](scenarios.json), unchanged 8304 Observed bytes. Validated state.json and exported maps/current.json. [Checkpoint](../maps/pass-003.json), [generated source](../generated/pass-003), [byte-identical verification](pass-003-verification.json). Commentary pending. [NES-01](toolkit-issues.md) remains one nonblocking missing feature, no new findings.

## Round 3 · commentary active
Input pass-003, three new return stubs.

R3 [commentary](../commentary/progress.md) complete, 1689 regions and 2564 units, [verified](../commentary/verification.json) byte-identical and reading refreshed. NES-01 nonblocking.

## Round 3 · redirect active
Input pass-003 and r1-hold residual seven.

R3 redirect on pass-003 incomplete. [Review](redirect/r3/handoff.md) and [seven-byte complement](redirect/r3/results.txt). Checked cue indexing, conditional JSR equivalents, menu substitutions and service continuations. No new proposals. r1-hold blocked, 524297 classified. No source or state edits, NES-01 unchanged. Coordinator rejection review pending.

### Coordinator rejection review and final acceptance in progress

I inspected the [review](redirect/r3/handoff.md), [seven physical windows and call continuations](redirect/r3/results.txt), [return chains and alternate bank calls](redirect/r2/results.txt) and corresponding instructions in the pass-003 commentary. Both audio jumps skip $1E016 and the cue stride indexes forward from beyond reset. Banked calls at that CPU offset use other banks. Neither a timing prelude nor a data alignment slot follows. At $3B121 the two checks bypass the byte and the other jump to B19B lacks the suffix. The +4 JSR analogues require returns, unlike this JMP. At $3CC4B the equivalent menu calls support the JMP veneer but leave its trailing byte unconstrained. At $3CFD2 the seven-step loop returns already, the eight-step variants have no such slot and the AD68 bridge is specific to another service. At $3CBD9, $3DAF0 and $3E4CD the pointer, caption and display paths each have their own completed returns. The alternate glyph exits target the preceding RTS. Unlike the CEC2/3 and D20B comparisons, those single bytes lack both a recurring paired layout and matching service positions. This is a difference in structural support, independent of reachability. The byte values and exact gaps are compatible with code, while isolated separators remain viable and have no independent fill or data pattern. No smaller ranges or discriminating new entry or progression test remain. Accept terminal incomplete structural handoff, r1-hold unresolved, no ready leads. Editorial and verification checks pending.

## Terminal handoff · pass-003 · classification incomplete

ROM classification: 100.00% (524297 / 524304 bytes classified; 7 bytes unknown).

[Final counts and residuals](final-handoff.md), [leads](leads.json), [rejection review](redirect/r3/handoff.md), [current commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [audit](../commentary/audit.json). The configured release validated store and map. Verified the frozen hashes, current assembly hash against both successful rebuild reports and reading copy against source expansion. Final editorial acceptance covers 1689 regions and 2564 units. No deferred readability ranges. Some field meanings remain uncertain. [NES-01](toolkit-issues.md) is one nonblocking missing feature. No ready leads. The conditional reentry criteria in the rejection review remain available.

[Archive options](../archive-options.json) select fourteen further documents and omit six duplicate instruction files plus the duplicated R1 notes. All additional Markdown accounted for per scripts/archive.py. Earlier research line numbers refer to the contemporaneous listings. Use physical offsets after editorial changes. No archive, cleanup or publication performed.

## Pass-004 · user-authorized exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The map includes 524,297 evidence-backed bytes and seven user-authorized Manual Data bytes of unknown meaning. Code remains 112,166 bytes. Data including header and CHR totals 412,138 bytes. The observed subset remains 8,304 bytes. No new execution or research took place.

After loading the [pass-003 state](../maps/pass-003.json), analysis.unknown matched the entire authorized physical list exactly, in decimal [offset,length] pairs including the header.

`[[122902,1],[241953,1],[248793,1],[248907,1],[249810,1],[252656,1],[255181,1]]`

PRG15 $1E016 could be NOP. PRG29 $3B121, PRG30 $3CBD9, $3CC4B, $3CFD2, $3DAF0 and PRG31 $3E4CD could be RTS. Spacing remains plausible throughout. The [prior assessment](final-handoff.md) and [r1-hold review](redirect/r3/handoff.md) stand. Only the user's exception resolved their map treatment. Each map.annotate entry has Manual provenance and zero confidence in structural inference. No reachability or specific purpose is asserted.

All 32 physical PRG banks and all 32 CHR banks each have 8,192 classified bytes and zero unknown. The header has 16 classified bytes and zero unknown. All 1,682 earlier region records compare unchanged. Internal validation passed and analysis.unknown returned zero. The saved state, exported current map and validated [pass-004 map](../maps/pass-004.json) share SHA-256 `952d55b71588f3ae29a92de043f6bff248d89ebd4532f7c5ca5360d5a1b5e2c7`. The [fresh assembly](../generated/pass-004) rebuilt [byte-identically](pass-004-verification.json) against unchanged input. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. No new issues. Editorial review of pass-004 remains separate.

[Retained pass-004 handoff](pass-004-handoff.md)

## Round 4 · commentary complete and redirect closure started

Input and output remain pass-004. [Commentary handoff](../commentary/progress.md) covers 1,689 regions and 2,564 units, including the seven Manual notes. [Standalone rebuild](../commentary/verification.json) matched the input. Reading refreshed. No new leads. Redirect is limited to checking the complement and recording closure under the user exception.

## Round 4 · redirect closed

[Closure check](redirect/r4/handoff.md) confirmed pass-004 unchanged on input and output. The physical complement is empty across 524,304 bytes. Seven Manual Data bytes remain ambiguous under the user exception. The earlier r1-hold rejection still applies. [Lead register](leads.json) records no added or updated IDs, no ready leads and zero proposed bytes. Coordinator audit pending.

## Round 4 · terminal handoff under the user exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

[Pass-004 conclusions](pass-004-handoff.md) supersede the pass-003 map counts. Structural evidence still covers 524,297 bytes. The seven explicitly authorized Manual bytes settle map coverage only. The [redirect review](redirect/r4/handoff.md) retains the r1-hold uncertainty. No further research or execution.

Validated the internal store and portable map with the configured release. The checkpoint, current map, saved state, frozen inputs and source mapping match. The [strict editorial audit](../commentary/audit.json) passed and rebuilt byte-identically. Checked all source anchors for 2,564 units, 1,689 region boundaries and the reading copy against current source. No pending editorial work. NES-01 remains nonblocking.

Checked the document contract in scripts/archive.py. [Archive options](../archive-options.json) retain the game profile, exception record and 18 additional documents. Nine duplicate instruction files and a duplicate set of first-round notes account for all ten omissions. No archive, cleanup or publication performed.
