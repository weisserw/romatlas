# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Initialized workspace, no input checkpoint or prior leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete
ROM classification: 100.00% (196623 / 196624 bytes classified; 1 bytes unknown).

27,872 code and 168,751 data bytes. All 143 regions have structural evidence, Static. Editorial review pending. Physical 8 KiB PRG counts in code/data/unknown order

|Bank|Code|Data|Unknown|
|---|---:|---:|---:|
|0|5237|2955|0|
|1|4160|4032|0|
|2|4725|3466|1|
|3|1069|7123|0|
|4|2239|5953|0|
|5|0|8192|0|
|6|6543|1649|0|
|7|3899|4293|0|
|CHR 0–15 each|0|8192|0|
|Header|0|16|0|

No incoming leads. [Scenarios](scenarios.json) and [research](gameplay.md) cover title, first level, refuel attempt, edited levels 16 and 30, Krohn and congratulations. 1,206 natural unique physical instruction starts, 2,205 union with edited scenarios. Only traced windows count. See traces/*.json and analysis/d1.py. No aggregate loss. [NES-001](toolkit-issues.md) suspected input documentation mismatch resolved locally with buttons array.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte identical. map.validate ok. analysis/state.json exported as maps/current.json and frozen maps/pass-001.json, source generated/pass-001. Scripts d1cfg.py and d1map.py record the initial classification method, not incremental editors. Static vector discovery with [0,1,6,7] and budget 3000 checked against direct traversal. $C658 serial MMC1 selects lower pair. Fixed bank views use reset context as canonical alias. $C8CE and $CBD9 select 30 eight-byte records at physical $D07B with low window [0,1] or [2,3]. Each word resolved via analysis.pointers and inspected against JMP arrays, X-command handlers and $CEBB dispatch. $C188, $CACC, $CEB2 and $CEAA establish title, special and finale contracts. All captured starts fit, no overlapping decodes. Checked 46 gaps against direct and indexed references, terminal instructions, repeated arrays, screen transfers, music-like patterns, and fill. Uncertain internal data organization retained generic. Paired PPU bit helpers and $0300 enable classified structurally with caller unknown.

D1-RTS open for redirect. Sole residual physical [$4DDE,$4DDF), CPU $8DCE [2,3,6,7]. X=$1E command at $8D74 enters $8DC1, loops via $8DCB JMP $8DC1, BEQ returns through $8DD2. $8DCF starts a different success path. $60 could be redundant return or incidental filler. No incoming direct edge. Compare analogous JMP/RTS endings at physical $4D62, $C869, $E4DC and $E731 for independent local block and stack evidence before deciding. Repeating normal play has little discriminatory value. Next commentary then redirect.

## Round 1 · commentary active
Input pass-001, D1-RTS remains for redirect.

### Round 1 commentary · pass-001 handoff

Complete for the current classified source. All 144 entries reviewed, 336 units, 11,976 instructions and 1,423 direct control destinations. [Progress](../commentary/progress.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [refreshed reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/current-verification.json). No map or classification changes. Chamber records and grid loaders, fixed services, NMI queue, timers, title, station, finale, credits and music have symbols and explanations. Shared exits and context-dependent values were checked again after the first successful build.

D1-RTS remains for redirect, physical [19934,19935), between ClearWord and WordComplete. See [uncertainties](../commentary/uncertainties.md). No new structural leads or toolkit issues. No pending classified ranges. Final editorial audit reserved.

## Round 1 · redirect active
Input pass-001 and verified round 1 commentary. Investigate D1-RTS and remaining supported avenues.

### Round 1 redirect · pass-001 · incomplete
[Exact complement and rejection review](redirect/r1/review.md), [leads](leads.json), [scenarios](scenarios.json), [trace summary](redirect/r1/final.log). D1-RTS added blocked. Eight comparison returns independently selected, no equivalent constraint or non-code pattern for physical [19934,19935), bank 2 $8DCE [2,3,6,7]. No ready leads, zero bytes proposed or accepted. Counts unchanged from pass-001. Stage 19, refuel, fourth visit and game-over menu added, 3162 cumulative physical starts including artificial scenarios, zero aggregate drops. seed.py reused an overwritten loop index so window.py corrected the timing and captured the setup return. [NES-001](toolkit-issues.md) suspected documentation mismatch bypassed, no new issues or tool blockers. Coordinator rejection review pending.

### Round 1 coordinator rejection decision · pass-001

Accepted the [review](redirect/r1/review.md) after checking [jump comparisons](redirect/r1/test.log), [capture and word addresses](redirect/r1/final.log), and ClearWord, WordComplete, DeleteLetter, StepAcross, StepDown and ResumeMusic in source. The jump fixes the left edge and the success call fixes the right. The empty case already returns at $8DD2. Each of the eight controls has a distinct incoming branch to its return, including the setup exit seen in window19. This does not disprove a spare RTS. Unlike the other uncalled helpers, this singleton has no independently supported operation beyond the decode itself. No surrounding data pattern or word access establishes non-code either. Forcing the PC would select an interpretation without testing intent. No improved test or ready lead remains. D1-RTS stays open for new evidence. Terminal incomplete selected, final editorial acceptance in progress.

### Round 1 final editorial acceptance · pass-001

[Commentary audit](../commentary/audit.json) passed, 144 regions and 374 reviewed units. [Fresh verification](../commentary/verification.json) byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Editorial notes](../commentary/progress.md) include stage-specific layouts, RAM aliases, branch names, stage 19 evidence and the prior verification. Map and state SHA256 match the frozen inputs. D1-RTS remains unclassified by the accepted rejection decision. No new structural leads, no new toolkit issues.

## Round 1 terminal handoff · classification incomplete

ROM classification: 100.00% (196623 / 196624 bytes classified; 1 bytes unknown).

[pass-001](pass-001-verification.json) remains current. Reloaded state and map.validate returned ok. Checked exact nonoverlap and evidence for all 143 Static regions, 27,872 code and 168,751 non-code bytes. The state, current map, checkpoint map and both frozen inputs agree. Reproduced 3,162 distinct instruction starts across saved windows including edited runs. Execution coverage is separate. [D1-RTS](leads.json) at physical $4DDE remains the sole unknown after [rejection review](redirect/r1/review.md). No outstanding actionable method. [NES-001](toolkit-issues.md) is a suspected documentation issue with a working input recipe.

Confirmed the [audit](../commentary/audit.json) and verification hashes match the current assembly, the reading copy contains the source and all reviewed locations resolve. [Archive options](../archive-options.json) preserve the redirect plan and review alongside standard documents. No extra scratch Markdown found. No archive, publication or cleanup performed.

## Round 2 disassembly · pass-002 · complete under the one-byte exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

This map count includes one user-authorized Manual fallback. Structural evidence covers 196,623 bytes across the original 143 unchanged Static regions, with 27,872 code and 168,751 non-code bytes. Mapped non-code totals 168,752 including the exception. All 144 annotations have evidence notes.

Before editing, independent physical coverage checks of the loaded state file, current map and [pass-001](../maps/pass-001.json) each yielded exactly `[[19934,1]]` in decimal offset and length, within the ten-byte ceiling. The user waived structural proof only for [19934,19935), physical $4DDE, PRG 2, CPU $8DCE with [2,3,6,7]. Applied map.annotate once as unlabeled generic Data, Manual id 144, confidence zero, meaning unknown. [D1-RTS](leads.json) remains blocked as a structural hypothesis. The [review](redirect/r1/review.md) found that the ClearWord jump skips this byte and the empty case returns elsewhere. Eight comparison exits have independent branches. Neither a redundant RTS nor a non-code remnant can be ruled out. No execution or intended use inferred. Reopen only with independent evidence. Reused [scenarios](scenarios.json) and [3,162 distinct starts including edited runs](redirect/r1/final.log) without further gameplay.

|Physical bank|Static code|Static non-code|Manual Data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|5237|2955|0|0|
|PRG 1|4160|4032|0|0|
|PRG 2|4725|3466|1|0|
|PRG 3|1069|7123|0|0|
|PRG 4|2239|5953|0|0|
|PRG 5|0|8192|0|0|
|PRG 6|6543|1649|0|0|
|PRG 7|3899|4293|0|0|
|CHR 0–15 each|0|8192|0|0|

map.validate passed before and after annotation. Saved analysis/state.json, exported maps/current.json and confirmed both match [pass-002](../maps/pass-002.json). [Fresh checkpoint verification](pass-002-verification.json) passed byte-identically with unchanged ROM SHA-256. [NES-001](toolkit-issues.md) remains a suspected documentation issue with a working buttons array. No new issues or blockers. Next review the current commentary against pass-002 and preserve the ambiguity at region 144.

## Round 2 commentary · pass-002

Complete across 196,624 bytes, 144 regions and 374 reviewed units. Preserved [round 1](round-1/commentary/progress.md) before refreshing both frozen inputs. [Review and carryover](../commentary/progress.md) include the Stage 19 shared return and the sole Manual Data exception at [19934,19935). D1-RTS remains unexplained. No new structural leads or deferred readability work. [Fresh verification](../commentary/current-verification.json) passed byte-identically and the [reading copy](../commentary/reading-after.asm) is current. Ready for redirect. Final editorial acceptance pending.

## Round 2 redirect · pass-002 · closed

[State](state.json), [current map](../maps/current.json) and [pass-002](../maps/pass-002.json) match. Sorted physical intervals cover [0,196624) exactly once. The 143 Static regions match pass-001. The sole addition was the authorized Manual Data byte [19934,19935), bank 2 $8DCE [2,3,6,7], between regions 26 and 27. Exact complement `[]`.

[Verified source](../commentary/current-verification.json) and [uncertainties](../commentary/uncertainties.md) preserve the accepted [rejection](redirect/r1/review.md). ClearWord skips the byte and returns through Stage19EndContact. The [comparisons](redirect/r1/test.log) establish selected exits only. D1-RTS remains blocked pending independent evidence of its role or use. No new leads, replay or further research. [Ledger](leads.json) records zero ready leads and zero bytes proposed or accepted during redirect. Ready for final editorial acceptance.

## Round 2 final editorial acceptance · pass-002

[Editorial notes](../commentary/progress.md) cover the numeric suffix check, Stage 18 lookup, title motion, contacts and audio branches. [Audit](../commentary/audit.json) passed for 144 regions and 374 units. [Fresh verification](../commentary/verification.json) matched the original byte for byte. [Reading copy](../commentary/reading-after.asm) refreshed and checked. Both frozen inputs match. No editorial gaps or new leads. Manual region 144 remains unexplained under the one-byte exception.

## Round 2 terminal handoff · pass-002 · complete under the user exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) contains 196,623 evidence-backed bytes and one explicitly authorized Manual Data byte at physical [19934,19935). Its structural role and reachability remain unresolved. See the [retained conclusions](investigation.md), [D1-RTS review](redirect/r1/review.md) and [lead history](leads.json). No ready leads. Execution coverage remains 3,162 distinct physical starts including artificial scenarios. [NES-001](toolkit-issues.md) remains a suspected documentation issue with a working input recipe.

The configured binary validated both store and portable map. They match the [verified checkpoint](pass-002-verification.json) and frozen commentary inputs. Checked the [review](../commentary/review.json) against all 144 map intervals, the [strict editorial audit](../commentary/audit.json) and [final verification](../commentary/verification.json) against the [accepted assembly](../commentary/source/game.asm), and the [reading copy](../commentary/reading-after.asm) against that assembly. Round 1 commentary references now resolve historically under [round-1/commentary](round-1/commentary/progress.md).

[Archive options](../archive-options.json) retain the fallback record, verified game profile, redirect plan and review, and earlier commentary findings. Only duplicate round 1 instruction files are marked for omission. All extra Markdown paths accounted for under the toolkit selection rules. No archive execution, publication or cleanup.
