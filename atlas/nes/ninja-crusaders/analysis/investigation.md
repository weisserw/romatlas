# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 · incomplete

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

|8 KiB PRG bank|code|noncode|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0–5 each|0|8192|8192|0|
|6|1424|6768|8192|0|
|7–9 each|0|8192|8192|0|
|10|1228|6964|8192|0|
|11–12 each|0|8192|8192|0|
|13|7918|274|8192|0|
|14|7410|782|8192|0|
|15|3046|5139|8185|7|

728 regions with evidence. Code 21,026 bytes including 9,323 observed from 4,482 unique physical instruction starts, 11,703 static. Noncode 110,055 includes 49,152 image and 737 text. Count splits the $BFFF instruction across banks 13/14. No incoming lead IDs. [Routes and execution evidence](scenarios.json) include normal one/two player and artificial 3-1, 5-2, both boss phases, ending and game over. No aggregate drops or budget stops. Detail deliberately discarded at capacity zero. Earlier exploratory branches in p1end share aggregate history across restores, treated as mixed only. No toolkit issues found, see [report](toolkit-issues.md).

Static direct graph from traced roots, additional routine contracts and format inspection in [investigation](investigation.md). Only unknowns are physical $1E874–77 ($E864–67) and $1E904–06 ($E8F4–F6) in fixed bank 15. Redirect should inspect indirect or biased reads and routine stubs. Do not infer execution from the raw bytes. Commentary should review static paths and supply behavior labels and comments.

Baseline and [pass-001](pass-001-verification.json) byte-identical. map.validate succeeded, [internal](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA256 9e5657b7ed187cc5ad37042d228a11ca9963150ac96661d5183ab568ee11f3cd.

### Structural audit and handoff

Physical offsets include header. Used configured server api.describe, capabilities, immutable image, analysis.decode, reset discovery probe ($FEDC budget 500), then [local graph](p1map.py) with the toolkit's opcode table and retained contextual roots. $FD9E saves registers and drives OAM, $FEB6 handles raster registers, $FEDC disables interrupts and clears RAM. Initial banks 0/1/14/15. MMC3 register 6 via $FCD2 changes $8000, register 7 via $FCE7 changes $A000. Use bank 13 at $A000 for gameplay, fixed 14/15 at $C000/$E000 in mode 0. Static code views assert only required slots plus last bank. No guesses across calls into $8000 from higher slots. Context files preserve alternate mappings even when representative map views differ. Checked overlap, illegal instructions, inline tables and resolved boundaries before [annotation](p1apply.py). Pass scripts are historical, do not apply over populated state.

$868E pops stacked return, doubles nibble and dispatches through ($D7). Blocked apparent fallthrough at $816B/$8228 and retained 16 words each. $8251 handles channel flags and joins $824B/$82FD. Player dispatcher $ACAF and state tests establish five handlers, including $AD60/88/C0/F8 sharing $0308 and motion control. Additional static routines $BDE8, $D151, $FCE7, $FD7E have explicit contracts in map evidence. No natural reachability inferred. $C3BF checks exit position and scroll, $C416 stage flag, $C507 subtracts damage, $E868 gates second phase, $C63D calls ending. See [gameplay](gameplay.md).

Inspection covered six aligned 2bpp sheets rendered locally, $C6A6 and $D46D pattern transfers, bank-specific references including $8587 for envelopes, $E20A/$E234 for bank 11 sprite records, $D490 caption words, and fixed indexed data consumers recorded in map. Scanned residual intervals for long official decodes and clustered loads/stores, repeated rows, shared tails, palette sequences, text delimiters and pointer clusters. Recovered code islands first. Long decodes in data instead span repeated packed attributes or coordinate tuples and lack coherent branch/operand contracts. Broad data regions combine multiple formats. No claims about individual unknown record extents.

Residual $1E874 starts 78 48 20 00 after RTS at $E863. A putative SEI/PHA/JSR consumes the accepted $E868 LDA opcode as high operand and leaves stack/interrupt handling unexplained. Four descending constants fit positions or thresholds but lack direct reference (no $E864 little-endian word). $1E904 contains three RTS bytes after SEC/RTS, before ten flags. Identical stubs and literal values both plausible, no direct $E8F4 word found. Check indirect ranges including base minus index, low/high split pointers, and homologous data near boss routines. These small intervals require focused redirect analysis beyond the initial reference scan.

## Round 1 redirect · pass-001 unchanged

[Review and residual ledger](redirect/r1-fixed/review.md) · [leads](leads.json). 131081/131088 classified, bank 15 only unknown. R1-A $1E874–76 ready from split pointer, template and artificial paired reads. R1-B $1E877 ready separately as static data from roster and code boundaries. Four proposed, zero accepted in redirect. R1-C $1E904–06 blocked after indexed, split, dispatch and word review, ambiguous returns versus padding. See [scenarios](scenarios.json) for final page and actor tests. No other actionable continuation. Next disassembly should independently review A and B. No toolkit issues found, see [report](toolkit-issues.md).
## Round 2 · pass-002 · incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

|8 KiB PRG bank|code|noncode|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0–5 each|0|8192|8192|0|
|6|1424|6768|8192|0|
|7–9 each|0|8192|8192|0|
|10|1228|6964|8192|0|
|11–12 each|0|8192|8192|0|
|13|7918|274|8192|0|
|14|7410|782|8192|0|
|15|3046|5143|8189|3|

730 annotated regions. 21,026 code bytes including 9,323 Observed and 11,703 Static, 110,059 noncode. [Leads](leads.json) R1-A and B verified as separate Static Data at $1E874–76 and $1E877. R1-C blocked at $1E904–06 ($E8F4–F6). Reused [gameplay](scenarios.json) including 3-1, 5-2, both boss phases, game over, ending pages and [paired artificial test](redirect/r1-fixed/paired.log). No additional play or code coverage claimed. See [investigation](investigation.md) and [review](redirect/r1-fixed/review.md). Commentary should update UnresolvedPhaseBytes and its split reference for PhaseActorSpawn, preserve uncertainty about traversal of the zero and the three possible return stubs.

map.validate passed. [State](state.json), [current](../maps/current.json), [pass-002](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Map SHA256 3a737cfbdfd3cce9aa9b30fdd92814d455a7ffaf507ba4d8a0e4cc1b9b9998ec. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Pass script](p2apply.py) used pass-001 input only. Fixed bank 15, paired context [12,13,14,15]. Verified $E816/$E81A immediates store $E864 into $7E/$7F before JSR $E422. Decoder reads Y indices 0,1,2 only. Paired cycles 24100526/544/556 read $78,$48,$20. Slot $0450 matches position, kind, $EF63 → $F0E9 template, motion $F105 and box $82 masked to 02. Template and scripts already classified. No natural selection inferred. Roster endpoints independently checked against next distinct start or $EF23, including empty $EF1B. Each ends with zero after whole triples. Same boundary here before $E868, no BRK protocol or fallthrough from $E863. Direct decode does not read $E867.

R1-C review stands. SEC/RTS ends the carry contract at $E8F3, and $C416 indexes forward from $E8F7. Three more $60 bytes can equally serve as independent no-op returns or inert bytes. No other comparable sequence of adjacent returns in code, and the [review](redirect/r1-fixed/review.md) explains false word hits and indirect dispatch limits. Neither generic data nor code discriminated. No specific gameplay selector to patch, and the ending revisit already resolved the repeat-clear hypothesis. Reopen only on independent entry or layout evidence.

## Round 3 · pass-003 disassembly · complete under the user’s batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Evidence-backed classification alone remains 131085 / 131088 with 3 structurally unresolved. All 730 prior regions are unchanged. The map now has 731 regions, 21,026 code bytes (9,323 Observed and 11,703 Static), 110,059 evidence-backed noncode bytes and 3 Manual Data bytes, totaling 110,062 noncode. No new execution or gameplay. Prior [scenarios](scenarios.json) stand.

|Physical bank|Code|Supported noncode|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|0|8192|0|8192|0|
|5|0|8192|0|8192|0|
|6|1424|6768|0|8192|0|
|7|0|8192|0|8192|0|
|8|0|8192|0|8192|0|
|9|0|8192|0|8192|0|
|10|1228|6964|0|8192|0|
|11|0|8192|0|8192|0|
|12|0|8192|0|8192|0|
|13|7918|274|0|8192|0|
|14|7410|782|0|8192|0|
|15|3046|5143|3|8192|0|

[Pass-002](../maps/pass-002.json), saved state and current map matched exactly before the edit. Their full physical complement was [[125188,3]], within the ten-byte limit. The user authorized a structural-proof exception for this interval alone. map.annotate added unlabeled region 731 at [125188,125191), $1E904–06 inclusive, fixed MMC3 PRG 15 at CPU $E8F4–F6. Manual confidence 0.0 records unknown meaning. [R1-C review](redirect/r2-boundary/review.md) still stands. The three $60 bytes between the carry return and forward-indexed flags could be return stubs or padding. No entry or layout proof. [Leads](leads.json) R1-A/B remain verified and R1-C remains blocked on evidence. Commentary should preserve that ambiguity when reviewing region 731 and refresh the pass-002 source review against pass-003.

map.validate passed before and after annotation. The saved [state](state.json), [export](../maps/current.json) and validated [checkpoint](../maps/pass-003.json) match SHA256 6ef510e160302aa5c41a69e0d9fe3d286fa8bc53145ddd447296b94dc3d3237c. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). ROM hash unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
