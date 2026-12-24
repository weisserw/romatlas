# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect-001

[Ledger](redirect/r1/ledger.md) reviews all thirteen residuals of pass-001. [Attempts](redirect/r1/recovery.md) record capture collision, stopped processes and revised routes. [Scenarios](scenarios.json) cover Field Meeting announcement, closing pose and RAM fetches at the sound-test entry. [Leads](leads.json) contains nine ready leads and one grouped hold. Strongest new constraints are directory-derived source origins, shared RAM tails, computed effective refill indices, shifted PRG fragments and the phase-conditioned action records. No remaining actionable batch deferred to further research. Avoid replay of these experiments on unchanged premises.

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

## Pass-004 retained conclusion

[Final editorial audit](../commentary/audit.json) and fresh byte-identical verification passed. The three singleton assignments above complete map coverage by explicit user exception. Structural evidence covers 262,157 bytes. The three Manual assignments leave the RTS question unresolved. No new reachability evidence or changed interpretation of [R1-returns](redirect/r3/review.md) follows from the rebuild.
