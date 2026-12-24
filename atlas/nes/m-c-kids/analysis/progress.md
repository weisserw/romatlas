# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly in progress

Input was the initialized empty state, with no leads. The raw baseline rebuilt identically (also checked with cmp). Classification and gameplay evidence are pending.

## Disassembly pass 001 — incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Header and all CHR included. 38,508 bytes of code and 223,643 other classified bytes. 1,233 regions all have evidence. 5,519 observed ROM instruction starts spanning 12,205 bytes, of which 10,135 bytes are supported by normal input and 2,070 additional bytes by edited-state samples. 16,995 instruction starts overall. Static closure carries no reachability claim. No commentary audit yet.

|Storage|Code|Other classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|0|8192|0|0|
|PRG 1|0|8192|0|0|
|PRG 2|244|7948|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|0|8192|0|0|
|PRG 5|1323|6869|0|120|
|PRG 6|0|8192|0|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|2382|5809|1|1527|
|PRG 11|8131|60|1|2158|
|PRG 12|4309|3883|0|1281|
|PRG 13|7382|803|7|583|
|PRG 14|6887|1305|0|2577|
|PRG 15|7850|342|0|3959|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|CHR 4|0|8192|0|0|
|CHR 5|0|8192|0|0|
|CHR 6|0|8192|0|0|
|CHR 7|0|8192|0|0|
|CHR 8|0|8192|0|0|
|CHR 9|0|8192|0|0|
|CHR 10|0|8192|0|0|
|CHR 11|0|8192|0|0|
|CHR 12|0|8192|0|0|
|CHR 13|0|8192|0|0|
|CHR 14|0|8192|0|0|
|CHR 15|0|8192|0|0|

[Baseline](baseline-verification.json) verified once. [First checkpoint](pass-001-verification.json) and [reviewed checkpoint](pass-001-reviewed-verification.json) both validated and rebuilt byte identically. The latter includes data-reference evidence and corrects the description at $1A1D1. Current [state](state.json), [map](../maps/current.json), [frozen map](../maps/pass-001-reviewed.json), [source](../generated/pass-001-reviewed/game.asm). Verified SHA256 1b82b268b713672fcd022cbb41fd64154cdf17ac5e38bb6951ccbeb9d0755d94, map c0c833117fd8fc0b0baaa25f380caec209ed4ca2802e73cc35864cfd1f677e83. [Toolkit report](toolkit-issues.md), no toolkit issues found.

No incoming lead IDs. [Scenarios](scenarios.json) and [gameplay](gameplay.md) document normal startup, clubhouse, map, The Garden, pause and restart, plus RAM-driven visits through every other world, Magic Cave, ending and credits. Later samples brought diminishing new execution and no new structural ranges after handler closure. Boss victory remains unverified. No need to force isolated returns for coverage. All remaining gaps are single $60 bytes at $15D4D, $171BA, $1A040, $1A086, $1A094, $1A0D6, $1A0D7, $1A15A, $1A346. Review no-op handler slots versus boundary padding, especially the scene initialization sequence and neighboring accepted stubs. See [investigation](investigation.md).

## Round 1 commentary in progress

Input pass-001-reviewed, 262151 classified, nine unresolved bytes. No lead IDs consumed or issued. Coordinator checked the internal complement and reported the rounded percentage.

## Round 1 commentary handoff

Input and output structural checkpoint remain pass-001-reviewed, map and state c0c833117fd8fc0b0baaa25f380caec209ed4ca2802e73cc35864cfd1f677e83. [Current source review](../commentary/progress.md) covers all 1,241 entries, 676 code units and 216 named data units. [Verification](../commentary/verification.json) passed byte identically and [reading copy](../commentary/reading-after.asm) was refreshed. No structural edits, lead IDs or new scenarios. Nine bytes remain unresolved across eight ranges. [Questions for redirect](../commentary/uncertainties.md) separate six scene bytes, one actor byte and the two HUD/camera cases. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 1 redirect in progress

Input pass-001-reviewed and verified commentary cc22d874. No incoming ready lead IDs. Review all eight spans under their separate calling and storage contracts.

## Round 1 redirect handoff — incomplete

Pass-001-reviewed unchanged, state and map c0c833117fd8fc0b0baaa25f380caec209ed4ca2802e73cc35864cfd1f677e83. [Rejection review and exact ledger](redirect/r01-returns/review.md), [primary results](redirect/r01-returns/results.txt), [actor comparison](redirect/r01-returns/comparisons.txt), [leads](leads.json). Added blocked scene-returns, actor-8336, hud-9d3d and camera-91aa. No ready IDs, zero bytes proposed or accepted. 38,508 code and 223,643 other classified. Nine $60 bytes remain at $15D4D, $171BA, $1A040, $1A086, $1A094, $1A0D6, $1A0D7, $1A15A and $1A346. Dispatch order, aliases, copy ends and paired join comparisons constrain adjacent bodies but cannot distinguish extra returns from boundary bytes. The $22 alias selects a complete bank 11 routine. [Spawn shortcut](redirect/r01-returns/phase.txt) reached the Magic Cave encounter and first wave, then a separate artificial late phase. Victory unverified. [Scenarios](scenarios.json) include ending and credits. No new build or map edit. Prior [verification](pass-001-reviewed-verification.json) and [commentary](../commentary/verification.json) stand. Coordinator review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 1 final coordinator handoff — terminal incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

The percentage rounds up. Final checkpoint [pass-001-reviewed](pass-001-reviewed-verification.json) is unchanged. The bank table above stands. Both configured store and map validators passed. The [editorial review](../commentary/editorial-audit.md), [fresh byte-identical audit](../commentary/audit.json) and [reading copy](../commentary/reading-after.asm) cover the current source. The [lead ledger](leads.json) has four unresolved hypotheses and no ready work. No toolkit issues found in the [report](toolkit-issues.md).

I checked the [rejection review](redirect/r01-returns/review.md) against its [directory rows, copy bytes and exits](redirect/r01-returns/results.txt), [aliases](redirect/r01-returns/aliases.txt), [actor rows](redirect/r01-returns/actor.txt), [properties and overrides](redirect/r01-returns/comparisons.txt) and corresponding source. The six four-byte preset copies end without reading a fifth byte. Their successors vary. Neither the extra byte between consecutive scene selections $29 and $2A nor the two after $80C2 have a predictable slot count. A pair of adjacent $60s in this cluster cannot by itself distinguish fill from empty callbacks. Only one of the paired parameter tails has an extra byte. The apparent actor $22 slot is resolved by bank 11, where the body and other fields agree. Neighboring $23 and $24 form a distinct pair. Other bank overrides do not predict shadow entries. The HUD branches already meet at $9D3C and both directions of camera movement have complete exits. In contrast the accepted $9811 join has two independently encoded transfers. No extra exit, separator convention or overlapping consumer discriminates these alternatives. This leaves the eight ranges listed in the preceding handoff genuinely ambiguous even allowing uncalled static code and unlabeled data.

The [encounter sample](redirect/r01-returns/phase.txt) adds 230 bytes of execution evidence beyond the 12,205 recorded by the map. Its 100 unique filtered ROM addresses all match existing graph starts. Summing instruction lengths only at starts without earlier observed context gives at least 12,435 observed code bytes across those samples. The map retains its original provenance. The RAM-assisted phase change and contact did not demonstrate pickup or boss victory. Ending and credits were separate shortcuts. Further timing trials there do not test the residual addresses. Reopen on an independent slot rule, new bank-correct reference, or a different supported boundary inference. No empty cycle is warranted.

[Archive choices](../archive-options.json) retain the redirect plan, corrections and final decision alongside standard documents. No archive or publication was performed.

## Round 1 resumed final acceptance

The structural checkpoint remains pass-001-reviewed. A fresh store validation, map validation and checkpoint rebuild passed. The 1,233 evidence-bearing regions still leave nine bytes in the eight ranges above. I checked the copy lengths, adjacent selector order, bank overrides, packed aliases and paired jumps against the [review](redirect/r01-returns/review.md). None predicts another entry or establishes non-code spacing. The original rejection decisions stand for all four IDs. No new leads consumed or produced. No structural phase needs repeating.

Final commentary reopened for the shadow OAM address suffixes missed by the automated naming check. Input source f8361271. Verification of the corrected listing is pending.

## Round 1 final handoff after editorial recheck — terminal incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

The displayed percentage rounds up. The per-bank counts and [pass-001-reviewed checkpoint](pass-001-reviewed-verification.json) stand. The [commentary worker](../commentary/progress.md) replaced 1,902 address-derived names and added five RAM aliases. The [current audit](../commentary/audit.json) and [verification](../commentary/verification.json) match source SHA256 097d56c0efc321e0d214b0a68519c18d7e34cd3ca70d90f55b0c4bb9f433ba1f. The [reading copy](../commentary/reading-after.asm) was refreshed. I checked the inventory partition and unit coverage of every code span, the HUD names, scene boundary and stage setup references. All 1,241 regions and 1,660 unit records passed review. Both the checkpoint and edited source rebuilt byte identically.

No change to the [rejection review](redirect/r01-returns/review.md) or [four unresolved leads](leads.json). The naming corrections add no evidence distinguishing the nine possible returns from padding. No leads consumed or produced on resumption. No toolkit issues found in the [report](toolkit-issues.md). The [archive options](../archive-options.json) cover both additional documents, with no disposable Markdown, and preserve the verified US game profile. No archive, cleanup or publication performed.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Resumed [pass-001-reviewed](pass-001-reviewed-verification.json). The independent physical coverage check found exactly nine missing bytes, within the ten-byte limit. The entire complement in decimal file [offset,length] pairs including the header was `[[89421,1],[94650,1],[106560,1],[106630,1],[106644,1],[106710,2],[106842,1],[107334,1]]`.

The user explicitly authorized generic Data of unknown meaning for these nine bytes alone, waiving the ordinary structural proof and further research. Added eight unlabeled map.annotate regions with Manual provenance and confidence 0.5 to express ambiguity. All nine $60 bytes could represent RTS instructions or padding. The [prior review](redirect/r01-returns/review.md) stands. No new evidence of role or reachability. The [four blocked leads](leads.json) remain unresolved, none consumed or created. No gameplay or further investigation. Execution coverage in the map stays at 12,205 bytes.

The original 1,233 regions are unchanged. The 1,241 regions now partition the file exactly, with 38,508 code and 223,652 other bytes including the nine exceptions. Header 16 classified, zero unknown. Each CHR bank 0 through 15 has 8,192 classified, zero unknown, using 8 KiB reporting units.

|PRG bank|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|244|7948|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|1323|6869|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|2382|5810|8192|0|
|11|8131|61|8192|0|
|12|4309|3883|8192|0|
|13|7382|810|8192|0|
|14|6887|1305|8192|0|
|15|7850|342|8192|0|

map.validate passed before and after the changes. map.save, map.export and [pass-002 verification](pass-002-verification.json) succeeded with a byte-identical rebuild. ROM SHA256 unchanged. State, current export and [checkpoint map](../maps/pass-002.json) share SHA256 `c2d4724f19ba18688f6a71987b944036986ddd7f5f8d846af70f0db88686e27b`. Hand off generated/pass-002 for commentary. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 2 commentary in progress

Input pass-002. The coordinator confirmed the original state hash, exact gaps and preservation of all prior region records. Commentary is reconciling the eight changed inventory entries and checking carried review credit. No leads consumed or produced.

## Round 2 commentary handoff

Input and output pass-002, frozen state and map match current. [Commentary progress](../commentary/progress.md) and [editorial review](../commentary/editorial-audit.md) cover all eight changed ranges and all prior material. The [strict audit](../commentary/audit.json) passed with 1,241 regions and 1,660 units. [Verification](../commentary/verification.json) matched the original bytes and the [reading copy](../commentary/reading-after.asm) matches source expansion. No new or consumed leads. Redirect is limited to closing the updated inventory under the user's exception.

## Round 2 redirect closure — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The current map matches [pass-002](../maps/pass-002.json). Its sorted regions cover the file without gaps or overlaps. The unknown complement is empty. Only the eight ranges listed in the disassembly handoff use the user's exception. Those nine $60 bytes remain Manual Data of unknown meaning. The [prior review](redirect/r01-returns/review.md) found no independent entry or separator rule distinguishing RTS from padding. The exception adds no evidence of structure or reachability.

All four [leads](leads.json) remain blocked. No IDs added, updated, consumed or ready. Redirect proposed and accepted zero bytes. No further research under the user's instruction. Hand off pass-002 for final review.

## Round 2 terminal coordinator handoff — complete under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence backs 262,151 bytes. The other nine are the user-authorized Manual Data ranges in the [retained conclusions](investigation.md). The four-byte copy endpoints and bank 11 actor alias in the [prior review](redirect/r01-returns/review.md) still leave possible extra returns indistinguishable from spacing. No claim of full structural proof. The [lead ledger](leads.json) is unchanged. Map execution coverage remains 12,205 bytes.

I verified the exact partition, all 1,233 unchanged records, the eight additions and both configured validators. [Pass-002](pass-002-verification.json) and the [commented source](../commentary/source/game.asm) rebuilt byte identically. The frozen baseline, checkpoint map, current map and state agree. I reran the [strict audit](../commentary/audit.json), checked the [reading copy](../commentary/reading-after.asm) against source expansion and confirmed that every unit name resolves. All 1,241 regions and 1,660 units passed, including 1,444 code units covering all 38,508 code bytes. [Editorial handoff](../commentary/progress.md). [Toolkit report](toolkit-issues.md), no toolkit issues found.

The [archive options](../archive-options.json) account for every additional Markdown document under the selection rules in scripts/archive.py. They retain the earlier rejection plan and review, prior commentary handoffs, the exception record and the verified US game profile. Only historical copies of generated worker instructions are marked for omission. All originals remain local. No archive, cleanup or publication performed.
