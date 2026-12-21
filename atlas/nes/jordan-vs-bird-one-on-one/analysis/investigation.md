# Investigation ledger

The following pass records track structural decisions and uncertainties.

## Round 1 disassembly, pass-001

ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Internal unique physical coverage includes 16 header bytes, 35115 code (12719 Observed, 22396 Static), 95964 non-code including header. 8 KiB PRG bank classified/unknown counts are 8192/0 for 0, 2–8 and 10–14, 8188/4 for 1, 8190/2 for 9, 8189/3 for 15. Baseline and pass-001 validated and rebuilt byte-identically (baseline-verification.json and pass-001-verification.json). No incoming lead IDs.

* See scenarios.json and named context captures. 6090 distinct physical accepted instruction starts, including two artificial branches from clean in-memory saves. No PC edits. Tick comparison identified $0626 shot/contest seconds and $0628 period seconds. $BFxx clock update in PRG pair 4/5 and fixed $F636 rollover test confirm $0627 divider, $0629 minutes and $062E period. Patched period and unequal scores produced stats, three-point expiry produced player change. Context files retain slot aliases. Details intentionally discarded at capacity zero, no aggregate truncation apparent. Frame 409 menu recipe is reusable, snapshots session-local. Short-window replay replaced timed-out startup probes. No further major systems apparent.
* map1.py records the initial control graph and audit1.py the long-gap check. Do not rerun annotate1.py on a populated map. Opcode lengths from analysis.decode. Static-only discovery from $C000 reset initialization, $C077 SEI/RTI and $C079 NMI produced 40 starts with indirect stop at $C092. $F36D stages high and low arrays through $A3/$A2, all 34 destinations fit fixed handlers. $FF6F subtracts one from A, selects bank via identity region, dispatches the Y-selected $8008+3Y stub. Seven local contiguous JMP runs terminate at routine or data boundaries. $FFBC fixed stubs similarly form a contiguous interface. Traversal combines accepted fetches, interrupt and stub entries, $DA and sound dispatch, explicit sibling helpers. Same-window local targets only, upper half invariant across bank changes. Fixed static views show representative lower slots. No implied switchable callee from fixed code. Reviewed physical ownership, opcode legality, termination and branch overlap with no conflicts. Static helper rationale keyed in annotate1.py, including repeated INY x4 paths back to sprite loops and division register staging. Reachability unresolved outside trace starts.
* Gap audit compared references, code neighbors, recurring arrays, arithmetic and PPU copy endpoints. Paired pose and tile pointers and sprite count layouts support large data envelopes, including variable trailers. No single record stride inferred. Checked long official runs inside these gaps, removed clock handler at $BC85 in pair 4/5 and audio opcode dispatch in pair 12/13 from possible data. Remaining long decodes resemble pixels, pointer arrays and repeated values. Data without specific labels remains format-uncertain, including pattern tails, lookup and attribute blocks, and audio streams. Generic evidence is structural only.
* Redirect candidates, physical inclusive. $3995–98 B5 00 B6 00 follows RTS before $3999 masks used by LDA $B989,X. Examine zero-page pattern versus paired constants and homologues. $1313B and $1318F standalone 60 after JMP and just before branch destinations, compare other AI paths and branch-over-RTS patterns. $1E64A–4B A9 00 skipped by BPL, alternate path jumps away. Test compatible entry contract through $E63C and A liveness. $1E908 standalone 60 after common mode flags before next frame helper, inspect analogous copies and indirect return contracts. No direct live entry established, tiny local fragments alone insufficient. Further gameplay has no clear discriminating route.

[Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly, pass-002, incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Independent review against [pass-001 reading copy](round-2/commentary/reading-after.asm) and physical bytes. Ran [redirect checks](redirect/r1/check.py) before annotation, matching the [saved findings](redirect/r1/evidence.log). All ranges inclusive with header.

* R1-FACE verified Static Data $3995–98, B985–88 [0,1,14,15]. FirstFacing and SecondFacing B5/B6 correspond to possession side initialization (1767–90). Owner-indexed B989 mask starts immediately after this ascending word pair, following contact RTS at B984. Either indexed-load sequence ending at B988 runs into the mask's BRK. RTI at C077 returns to C0 at B98B, borrowing PrintStatColumns' first opcode. No independent load path or supported pointer consumer. Generic data only.
* R1-AI verified Static Code $1313B and $1318F, B12B and B17F [8,9,14,15]. Followed JSR DispatchBank through latch 4 and indirect tail transfer into PlanFirstDefense. Contact via even owner and strategy via odd owner retain the same stack, with nearby early RTS and balanced steering calls (7535–7846, 21933–55, 23338–55). Both short branches skip JMP plus $60, matching the two second-player decision points at $1A7B9/$1A817 [12,13,14,15] with JMP only, down to the same redundant branch and jump destination in strategy. Recognized JMP/RTS sibling depth exits and no consistent alignment or data reader favor two redundant returns. Neither is reached by these paths. No retry of either lead without conflicting evidence.
* Reviewed [residual analysis](redirect/r1/handoff.md) against 20366–20401 and 20450–20605. $1E64A–4B E63A–3B bypassed by both exits and LDX then LDA discard the possible LDA #0 effects. The other zero alternates feed actual stores. No repeated disconnected load or distinctive literal pattern. $1E908 E8F8 follows 21 values in 0–2, breaking the run. The earlier $60 at $1E8F2 follows C0 within a distinct cluster, with no such matching group here. Neither indexed blend lookup nor the four pointer arrays establish extension to E8F8, and no parallel return contract favors RTS over a constant. Both fixed [0,1,14,15] representative. Reconsider with an analogous boundary, indirect use or alternate control path. Artificial direct entry cannot resolve either.
* Reused [scenarios](scenarios.json) including full match, dunk, Follow the Leader attempt, three-point play, artificial shooter change, fourth period, GAME OVER and menu return. No separate campaign or productive shortcut identified for these bypassed bytes. [Audit](audit2.py) confirms 6785 traced physical starts spanning 14343 bytes including artificial captures, distinct from 12719 bytes carrying Observed provenance. No new executions this pass.

[Annotations](annotate2.py) preserve all prior regions. 1122 regions with evidence, 35117 code, 95968 noncode including header. Counts by bank 0–15 (code/data/unknown) are 596/7596/0, 1601/6591/0, 855/7337/0, 1706/6486/0, 1762/6430/0, 1659/6533/0, 430/7762/0, 200/7992/0, 1542/6650/0, 1107/7085/0, 1471/6721/0, 2932/5260/0, 1528/6664/0, 3631/4561/0, 8004/188/0, 6093/2096/3. Header 0/16/0. Details in [progress](progress.md#round-2-disassembly-handoff). [Checkpoint](pass-002-verification.json) validated and byte-identical. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly on pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the explicit user exception only. 131085 bytes retain structural evidence. [Manual fallback](manual-fallback.md) covers exactly [[124490,2],[125192,1]] in physical offset/length pairs. Fixed bank 15 $1E64A–4B could be a skipped load or literals and $1E908 a return or literal. Both remain ambiguous. Generic Data of unknown meaning, Manual confidence 0.0. [Round 2 review](redirect/r2/handoff.md) stands. R1-FACE and R1-AI remain verified, no ready leads. No new research or gameplay. [Prior execution](scenarios.json) includes artificial runs, 6785 starts spanning 14343 bytes, 12719 bytes marked Observed.

|Physical bank|Code|Data including non-code types|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|596|7596|0|
|1|1601|6591|0|
|2|855|7337|0|
|3|1706|6486|0|
|4|1762|6430|0|
|5|1659|6533|0|
|6|430|7762|0|
|7|200|7992|0|
|8|1542|6650|0|
|9|1107|7085|0|
|10|1471|6721|0|
|11|2932|5260|0|
|12|1528|6664|0|
|13|3631|4561|0|
|14|8004|188|0|
|15|6093|2099|0|
|Total|35117|95971|0|

[Pass-003](../maps/pass-003.json), internal state and current export match SHA256 74ea2b316e09215037dedbc058b3dbd763d512e4048e69d8d1e4233d33424042. All 1124 regions have evidence fields including two manual rationales. All prior regions unchanged. Internal and exported maps validated, [rebuild byte-identical](pass-003-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.
