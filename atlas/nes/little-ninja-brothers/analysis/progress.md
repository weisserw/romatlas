# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized state, SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa. No checkpoint or prior leads. Inspection and baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 99.70% (261378 / 262160 bytes classified; 782 bytes unknown).

Code 63042, data including image, text and header 198336. All 1388 annotations have evidence, 14 labels. Observed map code 8968 bytes. Static includes untested paths. Editorial review pending.

|8 KiB bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|2153|6039|0|
|PRG 1|0|8192|0|
|PRG 2|7323|866|3|
|PRG 3|6363|1827|2|
|PRG 4|7173|1019|0|
|PRG 5|2438|5754|0|
|PRG 6|0|8192|0|
|PRG 7|1046|7133|13|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|7401|791|0|
|PRG 11|6581|1563|48|
|PRG 12|7242|949|1|
|PRG 13|7854|303|35|
|PRG 14|2321|5856|15|
|PRG 15|5147|3036|9|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|7536|656|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

Physical unknown intervals (hex, end excluded) 05A2A–05A2C, 05D13–05D14, 0689B–0689D, 0FA16–0FA23, 178DF–178E0, 17C61–17C90, 189FB–189FC, 1B622–1B625, 1BFEE–1C00E, 1E001–1E010, 1E1F7–1E200, 367CF–36890, 368A2–36A71.

Independent traced opcode starts across accepted scenarios including the final Wiz probe 4580 cover 9455 instruction bytes. Title alone 1231 starts.

Inspection confirmed MMC3 mapper 4, NTSC debugger, 16-byte iNES header, 16 PRG and 16 CHR units of 8 KiB. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. Input SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa. [Internal state](state.json) map.validate passed, [export](../maps/current.json), [checkpoint](../maps/pass-001.json) SHA-256 9061791749539c916071d967df579da7182b4ae06338b1816681f487d2876171, [assembly](../generated/pass-001/game.asm). No prior leads. [Toolkit findings](toolkit-issues.md) one missing feature NES-01, no known bugs. CHR execution views potentially blocked. Initial full-list annotation process exited 143 before saving. [Build](d1/build.py) instead annotates isolated groups of 25 against the initially empty store, then renumbers and loads the combined map for validation. Historical first-pass helper only, do not run against current work.

### Structural basis

[Vector discovery](d1/roots.json) static-only budget 150, all 58 candidates independently included. IRQ $EC97 indirect resolved from $E284. Boot through $E282 after $F702 loads MMC3 slots 6/7 from $50/51 as 10,11. [Traversal](d1/scan.py) uses toolkit opcode lengths, physical offsets, fixed [null,null,14,15] and conditional paired [b,b+1,14,15] entry views. Observed contexts use actual slots. No assumption that all calls preserve all windows. $EC29 pops selector and PRG base, switches via $F71B, calls ($56) from doubled $8000 index then restores, so JSR $E2F7 is a tail service with two embedded bytes. Bank 6 includes three service targets selected by $63-$65 after sprite records. $E404 pops a return address to index inline words, $E41D/$E435/$E44D skip 2/2/4 operand bytes. Adjacent handler bodies, repeated target arrays, boundaries at first handler or following code/data, and coherent terminating flow support those dispatch blocks. Other indirect lists include sound $81DA/$8256, pair 4 $8A02/$99CB and pair 12 $856B/$8579 type then state selection. Inferred lengths describe structural word runs only, not selector domain. Constant branches and bounded lookups block false fallthrough at pair 2 $9462/$AE6C, pair 4 $963E/$9D6D, pair 12 $9E2E. Pair 10 object code includes apparent cross-version calls to $ACF4/$AD31/$B02D/$B9EC and others. Their literal targets conflict with live layout, so stopped those edges. Pair 12 has compatible collision handlers at those addresses. Do not assume bank changes or actual reachability. No rejected encodings or byte overlaps in retained traversal. Statically supported independent fragments include $D9C6/$D9F7 arithmetic width setup, pair 6 $B9EE duplicate cursor logic, and pair 10 $B7BD upload loop.

[Gap inspection](d1/gap.py) cross-checked physical boundaries and absolute operand bases against known code, shapes and repetition. Uniform runs, regular parameter groups, dictionary strings, packed graphics and script streams support data. Count generic regions only as non-code, exact semantic substructure not established. CHR includes English and command records as well as graphics. See [annotations](../maps/pass-001.json) for ranges, evidence and confidence. [Static checks](d1/verify.py) and [count method](d1/report.py). One tick of execution evidence does not establish an untested branch.

### Reproduction and redirect

[Gameplay notes](gameplay.md), [all ordered snapshot recipes](scenarios.json), [startup roots](d1/log), [scenario roots](d1/routes). Recreate snapshots by replaying ancestry, names session-local. Trace clear before each group, zero detail capacity, Instruction only, aggregate_dropped zero, detail drops intentional. Empty trace summaries mean tracing off for navigation. No frame budget stops. Opcode counts use unique physical context roots. Invalid probes walk and last excluded. The Wiz run finished after the annotation cutoff (through attack), adding 243 starts in existing code, so those retain Static where previously inferred. Normal Start/A route through title, RPG, choices, broadcast and password grid. Artificial shortcuts use clean ancestors, reasserted buttons. [ENDING](d1/credits.png), FULL and SOUND via password RAM as detailed in gameplay. Direct FF script exit could corrupt state. Selecting F2 at $B628+$85 with $EA=0 and $E4..6=35,00,05 from skip yielded [overworld](d1/late.png). Overworld $AD3C loop rewrites $1F, so for transitions restore explore, release buttons, step one operation to $AD3C, SP FF in [10,11,14,15], write $1E/$1F, set PC $8120 (frame wait then reload $1F and tail dispatch). $11/2 yielded [action](d1/fight.png), $2B/2 had bad tiles, $2C/5 [shop](d1/chat.png), $2D/5 [hotel](d1/palaceview.png). $22/5 through directory index $25 produced [Wiz battle](d1/wiz.png) and [damage](d1/wizfight.png). No natural late-route or full credits claim. Further menu permutations have little bearing on remaining fragments.

Redirect priority is the CHR tagged sequences. Inspect $E6E9-$E754, $E641, $F582 and $F6BD for the three-byte directory and page translation to $0600. Repeated $16 prefixes at $367CF, $36827 and $368A2 precede apparent bank 2 utility calls. Exact directory linkage, run placement and payload boundaries need investigation, not ordinary PRG views. Second, test residual PRG tails as shifted copies using adjacent matching control paths. $1BFEE follows a nearly identical branch chain with target displacement $20, $1E001 resembles $16004, $17C61 looks like a truncated loop preceding text, $FA16 follows duplicated cursor routines. Distinguish partial operands from complete contracts. Isolated returns, $1B622 jump and short gaps still lack convincing boundary or predecessor evidence. No evidence of deadness inferred. Redirect can compare alternate copies, including similar small constant data, and localize unresolved bytes.

## Round 1 — commentary active

Input pass-001 verified. No lead IDs consumed or produced in disassembly. Redirect candidates recorded above.

Round 1 commentary completed on pass-001 after a second readability revision. [Scope and review](../commentary/progress.md) cover 1,401 regions and 2,603 units. [Verification](../commentary/verification.json) byte-identical, reading copy refreshed, frozen inputs unchanged. No lead IDs consumed or produced. NES-01 remains a potential constraint. Final editorial acceptance pending.

## Round 1 — redirect active

Input pass-001 and [commentary questions](../commentary/uncertainties.md). No earlier redirect attempts.

### Redirect-001 handoff • pass-001 unchanged

[Lead list](leads.json), [ledger](redirect/r1/ledger.md), [RAM listings](redirect/r1/programs.txt), [attempt history](redirect/r1/recovery.md). No map edits or accepted new bytes. Same 782 unknown across 13 intervals as above. Nine ready IDs propose up to 779 bytes plus review of existing eight-byte overlap. R1-upload 656 CHR storage bytes (12 tags and 644 uploaded 6502 program bytes, distinguish explicitly from generic non-code, no direct PRG view). R1-amount and R1-default 2 each, R1-suffix 13, R1-loop 47, R1-relocated 32, R1-fixed 24, R1-stub 3. Review each independently. R1-phase reviews 092C3–092CB currently Code against new selector constraints. R1-returns holds 05D13, 178DF, 189FB (one each) pending discriminating entry or counterpart. Pair 10 literal conflicts lack a mixed bank contract.

[Gameplay](gameplay.md), [routes](scenarios.json). Nine R1 captures. Aggregate drops zero, capacity zero on purpose. Across redirect/r1/*.json prg arrays 4642 distinct PRG starts, all in the d1 traversal, 2262 additional versus d1 accepted observations. These files retain physical offsets only for PRG. Replay with full contexts if promoting execution provenance. 32 artificial RAM roots retained separately for soundcheck. No new execution in PRG gaps or phase overlap. Field Meeting reached Popping announcement, closing route reached two-character pose. No contest or full credit roll claim. [Toolkit report](toolkit-issues.md) one missing feature NES-01 for uploaded execution views, no bugs or new findings. Disk 22 GiB free, scratch 2.3 MiB. No cleanup performed.

## Round 2 — disassembly active

Input pass-001, nine ready R1 proposals above. R1-returns held.

## Pass-002 disassembly — incomplete

[Independent evidence and decisions](d2/results.md), [lead history](leads.json). Verified R1-upload, R1-amount, R1-default, R1-suffix, R1-loop, R1-relocated, R1-fixed, R1-stub and R1-phase. Net 779 newly classified. Eight phase lookup bytes changed from Static Code to Data. CHR Data includes 644 newly identified uploaded 6502 bytes plus existing $23 RTS. See [RAM listings](redirect/r1/programs.txt). [Toolkit report](toolkit-issues.md) NES-01 still prevents uploaded CPU views. No new findings. R1-returns blocked pending an independent return contract. Minus-one dispatch candidates failed. Preserve unknown and revisit only with changed reasoning or evidence.

[State](state.json) map.validate passed, [export](../maps/current.json) equals [checkpoint](../maps/pass-002.json) SHA-256 c5ef18a4f403f7e4eaa2a71dc1e9fef8d964b06f00ef98b0919aea51058bff9b. [Verification](pass-002-verification.json) byte-identical [assembly](../generated/pass-002/game.asm) ROM SHA-256 d1ac260d9b0084469da292a42f06a49ec9042f80be85ad6d8909daa15828aaaa. [Routes](scenarios.json) reused, including R1 sound and ending captures. Below trace counts are d1 only. R1 PRG roots retained separately as in redirect-001. Free 22 GiB, scratch 2.8 MiB. Next commentary review phase table, new tail/default entries, residue and upload labels. No changes to commentary this pass.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Code 63039, data including image, text and header 199118. All 1429 annotations have evidence, 49 labels. Observed map code 8968 bytes. Static includes untested paths. Editorial review pending.

|8 KiB bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|2153|6039|0|
|PRG 1|0|8192|0|
|PRG 2|7323|868|1|
|PRG 3|6365|1827|0|
|PRG 4|7165|1027|0|
|PRG 5|2438|5754|0|
|PRG 6|0|8192|0|
|PRG 7|1046|7146|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|7401|791|0|
|PRG 11|6581|1610|1|
|PRG 12|7242|949|1|
|PRG 13|7857|335|0|
|PRG 14|2321|5871|0|
|PRG 15|5147|3045|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

Physical unknown intervals (hex, end excluded) 05D13–05D14, 178DF–178E0, 189FB–189FC.

Independent traced opcode starts across accepted scenarios including the final Wiz probe 4580 cover 9455 instruction bytes. Title alone 1231 starts.


## Round 2 — commentary active

Input pass-002. Carry prior work by physical range, including affected dependencies.

Round 2 commentary [handoff](../commentary/progress.md) on unchanged pass-002, no lead IDs consumed or produced. 1,432 regions and 2,643 units reviewed including embedded instructions, [verification](../commentary/verification.json) byte-identical and reading copy refreshed. Prior tree retained in round-1/commentary. NES-01 persists.

## Round 2 — redirect active

Input pass-002. Review R1-returns and [remaining questions](../commentary/uncertainties.md), including the distinction between a return with a supported contract and an isolated possible remnant.

## Round 2 redirect • redirect-002 handoff

Input maps/pass-002.json unchanged. [Review](redirect/r2/review.md), [results](redirect/r2/mixed.txt), [lead list](leads.json). R2-mixed ready, proposed context correction for 4570 existing code bytes and handler 18, no new classified bytes accepted or proposed. Service 14 selects [10,13,14,15]. Artificial Field Meeting captured 616 lower-bank starts in that window, upper targets Static. R1-returns remains blocked after comparing indirect constructions and 71 control counterparts. 262157/262160 classified, exact singleton gaps 05D13, 178DF, 189FB. NES-01 persists, no new toolkit findings. No editorial acceptance. Return to disassembly for mixed window review.

## Round 3 — disassembly active

Input pass-002. R2-mixed ready. R1-returns remains held on unchanged evidence.

## Pass-003 disassembly • incomplete

[R2-mixed verified](d3/results.md) on pass-002. Added [10,13,14,15] for 4580 existing code bytes, retained 1414 paired uses and recorded handler 18. Reused [routes](scenarios.json), 616 lower starts confirmed on artificial run2, upper targets Static. No new gameplay inputs. [Lead history](leads.json). R1-returns blocked at physical 05D13, 178DF, 189FB inclusive singletons. No supported direct or split exit or displaced origin. Commentary should revisit service 14, PlayerObjectHandlers, the 14 transfers including both $A115 names and affected dependencies.

map.validate, save and export succeeded. [Checkpoint](../maps/pass-003.json) matches current.json, SHA-256 bbc0708c060cf7c43775fc670c031862f4f35aec78fe43d91c0d0debf089b8cc. [Verification](pass-003-verification.json) byte-identical. [Toolkit issues](toolkit-issues.md) NES-01 missing uploaded CPU views persists, no new findings or checkpoint blockers.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Code 63039, data including image, text and header 199118. All 1463 annotations have evidence, 50 labels. Observed map code 8968 bytes. Static includes untested paths. Editorial review pending.

|8 KiB bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|2153|6039|0|
|PRG 1|0|8192|0|
|PRG 2|7323|868|1|
|PRG 3|6365|1827|0|
|PRG 4|7165|1027|0|
|PRG 5|2438|5754|0|
|PRG 6|0|8192|0|
|PRG 7|1046|7146|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|7401|791|0|
|PRG 11|6581|1610|1|
|PRG 12|7242|949|1|
|PRG 13|7857|335|0|
|PRG 14|2321|5871|0|
|PRG 15|5147|3045|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|



## Round 3 — commentary active

Input pass-003, corrected mixed views. Update callers, dependencies and table references.

Round 3 commentary [handoff](../commentary/progress.md) on unchanged pass-003. 1,466 regions and 2,650 units reviewed, 14 cross-slot transfers and handler 18 updated. [Verification](../commentary/verification.json) byte-identical and reading copy refreshed. Prior tree in round-2/commentary. No lead IDs produced or consumed. NES-01 persists.

## Round 3 — redirect active

Input pass-003. Assess changed evidence against R1-returns and prior [review](redirect/r2/review.md), plus current [uncertainties](../commentary/uncertainties.md).

## Round 3 redirect • incomplete

Pass-003 bbc0708c unchanged. [Review and ledger](redirect/r3/review.md), [all-view check](redirect/r3/results-final.txt), [leads](leads.json). R1-returns updated, blocked. No ready leads or new proposals, zero accepted. 262157/262160 classified. File 05D13, 178DF, 189FB remain one byte each. Removed R2 same-pair filter. Sole apparent branch selects bank 12 at 19D13. Reviewed [milestones](scenarios.json), no new runs, credits unconfirmed. [Toolkit report](toolkit-issues.md) one missing feature NES-01 for uploaded CPU views, no new findings or redirect blockers. Disk 22 GiB free, scratch 3.6 MiB. No map or source edits. Pending coordinator review, no editorial acceptance.

## Round 3 — coordinator rejection review and final editorial acceptance pending

Inspected [R3 check and results](redirect/r3/review.md), [R2 peer edges](redirect/r2/results.txt), [stack test](d2/check.py), [trampolines](redirect/r1/compare.txt) and the three source boundaries in pass-003. The only matching relative branch at 19D0D resolves in bank 12 at 19D13. The menu JMP at 05D10 already hands control to BlankDisplay and the wait service. The transient bank 2 upper view in the fixed routines adds no matching control alias. At 178DF the counterpart at 1794B has its own incoming BEQ while BMI at 178E3 chooses queue termination at 178DC. Service 14 makes the upper bank 13 there for its mixed paths. At 189FB the final store returns independently and the state list enters the next byte. The word at 14020 names a bank 10 service. None of these observations rules out all computed transfers. The 71 known JMP/RTS peers reflect discovery bias. They neither require an appended RTS nor establish filler. The accepted JMP stub at 1B622 has a specific replicated slot effect. These one-byte candidates have no similarly discriminating evidence, even allowing uncalled routines. No new construction, counterexample to prior reasoning or representative gameplay shortcut promises a useful distinction. Accept terminal incomplete after editorial checks. R1-returns stays unresolved, with no ready lead. No change to classification.

## Terminal handoff • pass-003 • classification incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

The percentage rounds up. The [internal state](state.json) and [current map](../maps/current.json) agree on 63,039 PRG Code bytes and 199,118 bytes of stored data, images, text and header. These storage counts include 645 embedded 6502 bytes in CHR with local assembly and distinct RAM execution evidence. The three singletons are file $05D13 (bank 2), $178DF (bank 11), $189FB (bank 12). [Lead history](leads.json) has ten verified proposals and no ready proposals. R1-returns remains unresolved on the [rejection evidence](redirect/r3/review.md) and coordinator review above. Reopen on a new indirect transfer or stack construction, a discriminating copy or equivalent independent evidence for a specific byte. The [scenario history](scenarios.json) includes debugger-assisted progress through the ending pose, without confirmation of full credits.

[Pass-003](../maps/pass-003.json) bbc0708c060cf7c43775fc670c031862f4f35aec78fe43d91c0d0debf089b8cc [verified](pass-003-verification.json) byte-identical. [Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed across 1,466 regions and 2,659 units, including boundary explanations for the three unknown bytes. [Reading copy](../commentary/reading-after.asm) refreshed from [source](../commentary/source/game.asm) 12b85c0caadf394171705093e135b8d463def5f8c70676564bfe522613c879aa. The final scene directory refinement concerns bank 4 and introduces no candidate for the three other banks. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no confirmed or suspected bugs. The limitation on exporting uploaded CPU views does not prevent the local handoff.

[Document selection](../archive-options.json) preserves twelve additional analysis and prior commentary documents. Two duplicate first-pass drafts are reproduced in this log, and six old instruction copies are excluded. [Handoff checks](verify_handoff.py) validate the maps, hashes, unknown complement, reading copy and document selection. Disk 22 GiB free, scratch 3.6 MiB. No archive, publication or cleanup performed.

## Round 4 disassembly handoff • pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural proof exception only for the exact remaining physical complement. [Pass-003 state](d4/input.json) matched the checkpoint regions and the ROM hash. Its gaps in decimal offset and length were exactly [[23827,1],[96479,1],[100859,1]], including the header in file offsets. [Application](d4/apply.py) added three unlabeled Manual Data regions with confidence 0 via map.annotate, leaving all prior regions intact. The classification count includes these three exceptions. Independent structural evidence still covers 262157 bytes.

|File offset|PRG bank|Prior ambiguity|
|---|---:|---|
|$05D13|2|Preceding JMP transfers elsewhere. The apparent branch resolves to bank 12.|
|$178DF|11|The peer RTS has its own incoming branch. The nearby BMI targets $178DC.|
|$189FB|12|The store path already returns and the next state enters one byte later.|

Each byte could decode as RTS. Meaning remains unknown. The [prior rejection](redirect/r3/review.md) stands and [R1-returns](leads.json) remains blocked as a structural inference. No leads attempted or reopened, no gameplay, patches, new execution or reachability claims. The user exception closes only the map gaps. [Toolkit report](toolkit-issues.md) retains NES-01 with no new issue.

The internal state, current portable map and [pass-004](../maps/pass-004.json) validated against the ROM. [Verification](pass-004-verification.json) confirmed a byte-identical rebuild, map SHA-256 6bc923c0a5ed4788e8c69ae5833f114ae1c1579718a2978a0d9442da1025921c. Storage totals are 63039 Code and 199121 other classified bytes. Commentary and editorial verification for this checkpoint remain separate.

|Physical bank|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|2153|6039|0|
|PRG 1|0|8192|0|
|PRG 2|7323|869|0|
|PRG 3|6365|1827|0|
|PRG 4|7165|1027|0|
|PRG 5|2438|5754|0|
|PRG 6|0|8192|0|
|PRG 7|1046|7146|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|7401|791|0|
|PRG 11|6581|1611|0|
|PRG 12|7242|950|0|
|PRG 13|7857|335|0|
|PRG 14|2321|5871|0|
|PRG 15|5147|3045|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

## Round 4 commentary handoff

[Commentary](../commentary/progress.md) reviewed all 1,466 regions in 2,659 units. [Source](../commentary/source/game.asm) 2e04878b [rebuilt byte-identically](../commentary/verification.json). No deferred ranges or new leads.

## Round 4 redirect closed

[Current map](../maps/current.json) matches [pass-004](../maps/pass-004.json) 6bc923c0 byte for byte. All 262,160 bytes are covered, zero unknown. The three user-authorized one-byte Manual Data exceptions at physical $05D13, $178DF and $189FB remain [ambiguous](../commentary/uncertainties.md). The [completed rejection review](redirect/r3/review.md) still applies. The apparent branch selects another bank, the peer return has its own branch, and the release path already returns. No new evidence distinguishes retained returns from residual bytes.

[R1-returns](leads.json) remains blocked. No leads reopened, attempted or ready, no classification changes and no new execution claims. Final editorial review and coordinator acceptance remain pending.

## Round 4 terminal handoff • pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [saved state](state.json), [portable map](../maps/current.json), [checkpoint](../maps/pass-004.json) and frozen commentary baseline agree. The only additions since pass-003 are the user-authorized Manual Data exceptions [[23827,1],[96479,1],[100859,1]]. These cover three ambiguous bytes with unknown meaning. The other 262,157 bytes have structural evidence. [Retained conclusions](investigation.md) preserve the distinction. No lead changed and no redirect research resumed.

[Checkpoint verification](pass-004-verification.json) and [strict editorial audit](../commentary/audit.json) both passed byte-identically against the unchanged ROM. The [current reading copy](../commentary/reading-after.asm) matches [source](../commentary/source/game.asm). All 1,466 regions and 2,659 units passed [final review](../commentary/editorial-audit.md). The [toolkit report](toolkit-issues.md) retains one missing feature, NES-01, for uploaded CPU views. No new issue or handoff blocker.

[Handoff checks](verify_pass004.py) validate the exact delta, hashes, full inventory and [document selection](../archive-options.json). The selection retains 15 additional final documents and omits nine old instruction copies and two drafts already preserved in this log. It also records the fallback and preserves the [checked game profile](gameplay.md). Disk 22 GiB free and scratch 3.6 MiB. Ready for archive under the authorized exception. No archive, publication, toolkit change or workspace cleanup performed.
