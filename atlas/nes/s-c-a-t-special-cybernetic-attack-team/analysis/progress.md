# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized empty state (262160 unknown bytes), no incoming leads. Baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Code 29152, non-code 233001. 782 regions with evidence, 46 labeled. Observed code 6183 bytes across sampled traces.
Unknown file bytes (hex) 022D6 022D7 022D8 186B6 1EDE3 1F811 1F8BF

|Physical 8 KiB bank|Code|Data incl. Image/Text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|792|7397|3|
|PRG 2|1016|7176|0|
|PRG 3|391|7801|0|
|PRG 4|0|8192|0|
|PRG 5|3807|4385|0|
|PRG 6|515|7677|0|
|PRG 7|1890|6302|0|
|PRG 8|0|8192|0|
|PRG 9|2884|5308|0|
|PRG 10|1009|7183|0|
|PRG 11|2787|5405|0|
|PRG 12|1944|6247|1|
|PRG 13|351|7841|0|
|PRG 14|5907|2285|0|
|PRG 15|5859|2330|3|
|CHR 0–15 each|0|8192|0|

No incoming leads. No rejection inherited. Baseline [report](baseline-verification.json) verified before classification. Internal validation, [export](../maps/current.json), stock validation, generation and [pass-001 verification](pass-001-verification.json) succeeded. [Frozen map](../maps/pass-001.json) SHA-256 919530517cd80ca6f581624ae14d7014509c06a707686aa0d5b29849a215d565. [Source](../generated/pass-001/game.asm) rebuild matches unchanged input SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8. Full commentary and editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence and branch points

* [Scenarios](scenarios.json) and [gameplay](gameplay.md) cover logo, menu, portrait, world map, speech, first stage and pause naturally. Stage initialization $CEE5 uses five lists starting $D09A and $D0A9 selects 16 KiB PRG pages 0,1,3,2,4. RAM-assisted visits to stages 2–5, final event shortcut, ending and staff roll. The boss shortcut changed the event cursor and graphics bank but neither sample captured a fetch in the stage bank. Partial visuals are insufficient to claim an active boss. The ending and staff handler samples do contain page 5 fetches. No need to repeat these for residual isolated bytes. Trace summaries in d1/*.json report zero aggregate loss. Detail intentionally discarded. Startup full tracing timed out at 38 frames, then tracing sampled in bounded intervals with neutral or explicit controls between windows. Named snapshots are ephemeral. Use d1/clean.snap for branches. No PC edits.
* [Discovery](d1/readrom.py) from $BFD0, $C05E and $C0E2 in [0,1,14,15], then $C001 and handler checks. Static discovery stops after the reset mapper write and flags unresolved $D175 indirect control. [Traversal](d1/scan.py) and [dispatch review](d1/graph.py) supplement these with physical opcode roots, target contracts and NMOS branch/call closure. $C2DA pulls the return word and indexes following addresses with doubled A, so every such JSR ends the instruction run. $D169 selects per-type handlers, $ED08 handles damage through $F0AD. The five $D8C6 streams consist of four-byte scroll records terminating in FF quartets. Handler state, X-indexed entity arrays, fixed helper calls and branch joins independently constrain bank-specific entries. An embedded page 3 $AAAB handler between records compares player coordinates then adjusts object X and resets its parameter. The two page 1 child RTS entries have explicit parent-spawn and pointer evidence in [finalization](d1/finalize.py).
* Fixed code uses only known upper slots except recorded views. $C16F records the switched page and $CD6C writes five serial bits, X=3 for PRG. NMI temporarily maps audio page 6 at $8001 then restores the selected page. Page 5 screen code at $985A and $A9DD uses X=1 for CHR, preserving PRG. ROM fetch aliases and complete sampled contexts retained separately in scenario aggregates. All classification scripts here describe the original batch, not replay-safe map updates.
* [Boundary checks](d1/check.py), [candidate data bases](d1/data.tsv) and [annotation rules](d1/classify.py) review residual runs, repeated screen, audio, object and level records, index lists, potential code islands and references. Each code range was decoded with the adapter against its designated CPU view. Fixed-to-low data references in data.tsv are possible aliases only. Generic data classifies non-instruction patterns without proving exact uses. CHR is planar pattern backing. The marker at each PRG page start is repeated $80, including reset RMW source. Check later contradictions against the actual physical bytes.
* Redirect should test $022D6–$022D8 (page 0 $A2C6, LDX $3F/RTS after a return) for an independently supported slot-restoration contract. Page 1 child no-ops differ from the remaining unreferenced $60 sites. Review page 6 $86A6 and fixed $EDD3/$F801/$F8AF for nonstandard continuations, computed returns or structural boundaries. Direct flow and immediate vector checks gave no supported entry. $F801 precedes a list explicitly read from $F802, and $F8AF lies between an unconditional jump and a lower-clamp branch target. Valid opcode shape alone does not settle code vs data. No obvious progression route targets these gaps. Preserve static uncertainty and revisit the evidence from commentary. This is an easy-gain handoff, not terminal exhaustion.

## Round 1 — commentary active

Input pass-001, verified. Coordinator independently counted 262153 classified bytes and seven unresolved.

## Round 1 commentary • pass-001 • current-source readability complete

[Commentary progress](../commentary/progress.md), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json) and [redirect checks](../commentary/uncertainties.md). All 787 scaffold records and 1,534 unit records reviewed across the full image. Named the fixed and switched handlers, queue and RAM layouts, object fields, tables, data consumers and alternate entries. Static source review used D1 scenarios and evidence. No new emulator inputs. No deferred source gaps. [Verification](../commentary/verification.json) rebuilt byte-identically to SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8 and the reading copy was refreshed. No toolkit issues found ([report](toolkit-issues.md)).

The original map remains at 262153 of 262160 bytes classified. File $022D6–$022D8, $186B6, $1EDE3, $1F811 and $1F8BF remain unknown with boundary notes. Compare the two emitter placement helpers and check continuation contracts after the four unconditional jumps against the ten supported branch-target returns. Editorial audit remains pending.

## Round 1 — redirect active

Input pass-001 and verified commentary, no lead IDs yet. Assess five intervals and progression evidence.

## R1 redirect on pass-001

[Independent comparisons and exact residuals](redirect/r1/handoff.md), [audit](redirect/r1/audit.txt), [leads](leads.json). R1-slot, R1-shot, R1-volume, R1-speech and R1-clamp ready for independent review. Changed inference from missing direct paths to register-specific matched exit and whole-PRG short gap controls with individual stack and consumer checks. Seven proposed, zero accepted here. Unchanged 262153/262160 classified, unknown $022D6–$022D8, $186B6, $1EDE3, $1F811 and $1F8BF. [Scenarios](scenarios.json) add artificial stage 5 timer and volley after freeing occupied slot. No toolkit issues found ([report](toolkit-issues.md)). No further productive avenue outstanding before review.

## Round 2 — disassembly active

Input pass-001, R1-slot, R1-shot, R1-volume, R1-speech and R1-clamp, with R1 assisted boss evidence.

## Round 2 disassembly • pass-002 • structural coverage complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 29159, non-code 233001. 787 regions with evidence, 51 labeled. Observed provenance retained on 6183 D1 bytes.

|Physical 8 KiB bank|Code|Data incl. Image/Text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|795|7397|0|
|PRG 2|1016|7176|0|
|PRG 3|391|7801|0|
|PRG 4|0|8192|0|
|PRG 5|3807|4385|0|
|PRG 6|515|7677|0|
|PRG 7|1890|6302|0|
|PRG 8|0|8192|0|
|PRG 9|2884|5308|0|
|PRG 10|1009|7183|0|
|PRG 11|2787|5405|0|
|PRG 12|1945|6247|0|
|PRG 13|351|7841|0|
|PRG 14|5907|2285|0|
|PRG 15|5862|2330|0|
|CHR 0–15 each|0|8192|0|

[Independent review](d2/handoff.md), [decoder and coverage results](d2/check.txt), [ledger](leads.json). R1-slot verified as a parent X restore and return matching the occupied child exit. R1-shot, R1-volume and R1-speech verified as isolated returns by comparison with ten JMP/RTS controls, stack balance and independent neighboring entries or table bounds. R1-clamp verified as a skipped return with lower confidence. Both zero clamps align, but the address comparison shows no branch page benefit and no evidence of a $60 fill convention. All seven bytes Static with execution unresolved. [Existing scenarios](scenarios.json) reused without new inputs. D1 and assisted R1 boss samples jointly cover 3037 physical starts or 6464 bytes. No unknown spans or pending leads.

Internal map validated and saved. [Export](../maps/current.json) identical to [checkpoint map](../maps/pass-002.json) SHA-256 d92e3c82b7f9344026cf6a5d6c7200e3f87f73ba721dca5c0766e16ee4a71612. Stock validation, [generation](../generated/pass-002/game.asm) and [verification](pass-002-verification.json) passed. Byte-identical SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8. Current-source commentary refresh and final editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-002, five R1 leads accepted as Static. Coordinator independently confirmed exact byte coverage.

## Round 2 — redirect active

Input pass-002 with verified C2 reading copy. All R1 proposals accepted in D2, no open IDs.

## Round 2 redirect • pass-002

[Handoff](redirect/r2/handoff.md), [consumer checks](redirect/r2/audit.txt), [empty pass in ledger](leads.json). Internal partition unchanged, 29159 code plus 233001 non-code, zero unknown. No new or revised leads. All 398 dispatch words and the event type and damage selectors checked against instruction starts and stage pages. Demo recordings, DMC address spans, video packets and repeated speech tails support editorial refinements. Page 6's short title-code match cuts instructions at both ends and does not support a separate routine. Prior artificial boss, ending and staff coverage reused. No new inputs. Final editorial and fidelity acceptance pending. [Report](toolkit-issues.md) — no toolkit issues found.

## Final editorial acceptance active

Pass-002 with C2 preserved under analysis/round-2/ for the R2 comparison. No open lead IDs. Integrate R2 resource findings and check final source.

## Terminal handoff — whole-ROM classification and editorial acceptance

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-002 is final. The [current map](../maps/current.json) matches the [verified checkpoint](pass-002-verification.json) and the frozen commentary map. The internal state matches the frozen state. Both store and map validation returned ok. All 787 regions have structural evidence and partition the physical file into 29159 code and 233001 non-code bytes. [D2](d2/handoff.md) verified all five R1 IDs as static exits. [R2](redirect/r2/handoff.md) yielded editorial refinements and no new or revised leads. [Ledger](leads.json) has no pending proposal. No terminal rejection is needed because the unknown complement is empty.

[Editorial review](../commentary/editorial-audit.md) incorporated R2. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) confirm the maintained [source](../commentary/source/game.asm) rebuilt byte-identically. The 1613 reviewed units independently partition the image. The [reading copy](../commentary/reading-after.asm) matches the current source. [Limitations](../commentary/uncertainties.md) include the lower-confidence high clamp exit, unidentified resource fields and unconfirmed reachability. [Scenario samples](scenarios.json) cover 6464 code bytes and include assisted later stages, boss volley and staff roll. No claim of natural completion or exhaustive execution. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve eleven additional documents and omit six duplicate prior-round instruction files. No unaccounted Markdown. Metadata checked against [gameplay sources](gameplay.md). No archive or publication performed.
