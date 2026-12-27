# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace. No prior checkpoint or leads.

## Round 1 · pass-001 · incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

38764 code and 223393 non-code bytes including the header. All 903 regions have evidence. 5,494 distinct ROM instruction starts covering 10,923 bytes were observed across natural and edited samples. Reachability beyond those samples remains separate. No supplied leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both validate and rebuild identically. Internal map.validate, save and export succeeded. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). One nonblocking controller API validation bug in [toolkit report](toolkit-issues.md).

|Physical 8 KiB PRG bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|0|8192|8192|0|
|12|0|8192|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|0|8192|8192|0|
|16|0|8192|8192|0|
|17|0|8192|8192|0|
|18|0|8192|8192|0|
|19|0|8192|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|7357|835|8192|0|
|25|5738|2454|8192|0|
|26|3461|4731|8192|0|
|27|0|8192|8192|0|
|28|6634|1558|8192|0|
|29|7836|356|8192|0|
|30|6765|1425|8190|2|
|31|973|7218|8191|1|

[Scenarios](scenarios.json) give frame budgets, presses, releases, screenshots and RAM edits. Natural samples progressed from demo/menu to riding and throws, with cumulative sampled ROM and RAM instruction totals in the trace summaries rising from 739 to 1,261 to 5,089 on the controlled route. Hard Way, report and victory were RAM-assisted. The Hard Way sample had 3,889 instruction starts, the terminal sample 906, with overlap. Zero detail capacity deliberately discarded instruction events, aggregate drops zero. Clear trace and replace controller set after restore. Frame steps used 100M CPU tick cap and 100s timeout, reached requested frames. No current evidence need for another lengthy ride.

Remaining physical offsets $3CBE2, $3D340, $3E385 are each a solitary $60. Fixed CPU $CBD2, $D330, $E375. No direct edges located. Redirect should compare the adjacent routine contracts, exits and any indirect or return-address references before assigning a role. See [investigation](investigation.md).

## Round 1 · commentary active

Input pass-001, 3 residual bytes. No redirect leads yet.

## Round 1 · commentary handoff

[Current-source review](../commentary/progress.md) complete across the header and 32 physical PRG banks. [Verification](../commentary/verification.json) matched 262,160 bytes. [Reading copy](../commentary/reading-after.asm) refreshed. Structural residual unchanged at three bytes. [Redirect checks](../commentary/uncertainties.md) include task and dispatcher return contracts. No classified ranges deferred. Final audit pending.

## Round 1 · redirect active

Input pass-001 and round 1 commentary. Investigate the three isolated bytes. No earlier leads.

## Round 1 · redirect r1-stack · incomplete

Input pass-001 + round 1 commentary. [Review and exact complement](redirect/r1-stack/review.md), [leads](leads.json), [routes](scenarios.json). Stack producers, aliases and independent exit comparisons leave $3CBE2, $3D340 and $3E385 ambiguous. Added three blocked records, none ready. Zero proposed or accepted bytes, still 262157 classified. New artificial Middle Road ride and throw covered known ROM starts. No map changes. [Toolkit issues](toolkit-issues.md) unchanged, NES-001 worked around using buttons arrays. Coordinator review pending.

## Round 1 · coordinator rejection review and final editorial acceptance pending

Checked [primary census](redirect/r1-stack/results.txt), [method](redirect/r1-stack/check.py), [review](redirect/r1-stack/review.md) and the pad loop, tile loop, frame hook, bank switch, task setup and resume in [source](../commentary/source/game.asm). For fixed-cbd2 and fixed-d330 the loops already exit through their preceding RTS. The neighboring fill loop has its own branch target. For fixed-e375 the tail JMP pushes no local return and SelectBank pops the saved continuation. No banked dispatch or saved-entry transformation identified these bytes. The 19 comparison stubs support an RTS hypothesis but each has a separate control-flow role. Here even the shared $60 pattern at subsystem boundaries fits both spare return code and leftover bytes. Neither a static stack contract specific to these positions nor a distinguishing data layout follows. No natural caller requirement was imposed. Accept exhaustion of all three hypotheses on present evidence. No actionable or interrupted research remains. Preserve the three lead records as conditional reopening points.

Final editorial checks found task wrapper and field aliases needing correction. Structural input remains pass-001.

## Terminal handoff · round 1 · classification incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json). Internal and portable validations passed. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [final audit](../commentary/audit.json) cover all 906 inventory entries and 1,077 reviewed unit fragments. Rebuilt image matched the entire original. The percentage rounds up. Physical $3CBE2, $3D340 and $3E385 remain unresolved after [rejection review](redirect/r1-stack/review.md). No ready [leads](leads.json). The three conditional records require distinguishing evidence to reopen. No active work interrupted. [Scenarios](scenarios.json) distinguish assisted progression from normal play. One nonblocking controller API bug [NES-001](toolkit-issues.md). [Archive options](../archive-options.json) preserve the redirect plan and review alongside the standard handoffs. No archival or publication performed.

## Round 2 · pass-002 · disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified pass-001 state and exact physical unknown complement `[[248802,1],[250688,1],[254853,1]]` before editing. User waived structural proof only for these three bytes. Applied map.annotate as generic Data with Manual provenance and zero confidence at bank 30 $3CBE2 ($CBD2), $3D340 ($D330) and bank 31 $3E385 ($E375). Each $60 remains ambiguous between an RTS and a literal per [prior review](redirect/r1-stack/review.md). Meaning and reachability unknown. [Leads](leads.json) remain conditional. No new research, gameplay or execution evidence.

All 903 prior regions unchanged. Header 16 classified, 0 unknown. Each PRG bank 0–31 has 8192 classified, 0 unknown. Internal validation passed, saved state matches [export](../maps/current.json), and [pass-002](pass-002-verification.json) validated and rebuilt byte-identically. [Toolkit issue NES-001](toolkit-issues.md) remains nonblocking. Commentary handoff pending.

## Round 2 · commentary active

Input [pass-002](pass-002-verification.json). Of 262,160 mapped bytes, 262,157 have structural support and 3 use the user exception. Code remains 38,764 bytes. Non-code totals 223,396 including the header and the three Manual entries. The round 1 bank table still applies except bank 30 now has 6,765 code and 1,427 data bytes and bank 31 has 973 code and 7,219 data bytes. Neither has unknowns. The observed sample remains unchanged. No leads consumed or produced. The exception leaves fixed-cbd2, fixed-d330 and fixed-e375 unresolved as structural hypotheses.

## Round 2 · commentary handoff and redirect closure pending

[Review](../commentary/progress.md) on pass-002 preserved 903 unchanged entries and revised three. No deferred ranges or new leads. The [verification](../commentary/verification.json) matched the original and the [reading copy](../commentary/reading-after.asm) is current. Redirect limited to confirming the handoff against the existing rejection review.

## Round 2 · redirect closed

Input [pass-002](pass-002-verification.json) and [Round 2 commentary](../commentary/progress.md). Zero map gaps. Checked the three Manual Data exceptions against [r1-stack](redirect/r1-stack/review.md) and [current source](../commentary/source/game.asm). ClearPadHistory and ClearAttributes return before their respective $60 bytes. ResumeTask jumps to SelectBank without creating a local return. No new evidence distinguishes a stub from a literal or establishes reachability.

[Leads](leads.json) fixed-cbd2, fixed-d330 and fixed-e375 remain blocked. No IDs added, updated or ready. Redirect proposed and accepted zero bytes. No actionable continuation or interrupted research. Final acceptance remains separate.

## Terminal handoff · round 2 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence covers 262,157 bytes. The user authorized generic Manual Data only for physical offset and length pairs `[[248802,1],[250688,1],[254853,1]]`. No evidence resolves the RTS versus literal ambiguity. See [retained conclusions](investigation.md) and [prior review](redirect/r1-stack/review.md). No leads carried into further work.

Both store and portable map validation passed. [Pass-002](pass-002-verification.json) and the final [commented source](../commentary/source/game.asm) rebuilt byte-identically. The [strict editorial audit](../commentary/audit.json) passed for all 906 regions and 1,077 unit fragments and refreshed the [reading copy](../commentary/reading-after.asm). Frozen map and state match current exports. The original ROM hash is unchanged. [Scenarios](scenarios.json) distinguish assisted play from natural progression. [NES-001](toolkit-issues.md) remains the only confirmed toolkit bug and does not block handoff.

[Archive options](../archive-options.json) retain the fallback, game profile, prior redirect plan and review and round 1 commentary conclusions. Only superseded copies of phase instructions are listed for omission. No archive, publication or cleanup performed.
