# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly checkpoint pass-001


ROM classification: 98.09% (257160 / 262160 bytes classified; 5000 bytes unknown).

Bank | Code | Data incl. Image | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 8192 | 0 | 28
PRG 3 | 0 | 3193 | 3193 | 4999 | 0
PRG 4 | 2334 | 5858 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 8192 | 0 | 0
PRG 6 | 5130 | 3061 | 8191 | 1 | 175
PRG 7 | 36 | 8156 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 8192 | 0 | 0
Whole file | 24658 | 232502 | 257160 | 5000 | 7228

919 annotated regions with evidence, 160 labels. Observed counts include operands and artificial runs. Separate full source commentary review pending.

Incomplete. No incoming leads. See [scenarios](scenarios.json), [investigation](investigation.md) and [NES-01](toolkit-issues.md) for the ignored controller fields. Internal map.validate passed. [Checkpoint pass-001](pass-001-verification.json) validated and verified byte-identical, map SHA-256 b70bfb0fcdab6956d7648161f0ce4a18026222baddf2ce2588ed6480fd80dfa4. Source at ../generated/pass-001/game.asm. Baseline also passed byte identity.

### Handoff

Natural mode and event selection exercised all six sports. Artificial Total reached podium, congratulations and high-score medal. See [gameplay](gameplay.md), [scenario checklist and trace links](scenarios.json) and [entry evidence](investigation.md). 3450 distinct opcode starts across measured windows. No pending incoming leads. Remaining physical half-open gaps [0x6810,0x7B97) and [0xCB4B,0xCB4C). Test relocated engine under alternate high slots and isolated A8 before bank 3 $8B3C in redirect. Commentary should review full pass-001 source first. Internal state at state.json and current export at ../maps/current.json.

## Round 1 — commentary in progress

Input pass-001 verified. No formal lead IDs produced. Both gaps reserved for redirect.

## Round 1 commentary complete for pass-001

[Scope and handoff](../commentary/progress.md) cover all 921 scaffold entries, including notes on the unknown engine copy candidate and isolated byte. [Verification](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. No classified-source backlog identified. [Redirect questions](../commentary/uncertainties.md) remain at [0x6810,0x7B97) and [0xCB4B,0xCB4C). Structural counts unchanged. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. No new findings. Final editorial audit pending.

## Round 1 — redirect in progress

Input pass-001 and verified commentary. No prior lead IDs.

## Round 1 redirect handoff · pass-001

No incoming IDs. [r1-pair](redirect/r1-pair/handoff.md) tested independent upper-pair instruction and table boundaries and score-wrapper alternatives. [Leads](leads.json) added R1-ENGINE ready (4718 code + 281 data proposed Static) and R1-SEPARATOR blocked (one byte). 0 accepted in redirect. Unchanged 98.09% (257160 / 262160, 5000 unknown). Checkpoint and commentary verification retained. No new toolkit issues, NES-01 unchanged. Next is disassembly review.

## Round 2 — disassembly in progress

Input pass-001, R1-ENGINE ready for independent assessment. R1-SEPARATOR unresolved.

## Round 2 disassembly checkpoint pass-002


ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Bank | Code | Data incl. Image | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 8192 | 0 | 28
PRG 3 | 4718 | 3474 | 8192 | 0 | 0
PRG 4 | 2334 | 5858 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 8192 | 0 | 0
PRG 6 | 5130 | 3061 | 8191 | 1 | 175
PRG 7 | 36 | 8156 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 8192 | 0 | 0
Whole file | 29376 | 232783 | 262159 | 1 | 7228

946 annotated regions with evidence, 187 labels. Observed counts include operands and artificial runs. Separate full source commentary review pending.

Incomplete. The percentage rounds up. [Checkpoint pass-002](pass-002-verification.json) passed map validation and byte-identical verification. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) share SHA-256 cbc9ca2e920e412cf63525f88441e165e7e17aec15467af4ea6f06ffb73a1ff4. Pass-001 annotations retained unchanged. [Toolkit report](toolkit-issues.md) retains one nonblocking missing feature NES-01. No new findings.

[R1-ENGINE](leads.json) verified Static for file [0x6810,0x7B97), +4718 code, +281 data. [Independent decode](r2/verify.py), [results](r2/result.txt), [annotation decisions](r2/accept.py), [entry contracts](redirect/r1-pair/handoff.md). No added execution claims. Reused [scenarios](scenarios.json), all six sports and artificial Total through congratulations and medal, 3450 distinct instruction starts. Two-player and lower awards share handlers. No separate boss or credits path known. These scenarios give no route to the alternate upper PRG pair or distinct use for the isolated byte. No new gameplay run or patches.

R1-SEPARATOR remains blocked at file [0xCB4B,0xCB4C), PRG 6, CPU $8B3B under [6,7,14,15]. See [rejection review](redirect/r1-pair/handoff.md). Commentary should refresh from [pass-002 source](../generated/pass-002/game.asm), especially AltReset through AltPitchBytes. Keep previous commentary and check marker continuity at the former gap. Final review pending.

## Round 2 — commentary in progress

Input pass-002, accepted R1-ENGINE. Carry forward pass-001 commentary and R1-SEPARATOR uncertainty.

## Round 2 commentary complete for pass-002

[Handoff](../commentary/progress.md) covers all 947 entries including R1-ENGINE in its alternate upper view. [Verification](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. [Prior commentary](round-1/commentary/progress.md) preserved. No map changes or new runs. R1-SEPARATOR at [0xCB4B,0xCB4C) remains the only [structural uncertainty](../commentary/uncertainties.md). [NES-01](toolkit-issues.md) unchanged, no new findings. Final editorial acceptance pending.

## Round 2 — redirect in progress

Pass-002 commentary verified. Review R1-SEPARATOR with adjacent redundant load as local counterexample to a dead-write exclusion.

## Round 2 redirect • pass-002 incomplete

[R1-SEPARATOR review](redirect/r2-prefix/handoff.md) and [results](redirect/r2-prefix/report.txt) verify the sole residual [0xCB4B,0xCB4C). Two discarded immediate loads after RTS have direct branches. No score template establishes an analogous prefix or standalone data role. [Leads](leads.json) updated, none ready. Proposed 0, accepted 0 in redirect. Unchanged verified map and commentary, no new gameplay. NES-01 remains nonblocking. Coordinator review pending.

## Round 2 terminal handoff — incomplete ROM classification

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The rounded percentage masks a single gap. Sorted internal regions confirm 29,376 code bytes (7,228 observed including operands), 101,711 data and 131,072 image bytes. R1-ENGINE accepted. No ready [leads](leads.json) after redirect-002.

Coordinator review of R1-SEPARATOR verified the [initial target search](redirect/r1-pair/report.txt), [revised primary results](redirect/r2-prefix/report.txt), raw bytes and [score routines](../commentary/source/game.asm#L7226). At physical 0xCB4B in PRG 6 ($8B3B in [6,7,14,15]) the sequence is RTS, A8, LDA Player, ASL, TAY. The call at 0xC879 enters at the LDA. A8 could be an orphan TAY, even though Y and flags are replaced. The discarded load at 0xCB40 lies on a straight-line path and the two discarded loads at 0xCF72 and 0xD514 receive branches. They show redundancy is possible but give no evidence for this boundary. Standings and qualification preserve Y after loading the player for column lookup. Solo uses a fixed column and skips that transfer. None supplies a prefix before loading Player. An isolated literal also fits, with no run, repeated separator or supported indexed access to distinguish it. A forced entry would only demonstrate convergence. I accept the [rejection review](redirect/r2-prefix/handoff.md). No credible discriminating next test remains. Reopen with an independent transfer, matching prefix contract or evidence of a data read.

[Pass-002](pass-002-verification.json) matches the frozen commentary baseline and current internal and portable maps. Fresh store and map validation passed. [Editorial audit](../commentary/editorial-audit.md), [byte-identical audit result](../commentary/audit.json), [reading copy](../commentary/reading-after.asm) and [commentary handoff](../commentary/progress.md) are current. [Scenarios](scenarios.json) include all six events and artificial Total ending. [NES-01](toolkit-issues.md) remains one nonblocking controller documentation and validation gap. No archive or publication performed.

## Round 3 disassembly • pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's one-byte exception. Of the 262,160 classified bytes, 262,159 retain structural evidence and one is a manual decision. [Preflight and annotation](r3/apply.py) verified the pass-002 hash, matching state and export, and exact physical complement `[[52043,1]]` (decimal offset and length), within the ten-byte limit. The new region 947 alone covers [0xCB4B,0xCB4C), PRG 6, CPU $8B3B under [6,7,14,15]. The user authorized generic Data of unknown meaning here. Manual provenance and confidence 0.0 preserve the lack of structural proof. No label or execution view was added.

[Round 2 findings](redirect/r2-prefix/handoff.md) still apply. A8 follows RTS and precedes a separately called LDA. An orphan TAY and a literal remain possible. R1-SEPARATOR stays unresolved as an evidence question. [Leads](leads.json) retain the prior decisions, including R1-ENGINE verified. No new research, gameplay, edits to emulator state or reachability claims. [Scenarios](scenarios.json) unchanged.

All 946 prior regions are unchanged. All 947 regions have evidence or a decision record. Totals include 101,712 Data and 131,072 Image bytes. Manual is a subset of Data. Observed counts include instruction operands and artificial scenarios.

Bank | Code | Data incl. Image | Manual | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:|---:
Header | 0 | 16 | 0 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 0 | 8192 | 0 | 28
PRG 3 | 4718 | 3474 | 0 | 8192 | 0 | 0
PRG 4 | 2334 | 5858 | 0 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 6 | 5130 | 3062 | 1 | 8192 | 0 | 175
PRG 7 | 36 | 8156 | 0 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 0 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 0 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 0 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 0 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 0 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 0 | 8192 | 0 | 0
Whole file | 29376 | 232784 | 1 | 262160 | 0 | 7228

[State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) match SHA-256 `d0ecd577a31a57a618e8d9d0e5cdcdda73fb3af590b8b91d2061bd388147cc7c`. Internal and portable validation passed. [Verification](pass-003-verification.json) confirms a byte-identical rebuild of the unchanged input. [NES-01](toolkit-issues.md) remains nonblocking, no new issues.

Handoff for commentary on [pass-003 source](../generated/pass-003/game.asm) should retain the uncertainty at this single byte and distinguish the manual decision from evidence. Prior editorial verification covers pass-002.

## Round 3 commentary complete for pass-003

[Handoff](../commentary/progress.md) covers 947 regions and 1,557 unit records across 262,160 bytes. [ByteBeforeRoundPoints](../commentary/source/game.asm#L7257) documents the isolated manual exception without assigning a meaning. No pending source ranges or new leads. [Verification](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial acceptance pending. [NES-01](toolkit-issues.md) remains one nonblocking missing feature, no new findings.

## Round 3 redirect closure

[Pass-003 check](redirect/r3-closure/handoff.md) confirms 262,160 mapped bytes and zero gaps. R1-ENGINE remains verified. R1-SEPARATOR closed by user exception as Manual Data [52043,52044), with code versus data still ambiguous. No new experiments, proposals or [ready leads](leads.json). Final audit pending. One nonblocking missing feature (NES-01), no new toolkit issues.

## Round 3 terminal handoff under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](pass-003-verification.json) is final. Independent comparison against pass-002 confirms 262,159 evidence-backed bytes and exactly one user-authorized Manual Data byte at decimal [[52043,1]]. R1-SEPARATOR remains ambiguous between an orphan TAY and an isolated literal. The [prior rejection review](redirect/r2-prefix/handoff.md) still holds. [Redirect closure](redirect/r3-closure/handoff.md) leaves no ready [leads](leads.json). No new execution is claimed.

Both map validations passed. The [editorial review](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json) and archive editorial status passed with 947 of 947 regions and 1,557 of 1,557 unit records reviewed. [Commented source verification](../commentary/verification.json) was byte-identical. The [reading copy](../commentary/reading-after.asm) matches current source. [Archive options](../archive-options.json) retain the exception, game information and handoffs. All Markdown accounted for. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. No archive, cleanup or publication performed.
