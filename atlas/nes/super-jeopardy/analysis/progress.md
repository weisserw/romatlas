# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 – disassembly active
Input is initialized workspace, no checkpoint or prior leads. Baseline pending.

## Round 1 • pass-001 disassembly handoff • incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

The exact ratio rounds up. 20,586 code and 241,565 non-code bytes (168,219 Data, 40,189 Padding, 32,768 Image, 389 Text). All 143 static regions have evidence. 113 have labels. Commentary and editorial review remain pending.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4376|1|
|PRG 14|8088|96|8|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

[Scenarios](scenarios.json) reached Super Jeopardy! solo setup, semi-final player count and an ordinary Proverbs clue and response. RAM branches exercised Double, Final wager, no-points cancellation, winner code, championship award and restart. Double selector redraw was partial. [Coverage](d1/coverage.json) counts 3,734 natural ROM opcode starts spanning 7,634 bytes, plus 888 artificial-only starts spanning 1,853 bytes. Union 4,622 starts and 9,487 bytes. No incoming lead IDs. [Investigation](investigation.md) describes the static graph, data consumers and exact six residuals, physical $1B4B4, $1C100–103, $1C386, $1C3A6, $1C3C8 and $1CD3F. Investigate return stubs and consistent separator conventions in redirect after commentary.

Verified [baseline](baseline-verification.json), map.validate, map.save to [internal state](state.json), map.export to [portable map](../maps/current.json), stock validation and [pass-001 verification](pass-001-verification.json) of [source](../generated/pass-001/game.asm). Whole-file byte identity, input SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. Checkpoint map SHA-256 d884dd1f585ef78713fbed76ac80871928ad8bb88e1c94e8bac423f83fa076de. [Toolkit issue NES-001](toolkit-issues.md) concerns silently ignored singular button fields, worked around with complete button arrays. No toolkit changes.

## Round 1 – commentary active
Input pass-001. No lead IDs.

## Round 1 • commentary handoff

Input and structural checkpoint pass-001 unchanged. [Commentary checkpoint and checked examples](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [uncertainties](../commentary/uncertainties.md), [fresh verification](../commentary/verification.json). All 149 current regions reviewed, 789 units, no pending classified readability work. Reading lines 7607, 9329, 10517 and 12438 cover board completion, tournament code arithmetic, signed score updates and prefix decoding. All 420 directory streams and 35 selectable Final triples checked statically. No new runtime scenarios. Byte-identical SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. No new toolkit issues beyond [NES-001](toolkit-issues.md). No lead IDs consumed or produced. Next phase can compare the three editor tail jumps with the two distinct $60 cases and examine the possible delay return separately. All nine unknown bytes still unresolved. Final editorial audit pending.

Coordinator reading review accepted for pass-001. Followed the timer and computer/human split in ResponseKeyboard, six masks and stack escape in CheckBoardComplete, both carry-dependent name passes in GenerateWinnerCode and the refill, prefix search, reverse expansion and shift controls in DecodeCharacter and FindPrefix. Stage explanations match the local instructions and expose the branch effects.

## Round 1 – redirect active
Input pass-001 with verified commentary. No outstanding lead IDs. Six residual intervals.

## Round 1 • redirect handoff • r1-returns

Input [pass-001](pass-001-verification.json) and verified commentary unchanged. Rechecked input and map hashes against the checkpoint and matched current map to pass-001. 262151 of 262160 classified, 9 unknown in six intervals. No annotations accepted here. [Exact residuals and evidence](redirect/r1-returns/review.md), [audit](redirect/r1-returns/audit.txt), [ready recipes](leads.json). No incoming IDs. Two added for independent disassembly review, seven proposed Static Code bytes in MMC1 [12,13,14,15].

* R1-editor (high) covers $1C386, $1C3A6 and $1C3C8. Three identical slot-change tails plus independent branch-entered controls suggest redundant returns despite bypass.
* R1-delay (medium) covers $1C100–103. Palette bounds, nearby NOP timing and the reset destination support a short delay-return candidate. Slack remains a competing interpretation for both leads.
* $1B4B4 and $1CD3F stay unresolved. Neither has the repeated handler contract or an identified entry. The latter could also align the next routine. The saved operand, dispatch and return-address checks found no path. Forcing entry would give the same result for a spare instruction and a separator.

[Scenario](scenarios.json) and [branch log](redirect/r1-returns/branch.log) document the artificial memorial and timer-driven restart after interrupted capture. No ordinary unlock inferred. No other promising untested route into these gaps emerged. Prior execution coverage remains scoped to pass-001. No new toolkit issue. Next phase should review both proposals together. Final editorial audit pending.

## Round 2 – disassembly active
Input pass-001, R1-editor and R1-delay from r1-returns.

## Round 2 • pass-002 disassembly handoff • incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded up. 20,593 code and 241,565 non-code bytes. 147 Static regions with evidence, 117 labeled. [Independent checks](d2/check.py) preserved every prior region and checked physical boundaries and instruction patterns against the [redirect comparison](redirect/r1-returns/audit.txt). [Per-bank audit](d2/result.txt) uses the saved internal map.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4376|1|
|PRG 14|8095|96|1|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

[Both incoming leads](leads.json) verified in MMC1 [12,13,14,15] as structural code only. No entry established. No retry warranted absent conflicting evidence.

* R1-editor adds $1C386, $1C3A6 and $1C3C8. Three handlers of different lengths share the same ten-byte ending, including a redundant RTS after the jump to PublishColor. All four direct edits omit the RTS. Branches $F4B9 and $F53D independently confirm RTS after JSR/JMP in two loops. Those loops have exits, while the slot changes bypass this byte. The correlation with slot changes across separate entry boundaries favors a copied return over separators.
* R1-delay adds $1C100–103 with lower confidence. $C0D0 plus the 32-byte palette and the $C08D jump to $C0F4 fix both ends. The only other consecutive PRG NOPs are in the adjacent video setup at $C10A. The return after three NOPs closes a six-cycle wait with a normal subroutine stack. Slack would break alignment, diverge from FF fill and end in an explicit return. A patched or spare stub remains possible. No specific timing purpose inferred.
* Still unknown in that view are PRG 13 physical $1B4B4 ($B4A4) and PRG 14 $1CD3F ($CD2F). Both $60. The former follows a judge tail jump without the editor template, the latter follows an already complete RTS and could align $CD30. Prior [entry and comparison checks](redirect/r1-returns/review.md) leave spare code versus separator unresolved. Revisit in redirect if a separate matching handler or computed entry distinguishes them. Forcing execution cannot make that distinction.

[Scenarios](scenarios.json) reviewed through championship, restart and memorial. No remaining distinct progression target identified. No new runtime samples. [Pass-001 coverage](d1/coverage.json) remains 7,634 natural bytes plus 1,853 artificial-only, excluding redirect. Internal validation, [save](state.json), [export](../maps/current.json), stock validation and [byte-identical verification](pass-002-verification.json) passed. [Checkpoint map](../maps/pass-002.json) SHA-256 63d0a80aa16a90e2b27af50d9368c9eb2c813be0872363a825bc51270fc23208. [Source](../generated/pass-002/game.asm) reproduces f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. [NES-001](toolkit-issues.md) unchanged, no new findings. Full current-source commentary and final editorial audit pending.

## Round 2 – commentary active
Input pass-002 after R1-editor and R1-delay. No pending lead IDs.

## Round 2 • pass-002 commentary handoff

Current-source readability complete across 149 regions and 802 units. [Checkpoint and examples](../commentary/progress.md) cover all 9,690 instructions and non-code material. Preserved [round 1](round-1/commentary/) before preparing. Compared generated differences, carried valid ranges and reviewed four newly classified spans. Corrected palette exclusions and score equality, expanded table notes. [Fresh verify](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred source ranges or new leads. [Unknown](../commentary/uncertainties.md) physical $1B4B4 and $1CD3F still lack a distinguishing entry or repeated template. Whole-ROM classification incomplete. Final audit pending.

Coordinator accepted the refreshed reading copy. Followed the six exclusions, wrap and tail return in PreviousColor and NextColor, the open-column exit and stack escape in CheckBoardComplete, and the count skip, prefix sums, equality and carry in CheckScoreEligibility. Prior prefix decoder and tournament code checks still apply.

## Round 2 – redirect active
Input pass-002 and matching commentary. R1-editor and R1-delay verified. No pending IDs. Two singleton gaps.

## Round 2 • redirect handoff, pass-002

[Rejection review](redirect/r2-singletons/review.md) and [comparison](redirect/r2-singletons/results.txt) distinguish calculated defaults from redundant editor returns. No new or updated leads. Zero proposed and zero accepted. Exact residuals $1B4B4 ($B4A4) and $1CD3F ($CD2F) still ambiguous between code and non-code. No remaining distinct gameplay target or discriminating test identified. Classification incomplete at 262158/262160. Map, rebuild and current-source commentary unchanged. Coordinator review pending.

## Round 2 • terminal incomplete • pass-002

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. 20,593 code and 241,565 non-code bytes. Per-bank figures above stand. No change to execution coverage. This concludes the coordinator workflow with incomplete structural classification.

Coordinator checked the [rejection review](redirect/r2-singletons/review.md), reproduced the [comparison](redirect/r2-singletons/results.txt) and inspected the [original transfer audit](redirect/r1-returns/audit.txt) and [reading copy](../commentary/reading-after.asm). In MMC1 [12,13,14,15] both unknowns are isolated $60 bytes.

* PRG 13 physical $1B4B4 ($B4A4). DispatchButton counts enabled misses and SkipDispatchEntries moves the return three bytes per slot. Six misses reach KeyboardIdle at $B473. The 67-byte distance from $B461 to $B4A4 is off that stride. TestBackspace starts one byte later. The ordinary judge returns to the outer caller or pulls the frame for a tie. The other submit keys lack the extra byte and no repeated editor-style suffix supports a redundant return here.
* PRG 14 physical $1CD3F ($CD2F). Both comparisons and conversion finish at CaseDone $CD2E. The other adjacent return pairs include separately selected SetupIdle and EmptyFinalSlot. This byte could precede an aligned SetLockouts as slack or be a spare return. Neither the local NOP sequence supporting WaitSixCycles nor a non-code run is present.

These checks constrain specific entries. They do not require execution to establish structure. The isolated bytes lack a distinguishing static contract or pattern. Forced entry would also return for a separator. No useful revised inference or grounded experiment remains. Reopen if a distinct entry or matching enclosing pattern emerges. [Scenarios](scenarios.json) cover late play through awards and restart, plus artificial memorial. No continuous championship run claimed. [Leads](leads.json) R1-editor and R1-delay verified, none ready. [NES-001](toolkit-issues.md) is a confirmed input mismatch with a working array workaround, no blocker.

[Internal state](state.json) and [portable map](../maps/current.json) validated again. [Checkpoint](pass-002-verification.json) and generated source reverified byte-identical. [Editorial acceptance](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed with 149 regions and 802 units. Input SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. [Archive options](../archive-options.json) preserve both redirect reviews, plans and prior handoff notes. Duplicate prior instructions omitted from selection only. No archive, publication or cleanup performed.

## Round 3 • pass-003 disassembly handoff • complete under the two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, checked the [previous internal state](round-2/state.json) against [pass-002](../maps/pass-002.json) and the previous export byte for byte. Independently subtracting the classified intervals from the entire physical file, including the header, gave exactly `[[111796,1],[118079,1]]` (offset, length in decimal). Two bytes total, within the ten-byte limit. The user explicitly waived structural proof only for these two singletons. Both are now unlabeled generic Data via map.annotate with Manual provenance and confidence 0.5. Their meaning remains unknown.

In MMC1 [12,13,14,15] the [prior comparison](redirect/r2-singletons/review.md) leaves a spare RTS and a separator plausible for each isolated $60. No execution or reachability inferred.

* ID 148, PRG 13, $1B4B4 ($B4A4) follows the judge tail jump, beyond the keyboard dispatch default and off its stride.
* ID 149, PRG 14, $1CD3F ($CD2F) follows the converter exit at $CD2E, immediately before aligned SetLockouts at $CD30.

All 147 Static regions preserved unchanged. All 149 regions have evidence or authorization notes, 117 labeled. 20,593 code and 241,567 non-code bytes. [Leads](leads.json) unchanged, none incoming. No new gameplay or redirect work. [Execution sample](d1/coverage.json) remains 7,634 natural and 1,853 artificial-only bytes excluding redirect.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4377|0|
|PRG 14|8095|97|0|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

Validated the restored and edited map, saved [state](state.json) and exported [current map](../maps/current.json). Stock validation and fresh [pass-003 verification](pass-003-verification.json) passed. [Checkpoint map](../maps/pass-003.json) SHA-256 bdef8fff497ad732b4aa5b952f7a081ce8f489642a16c0f630912f82bccff36d. [Source](../generated/pass-003/game.asm) rebuilt byte-identically to the unchanged input. [NES-001](toolkit-issues.md) remains a confirmed controller input mismatch with an array workaround. No new issues or blockers. Current-source commentary and editorial review pending.

## Round 3 • commentary handoff and redirect closeout input

Pass-003 in and out, no lead IDs consumed or produced. [Commentary](../commentary/progress.md) covers 149 regions and 802 units including both Manual entries. [Fresh verification](../commentary/verification.json) passed. Coordinator followed the six-button default and row width arithmetic, both converter exits and lockout loop, then prefix refill, binary search, carry and reverse expansion in the [reading copy](../commentary/reading-after.asm). The local comments distinguish both ambiguous bytes from neighboring code. No further readability gaps identified. [Editorial review](../commentary/editorial-audit.md) ready for strict audit. Redirect limited to closing the ledger under the user exception.

## Round 3 • redirect closeout

[Pass-003](../maps/pass-003.json) matches [current](../maps/current.json) byte for byte. Unknown complement `[]`. Disassembly accepted two user-authorized Manual Data bytes, offsets 111796 and 118079. The [prior review](redirect/r2-singletons/review.md) still applies. Both roles remain ambiguous and no reachability claim follows. [Ledger](leads.json) records R1-editor and R1-delay as verified, zero ready leads and no added or updated IDs. Redirect proposed and accepted zero bytes. No further research under the user instruction. Ready for coordinator strict audit.

## Round 3 • pass-003 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,158 evidence-backed bytes plus two Manual Data bytes. The user waived proof for exactly `[[111796,1],[118079,1]]`. Spare returns versus separator or alignment bytes remain unresolved. [Conclusions](investigation.md) and [archive options](../archive-options.json) retain the distinction. No new execution evidence. No pending [leads](leads.json). [NES-001](toolkit-issues.md) remains the one confirmed controller API mismatch with a working array workaround.

Validated state and portable map again. Both match the [checkpoint](pass-003-verification.json) and frozen commentary inputs exactly. The generated image matches the original byte for byte. [Strict editorial audit](../commentary/audit.json) passed for all 149 regions and 802 units. Their physical union covers 262,160 bytes. Fresh [commentary verification](../commentary/verification.json) matched the input SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. [Reading copy](../commentary/reading-after.asm) refreshed. No deferred review.

Checked scripts/archive.py selection rules against all 25 analysis and commentary Markdown paths. Nine additional records selected, six duplicate instruction files omitted from selection. [GameFAQs](https://gamefaqs.gamespot.com/nes/587664-super-jeopardy/data) and [NesCartDB](https://nescartdb-mirror.netlify.app/profiles/579/super-jeopardy) corroborate the US release year and player count in the retained game profile. No archive, publication, toolkit edit or cleanup performed.
