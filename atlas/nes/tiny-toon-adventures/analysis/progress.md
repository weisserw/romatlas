# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress
Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Physical bytes from internal state, disjoint union verified. 60941 code, 201218 non-code including header, text, padding and CHR. 7159 distinct traced starts (15491 instruction bytes, including artificial runs). Structural annotations Static, confidence .98, reachability kept separately. Rounded percentage masks one unknown.

|Storage|Classified|Unknown|
|---|---:|---:|
|Header|16|0|
|PRG 0|8192|0|
|PRG 1|8192|0|
|PRG 2|8192|0|
|PRG 3|8192|0|
|PRG 4|8192|0|
|PRG 5|8191|1|
|PRG 6|8192|0|
|PRG 7|8192|0|
|PRG 8|8192|0|
|PRG 9|8192|0|
|PRG 10|8192|0|
|PRG 11|8192|0|
|PRG 12|8192|0|
|PRG 13|8192|0|
|PRG 14|8192|0|
|PRG 15|8192|0|
|CHR 0|8192|0|
|CHR 1|8192|0|
|CHR 2|8192|0|
|CHR 3|8192|0|
|CHR 4|8192|0|
|CHR 5|8192|0|
|CHR 6|8192|0|
|CHR 7|8192|0|
|CHR 8|8192|0|
|CHR 9|8192|0|
|CHR 10|8192|0|
|CHR 11|8192|0|
|CHR 12|8192|0|
|CHR 13|8192|0|
|CHR 14|8192|0|
|CHR 15|8192|0|

Verified [baseline](baseline-verification.json) once, then map.validate, map.save state.json and map.export ../maps/current.json. [pass-001](pass-001-verification.json) validates and rebuilds byte-identically. Map 3fc83ca43a8a141dbc71654116fe81217ef0a0781f3b2b8a055a8c4b8dc0cbd7. SHA-256 of input unchanged. No input leads. [Scenarios](scenarios.json) include stage select, later stages, bosses and credits. [Evidence](p1/evidence.md) covers switches, consumers, execution contexts, artificial routes and the remaining physical $0B847 question. Hand off for commentary and redirect. No editorial or natural-completion claim. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 1 · Commentary in progress
Input pass-001, one unresolved byte at physical $0B847. Coordinator checked the internal complement and map digest. No redirect leads consumed.

## Round 1 · Commentary handoff

Pass-001 current source reviewed throughout. [Examples and scope](../commentary/progress.md), [byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md). The single unknown at physical $0B847 remains open for redirect. No prior lead IDs consumed or new IDs assigned. No toolkit issues found. Editorial audit pending.

## Round 1 · Redirect in progress
Coordinator inspected credit row masking, score conversion, swimmer motion, NMI and layout in the reading copy. Repaired notes explain intermediate arithmetic, control and queue effects. Verified source digest against commentary verification. Input pass-001, no prior leads. Investigate physical $0B847.

Redirect 1 · pass-001. [Plan](redirect/r1-b837/plan.md) for the lone $0B847 boundary combines address and access contracts with a comparison against sibling boundaries. No classification changes.

Redirect 1 structural checks complete. The [review](redirect/r1-b837/review.md) includes the exact internal complement and primary-linked comparisons. [Three lead outcomes](leads.json), none ready. No changes to pass-001 state, source or map. Final screen test in progress after restoring the recorded end snapshot and bypassing the body of the credit roll via its cursor.

## Redirect 1 · pass-001 · incomplete

[Scenarios](scenarios.json) r1-tail and r1-terminal. The cursor shortcut reached ending step $0F before a long traced wait timed out. A fresh run initialized the final background and shortened its timer, yielding [THE END](redirect/r1-b837/terminal.png) and [artificial fetches](redirect/r1-b837/terminal.log) in pair 0. Selected starts only, checkpoint coverage figures unchanged. No natural clear or reset claim. No further supported avenue for $0B847. Zero proposed or accepted bytes, 262159/262160 classified. [Rejection review](redirect/r1-b837/review.md) for coordinator. Input and map digests match pass-001, no toolkit issues found ([report](toolkit-issues.md)).

The selected terminal log adds 19 starts / 45 physical instruction bytes absent from p1/flow.json's observed field. Combined documented minimum 7178 starts / 15536 instruction bytes. Other starts were not retained. This is separate from pass-001.

## Round 1 · Coordinator rejection review and final acceptance input

The unchanged pass-001 map matches the frozen commentary input and the internal store byte for byte. Both store and portable map validated with the configured release binary. I reproduced [boundary results](redirect/r1-b837/check.txt) with check.py and checked the [review](redirect/r1-b837/review.md) against the named routines in the reading copy.

- R1-fields. RandomizeSide masks to one bit. PositionCycleStep1CountDownStep shows phase two, and PositionCycleStep2CountDownStep branches away on reaching three. The highest pair begins at offset ten. A thirteenth byte has neither a parallel field nor a matching partner before DispatchArenaOrb.
- R1-entry. The nearby conditional branch ends at physical $0B83A. DispatchInline reads consecutive target bytes after its call even across Y wrap. The fixed wrapper after selecting the scene banks calls $B838, and the PRG scan distinguishes that operand from absent $B837 and $B836. No identified split or stack path supplies the missing target.
- R1-layout. Other returns adjacent to data have independent entry support. Neither the alignment distribution nor sibling suffixes imply a return or padding here. Absence of an edge alone does not reject static code. Equally, this isolated $60 has no independent non-code pattern.

These checks leave an unreferenced return and non-code residue materially plausible. No narrower interval exists and no supported revised method emerged. All three leads rejected for this checkpoint, none ready. A further forced execution would assume the disputed entry. Accept redirect exhaustion, with the archival editorial gate pending. The [final-screen capture](redirect/r1-b837/terminal.png) confirms the artificial terminal visit.

## Terminal handoff · Round 1 · justified incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounded figure only. PRG bank 5 physical [$0B847,$0B848) remains unresolved. [Pass-001](pass-001-verification.json) is the final checkpoint. Code 60,941 bytes, non-code 201,218 bytes and one unknown. The [redirect review](redirect/r1-b837/review.md) and coordinator checks above support stopping. [Leads](leads.json) R1-entry, R1-fields and R1-layout yielded no ready proposals. Resume if a supported alternative transfer or independent layout evidence discriminates the singleton. No blocked phase.

[Final editorial review](../commentary/editorial-audit.md) repaired table ownership and clarified variant bounds. [Audit](../commentary/audit.json) accepted 741 regions and 2,447 units. [Fresh source verification](../commentary/verification.json) matched the input byte for byte. Coordinator checked the corrected alternate-frame path, source digest, [reading copy](../commentary/reading-after.asm), frozen state and map against pass-001. [Uncertain meanings](../commentary/uncertainties.md) remain explicit. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) preserve the additional evidence ledger, redirect plan and rejection review. All 13 Markdown files accounted for under the toolkit contract. No disposable Markdown identified. Game profile passed the NES profile check. No archive, cleanup or publication performed. Handoff disk check showed 19 GiB available and 33 MiB in scratch.

## Round 2 · Disassembly handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, the internal store matched [pass-001](../maps/pass-001.json) and current.json. Its full physical complement was exactly `[[47175,1]]` (decimal offset and length), PRG 5 [$0B847,$0B848), CPU $B837 under [4,5,14,15]. The user waived further research and structural proof for this byte alone and authorized generic Data with unknown meaning. The [prior review](redirect/r1-b837/review.md) left a possible return and non-code residue unresolved. [Leads](leads.json) R1-entry, R1-fields and R1-layout remain rejected. No new experiments, lead attempts or execution claims. Prior documented minimum remains 7,178 starts and 15,536 instruction bytes, including artificial scenarios.

Loaded pass-001 via map.load and validated before and after map.annotate. Only region 741 was added, unlabeled Manual Data with confidence 0.5 to reflect ambiguity. All 740 earlier regions retained unchanged. All 741 regions have evidence notes. Classification is complete under this explicit exception, with 60,941 code and 201,219 non-code bytes.

|Storage|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|7133|1059|0|
|PRG 1|4093|4099|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|291|7901|0|
|PRG 5|6276|1916|0|
|PRG 6|731|7461|0|
|PRG 7|2191|6001|0|
|PRG 8|7255|937|0|
|PRG 9|7331|861|0|
|PRG 10|6596|1596|0|
|PRG 11|6012|2180|0|
|PRG 12|3289|4903|0|
|PRG 13|0|8192|0|
|PRG 14|3637|4555|0|
|PRG 15|6106|2086|0|
|CHR 0–15 each|0|8192|0|

map.save and map.export produced identical [state](state.json), [current map](../maps/current.json) and [checkpoint map](../maps/pass-002.json) with SHA-256 `4e8ec230d8cec543507e9263d64d93b804b573777b8a80917ca03788e8dd51b2`. [Pass-002 verification](pass-002-verification.json) validated the map and rebuilt byte-identically. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Handoff to coordinator for current-source commentary and editorial checks. Pass-001 reviews remain historical.

## Round 2 · Commentary handoff · pass-002 unchanged

[Current review](../commentary/progress.md) covers 741 regions and 2,447 units. [Verification](../commentary/verification.json) passed. Preserved the [prior phase](round-1/commentary/progress.md). Coordinator checked the manual boundary, credit attribute mask, scattered effect and inline dispatch in the refreshed reading copy. No open readability gaps or new leads. Proceed to redirect closure only under the user’s exception.

## Round 2 · Redirect closure · pass-002

[Redirect-002](leads.json) checked [pass-002](../maps/pass-002.json) after the [commentary handoff](../commentary/progress.md). All 262,160 bytes classified under the one-byte Manual Data exception. No unknown ranges, ready leads or redirect proposals. Prior rejections stand. Proceed to final editorial audit.

## Round 2 · Terminal handoff · pass-002 accepted under exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence accounts for 262,159 bytes. The user authorized generic Manual Data solely for decimal [47175,1] (offset, length). The $60 remains ambiguous between an unreferenced RTS and non-code residue. [Conclusions](investigation.md) preserve that distinction. The prior rejection review stands. [Redirect-002](leads.json) closed with no ready leads.

Both validators passed. [Checkpoint](pass-002-verification.json), [current map](../maps/current.json), internal state and both frozen inputs agree. The [strict audit](../commentary/audit.json) passed for 741 regions and 2,447 units after [final review](../commentary/editorial-audit.md). The [fresh verification](../commentary/verification.json) matched the original byte for byte. Coordinator verified the ROM, map and source digests and refreshed [reading copy](../commentary/reading-after.asm). No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) account for all 19 Markdown files under scripts/archive.py. Six additional documents retain evidence and prior handoffs. Only three identical historical instruction copies are marked for omission. The NES profile matches the [gameplay sources](gameplay.md) and passed the profile check. Disk at handoff had 19 GiB available and 33 MiB in scratch. No archive, cleanup or publication performed.
