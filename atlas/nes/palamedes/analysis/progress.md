# Disassembly progress

Initial state before round 1 had no baseline or classification.

## Round 1 · disassembly in progress
Input is the initialized workspace. No prior checkpoint or leads.

## Round 1 disassembly · pass-001 · incomplete
ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Bank | code | data including metadata | unknown | observed code
---|---:|---:|---:|---:
Header |0|16|0|0
PRG0 |5244|2948|0|2098
PRG1 |3883|4309|0|889
PRG2 |3177|5015|0|2084
PRG3 |1873|6318|1|1587
CHR0–3 each 8 KiB |0|8192|0|0
Total |14177|51374|1|6658

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) verified byte-identical, map.validate ok. Saved state.json and maps/current.json. Exact map maps/pass-001.json SHA256 665df906f8c1e7fd5e2a686a244692531fd4dd9132b5a470b6c2b9aeb0e5ab9b, source generated/pass-001/game.asm. Evidence on all 431 regions. Full commentary pending. No incoming lead IDs. No blockers, no toolkit issues found ([report](toolkit-issues.md)).

[Scenarios](scenarios.json) and d1/*.json aggregate snapshots document selected frames only, intentional zero detail capacity, no aggregate drops. Union 3155 distinct instruction starts, 2106 normal (4424 bytes), 1049 additional artificial (2234 bytes). Further repetitive play unlikely to resolve isolated audio byte.

Static discovery from BFD0/C055/C0C1 in d1/check.py, then d1/crawl.py with analysis.decode and manual barriers at all 27 JSR C253 dispatches. C253 pops the caller PC, doubles selector and jumps via successive inline words. Lists end at coherent handler blocks, including shared returns and backward targets. No overlapping starts, anomalous opcodes or unexplained fetched PCs. Reset samples [0,1,2,3]. MMC1 control $1E, PRG 6 modulo two 16 KiB banks, other writes select CHR. Thus CPU $8000-$FFFF maps to file CPU−$7FF0. FFD0 duplicate also has a hypothetical low-slot reset view. d1/map1.py records static isolated contracts, per-range consumer checks and annotations (historical initial empty state only). Sprite records partition exactly by counts and triples. C48B video pointers partition FF streams. Numeric lookups bounded by code, uniform runs and header/CHR separately mapped. No execution inferred for generic data.

Redirect question D1-E64E, file $665E, CPU $E64E in PRG3. Is $60 structurally a redundant return? E64B jumps to E6F1 whose own RTS is E714. E625 calls E64F, leaving exactly one isolated byte. No direct path or clear noncode pattern. Inspect analogous audio exits, branch destinations and possible independent stub contracts before deciding. Opcode validity alone insufficient. No other residual. Commentary next.

## Round 1 · commentary in progress
Input pass-001, D1-E64E deferred to redirect. Coordinator confirmed unique classified bytes and checkpoint identity.

## Round 1 commentary • pass-001 complete for current source

[Progress](../commentary/progress.md), [source](../commentary/source/game.asm), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/verification.json). Reviewed all 431 classified regions and explained the one unknown byte. Header, both 16 KiB PRG banks and all eight CHR windows covered. No pending current-source work. Preserved original state, map and scenarios. No new runtime traces. See gameplay.md for the two static pad shortcuts. No toolkit issues found ([report](toolkit-issues.md)). Final editorial acceptance pending.

Redirect D1-E64E at file $665E persists. See [driver context](../commentary/uncertainties.md), especially the control writer's actual return at $E714. No new classification asserted.

## Round 1 · redirect in progress
Input pass-001 with matching commentary baseline and verified source b3531666. All 432 review entries and 715 units reviewed. Investigate D1-E64E and related questions.

## Round 1 redirect · pass-001 incomplete

[Handoff and rejection review](redirect/r1/handoff.md), [lead history](leads.json), [updated scenarios](scenarios.json). Tested all jump/return analogues, driver stack and address references, then both pad shortcuts. D1-E64E still ambiguous. 0 proposed or newly accepted, 65,551 classified and file $665E alone unknown. No ready leads. Coordinator review pending.

## Round 1 · coordinator rejection review and final acceptance input

Accepted [r1 review](redirect/r1/handoff.md) on unchanged pass-001. I reran inspect.py against the ROM and both trace aggregates and checked the bytes and commentary. BEQ +3 at $83F4 and $842A, selector four at $DD25 and BEQ/BCS at $E475/$E479 independently pick out the other four returns. At $E64B the tail jump transfers to $E6F1, where both paths return at $E714. The $E625 call independently fixes $E64F. Those bounds leave a single $60. Neither exact boundaries nor a plausible redundant exit differentiate a static RTS from an isolated literal. Negative pointer checks cover contiguous encodings, and the sampled paths only confirm bypass. Neither excludes all indirect use. No comparable independent operation contract, noncode pattern or evidence for a new test. All nine progression milestones visited including edited endings. D1-E64E exhausted under current evidence, no ready leads, no phase blocker. Terminal structural outcome incomplete. Final editorial acceptance pending.

## Round 1 · terminal handoff, classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

[Disassembly](d1/handoff.md) → [commentary](../commentary/progress.md) → [redirect](redirect/r1/handoff.md) → final editorial acceptance. D1-E64E remains the only residual, file $665E in PRG3. No ready [leads](leads.json). Execution counts above describe the disassembly samples. The two further [selector visits](scenarios.json) overlap existing coverage and their counts are separate.

[Checkpoint pass-001](pass-001-verification.json) unchanged. Final store and map validations returned ok. [Audit](../commentary/audit.json) passed 432 regions and 715 unit records including the explained unknown. [Verification](../commentary/verification.json) matched all bytes after clarifying indexed operands in [source](../commentary/source/game.asm), SHA256 8fbc962f16115ed90384e82be574bdef68c8f1dea2d53731f34ac94ca452e84d. [Reading copy](../commentary/reading-after.asm) refreshed. [Uncertainties](../commentary/uncertainties.md) remain explicit. [Report](toolkit-issues.md) records no toolkit issues found. [Archive options](../archive-options.json) select both additional handoffs and the investigation plan. No disposable Markdown. No archive or publication performed.

## Round 2 disassembly · pass-002 · complete under batch exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The restored store, current map and pass-001 matched before editing. Each physical complement was exactly [[26206,1]], within the ten-byte limit. The only change via map.annotate is region 432, file [26206,26207) = [$665E,$665F), PRG3 +$064E, CPU [$E64E,$E64F) with MMC1 [0,1,2,3]. User-authorized generic Data, Manual confidence 0, meaning unknown. The other 65,551 bytes retain structural support across 431 unchanged regions.

D1-E64E remains ambiguous. The tail JMP at $E64B goes to $E6F1 and returns at $E714. The call from $E625 fixes the next entry at $E64F. These bounds leave $60, possibly a spare RTS or a literal. Prior comparisons, references and sampled bypasses do not decide between them. The exception closes the map gap only. No new gameplay, research, execution or dead-code claim. Retain the round 1 blocked hypothesis.

Bank | Code | Supported data | Manual data | Unknown
---|---:|---:|---:|---:
Header |0|16|0|0
PRG0 |5244|2948|0|0
PRG1 |3883|4309|0|0
PRG2 |3177|5015|0|0
PRG3 |1873|6318|1|0
CHR0–3 each 8 KiB |0|8192|0|0
Total |14177|51374|1|0

map.validate passed before and after. Saved analysis/state.json matches exported maps/current.json and maps/pass-002.json, SHA256 da5c0f585a9c10e543ed2a0f849bf09757f5e368779e2e207b6309eab82d8be4. Verified contiguous coverage and byte-identical rebuild of generated/pass-002. Input hash unchanged. Full current-source commentary next. No blockers, no toolkit issues found.

[Prior ambiguity](redirect/r1/handoff.md) · [Lead record](leads.json) · [Verification](pass-002-verification.json) · [Toolkit report](toolkit-issues.md) · [Handoff](d2/handoff.md)

## Round 2 commentary complete

[Pass-002 review](../commentary/progress.md) covers 65,552 bytes, 432 regions and 715 reviewed unit pieces. Retained round 1 under round-1/commentary. The only structural exception remains the single byte at file $665E, now Manual Data of unknown meaning. Checked adjacent audio paths and updated explanations. No readability gaps or new leads. Fresh byte-identical verification passed and reading copy refreshed. Redirect next, then final audit.

## Round 2 redirect complete

[Closure review](redirect/r2/handoff.md) on pass-002 confirms 432 contiguous regions, 65,552 classified bytes and zero unknowns. The one Manual Data exception at file $665E remains structurally ambiguous. D1-E64E stays blocked. No new proposals, experiments or ready [leads](leads.json). Final editorial acceptance and verification next.

## Round 2 terminal handoff · complete under the authorized exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Disassembly](d2/handoff.md) advanced pass-001 to [pass-002](pass-002-verification.json). [Commentary](../commentary/progress.md) and [redirect closure](redirect/r2/handoff.md) retained pass-002. All 431 prior annotations remain unchanged, covering 65,551 structurally supported bytes. Only [[26206,1]] is user-authorized Manual Data. D1-E64E remains ambiguous between an isolated return and a literal. No new leads, execution claims or pending work. See [conclusions](investigation.md) and [lead history](leads.json).

[Current map](../maps/current.json), saved state, checkpoint and commentary baseline match. [Strict editorial audit](../commentary/audit.json) passed all 432 regions and 715 unit pieces. [Fresh verification](../commentary/verification.json) matched the original ROM byte for byte. [Source](../commentary/source/game.asm) SHA256 dd960e897342132ca36d31ef1ea224ebbc132e83e9cea54806161024847807a3. [Reading copy](../commentary/reading-after.asm) refreshed and checked. No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) retain the exception and seven additional documents, including both rounds' handoffs. All 19 Markdown files accounted for under scripts/archive.py. Only three duplicate round 1 instruction templates are marked for omission. Kept the Palamedes profile after checking [gameplay](gameplay.md), [MobyGames](https://www.mobygames.com/game/28739/palamedes/releases/nes/) and [Arcade History](https://www.arcade-history.com/?id=55423&n=palamedes-model-nes-ji-usa&page=detail) for the 1990 US NES release. Editorial status complete. No archive, cleanup or publication performed.
