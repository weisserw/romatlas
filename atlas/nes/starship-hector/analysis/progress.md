# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized workspace, no prior checkpoint or leads. Baseline pending.


## Round 1 disassembly | pass-001 | incomplete

ROM classification: 99.99% (131078 / 131088 bytes classified; 10 bytes unknown).

Physical file offsets include the 16-byte iNES header (Data). Counts below group Text and Image with Data. Observed is the subset of Code with instruction coverage plus contextual fetch evidence.

| 8 KiB PRG | Code | Data | Unknown | Observed bytes |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 2503 | 5689 | 0 | 1340 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 1498 | 6693 | 1 | 638 |
| 13 | 5688 | 2502 | 2 | 833 |
| 14 | 5579 | 2606 | 7 | 1437 |
| 15 | 6986 | 1206 | 0 | 3260 |

22,254 code bytes and 108,824 data bytes including header. All 827 regions have evidence, 54 labeled. Editorial review pending. Of 10,360 classified instruction starts, 3,624 were sampled (7,508 bytes, 5359 also sampled without RAM edits). No inherited leads to test. See [scenarios](scenarios.json), [gameplay](gameplay.md) and [R1 investigation](investigation.md). Main gains came from normal and RAM-assisted History 1–6, timed modes, final boss, clear and staff scenes, plus static dispatch closure. Unknown physical intervals in hex, end exclusive, are 19703–19704, 1AF6A–1AF6B, 1B082–1B083, 1C2BE–1C2C1, 1D549–1D54C and 1D848–1D849. Review the two short jumps and four isolated possible returns.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate and stock validation passed. [Map](../maps/pass-001.json), current export and [state](state.json) SHA256 498beaec59075cf61c0ed236672067f9ba557bf5fddf1ba179e0ab6707243cb0. [Assembly](../generated/pass-001/game.asm) verified against unchanged ROM SHA256 0baca9bef3ce3c1a73876741934ed88e751a88e02be43963449a6fba07e97a92. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Current checkpoint pass-001a

Evidence correction only. The $4010..$B00F Image has six stage sets plus title selector 6 (F31D LDY #6, D8C1 via D8A9/B9 selects pair 2 at $A000). [Corrected map](../maps/pass-001a.json), current export and state now share SHA256 a0e0da3e7f66094326dff61d8241a8dcb3304f5267726522140bd2acd9687a26. Internal and stock validation passed, [assembly](../generated/pass-001a/game.asm) [verified identical](pass-001a-verification.json). Counts unchanged.

ROM classification: 99.99% (131078 / 131088 bytes classified; 10 bytes unknown).

## Round 1 — commentary active
Input pass-001a. Disassembly consumed no leads and left six structural questions in investigation.md. Coordinator checked counts, export hash and verification, reported percentage before commentary.

## Round 1 commentary handoff

[Current-source review](../commentary/progress.md) complete for pass-001a. All 833 entries reviewed, including the six unchanged unknown ranges. [Reading copy](../commentary/reading-after.asm) refreshed and [rebuild](../commentary/verification.json) byte-identical. Source examples and review scope are in commentary/progress.md. [Redirect question](../commentary/uncertainties.md) includes the apparent two-byte timer table inside a code region. No map change. Final editorial audit pending. No toolkit issues found.

## Round 1 — redirect active
Input pass-001a and verified round 1 commentary. Coordinator checked sprite grid clipping and cell/palette decoding in reading-after.asm, including skipped attributes, coordinate extensions, inclusive run counts and palette duration. No material readability gaps found in samples. Investigate six gaps and timer question.

## Round 1 redirect handoff, pass-001a

[Contracts review](redirect/r1-contracts/review.md) compares local exits and indexed consumers with stack-dispatch lists and contextual starts. [Leads](leads.json) combine two three-byte ground tails and a two-byte timer correction. No annotations changed. Ten bytes unknown at input, four isolated possible returns would remain if accepted. Prior legal-decode barrier reassessed using independently bounded repeated helper transfers. See review for singleton counterexamples and exact ledger. No unfinished experiments.

## Round 2 — disassembly active
Input pass-001a. Independently verify the three ready r1-contracts leads. Preserve prior source and review.

## Round 2 disassembly | pass-002 | incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

Rounded from 99.99695%. Internal store has 22,258 code and 108,826 data bytes including 16 header bytes. All 830 regions have evidence, 57 labeled. Observed code stays at 7,508 bytes including RAM-assisted scenarios. Static edits only.

| 8 KiB PRG | Code | Data | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| 0–9 and 11 each | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 2503 | 5689 | 8192 | 0 | 1340 |
| 12 | 1498 | 6693 | 8191 | 1 | 638 |
| 13 | 5688 | 2502 | 8190 | 2 | 833 |
| 14 | 5583 | 2608 | 8191 | 1 | 1437 |
| 15 | 6986 | 1206 | 8192 | 0 | 3260 |

[Independent ROM checks](r2verify.py) and [redirect references](redirect/r1-contracts/review.md) support all three ready [leads](leads.json). Physical hex ends inclusive. EA4C stacks target minus one, leaving the outer return for the helper RTS. Both tails preserve slot X and need no accumulator value. Neither has confirmed selection. Their helper bodies and neighboring handlers are already classified.

- ground-release verified. $1C2BE..$1C2C0 Static Code. B569+2*type gives C25F for $18..1A, then C2F6/C2FA. Five bases pack exactly C29F..C2AD. C2FF calls C2B1. An extra triplet lacks a sixth load and would exactly duplicate C332 release to E9D3 ($0330,X cleared). Fixed [null,null,14,15].
- ground-clock verified. $1D549..$1D54B Static Code. Type $39 enters D503, D527 calls BB83 and D536 exits to BB9B. Four branch destinations begin at D53C with five-byte stride. A literal here would duplicate C349 reset to the very same slot clock helper ($036C,X). Requires [12,13,14,15].
- last-minutes verified. $1DED1..$1DED2 corrected from Code to Static Data. DEBD/DEBF branch either way, DEC3 independently called. ORA has no separate entry and DEC3 immediately replaces A. DEEB reads DEC0,Y with Y=1,2 preserved through both carries (demo zero, F617 rejects 3, DED3 skips zero). Values 1,4 fit the tested mode durations. Fixed bank 14.

Reused [progression evidence](scenarios.json) through all six histories, both competitions, boss, ending and staff. No fresh execution or edits to RAM. These routes offer no specific test for isolated-returns. Single $60 bytes remain unknown at physical $19703, $1AF6A, $1B082 and $1D848. Prior [comparison](redirect/r1-contracts/review.md) distinguishes separately targeted sibling returns from ambiguous slack. Reopen only with discriminating evidence such as a distinct exit path or independently established layout.

Internal and stock validation passed. [State](state.json), current export and [checkpoint map](../maps/pass-002.json) SHA256 49e249788736f4e1cda60a2e311728622348b0475747b0ee7bf8da361104df57. [Assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 20 GiB, scratch 188 KiB. Next review the current source including both new tails and replace the prior ORA discussion in commentary.

## Round 2 — commentary active
Input pass-002 after ground-release, ground-clock and last-minutes verified. Coordinator confirmed current map hash, counts and rebuild report. Percentage reported with four unknowns.

## Round 2 commentary handoff

[Pass-002 review](../commentary/progress.md) complete across 834 entries, 1,258 units and 10,361 instructions. Preserved [round one](round-1/commentary/progress.md). Both ground tails and timed-mode constants now documented with consumers. [Verified rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Four [singletons](../commentary/uncertainties.md) still ambiguous. No new structural proposals. Map unchanged, final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect active
Input pass-002. Coordinator checked reading copy for both ground tails, slot dispatch, timer bias and expiry, packed horizontal spawn coordinates and bank changes. Verification hash matches. Review isolated-returns against current evidence.

## Round 2 redirect handoff | pass-002 | incomplete

[Rejection review](redirect/r2-stack/review.md) and [results](redirect/r2-stack/results.txt) check constructed stack entries, the alternate D838 bank mapping and local alignment against accepted exits. No supported distinction between RTS and spare byte at physical $19703, $1AF6A, $1B082, $1D848. Exact state and map unchanged, 131084 / 131088 classified. Zero bytes proposed or accepted. [Leads](leads.json) updated, none ready. No unfinished investigation or specific runtime discriminator. [Progression](scenarios.json) through staff roll reused. Current-source commentary verified, final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Coordinator review required before terminal decision.

## Coordinator rejection review — pass-002

Accepted the [round 2 rejection review](redirect/r2-stack/review.md) against the [stack and alias results](redirect/r2-stack/results.txt), [direct and indexed tests](redirect/r1-contracts/repeated.txt), ROM neighborhoods and reading copy. At 96F3 the unconditional transfer already resets motion. AF5A follows the late-phase return and the patch reader selects another bank. B072 is the encoded predecessor of B073 under the high/low pushes and RTS, unlike two independently targeted exits at D15C/D15D. D838 has neither the clear loops' exit path nor a supporting low-slot read, since the indexed ground collision code uses pair six. Alignment fails as a common rule and isolated 60s between code blocks do not form a non-code run. The accepted tails encode specific related slot operations, a distinction absent here. Neither forcing a return nor requiring natural execution would resolve this. No actionable corrected inference remains. Terminal structural outcome incomplete. Proceed to final current-source editorial acceptance.

## Terminal handoff — pass-002, classification incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

The rounded percentage includes 22,258 code and 108,826 data bytes. The four isolated bytes at physical $19703, $1AF6A, $1B082 and $1D848 remain unknown. The [lead record](leads.json) retains isolated-returns for reassessment if distinguishing evidence appears. No ready leads after [rejection review](redirect/r2-stack/review.md). Ground-release, ground-clock and last-minutes are verified. No pending phase work.

Internal store and portable map validation passed. State, export, [checkpoint](pass-002-verification.json) and frozen commentary inputs agree. The [editorial audit](../commentary/audit.json) passed for 834 regions and 1,264 units. [Commentary handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json) checked against source SHA256 aa8804b86b1145ea71a1960f2b0a3e30ec8af16d7cef74ebe61fad2e77b8ab8b. Both checkpoint and annotated source rebuilt byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both redirect reviews and prior commentary findings. Only the three duplicated round-one instruction files are explicitly omitted. All additional Markdown accounted for. [US edition evidence](gameplay.md) checked. No archive, cleanup or publication performed. Free 20 GiB, scratch 6 MiB.

## Round 3 disassembly | pass-003 | complete under the user-authorized batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Evidence supports 131084 physical bytes (22258 Code and 108826 Data including Image, Text and the 16-byte header). Four additional bytes count solely under the user's exception to structural proof, bringing mapped Data to 108830. Observed Code remains 7508 bytes including assisted play. All 830 earlier regions are unchanged. The 834 resulting regions have rationale entries and 57 labels.

| Physical PRG bank | Code | Evidence-backed Data | Manual Data | Unknown | Observed Code |
|---|---:|---:|---:|---:|---:|
| 0–9 and 11 each | 0 | 8192 | 0 | 0 | 0 |
| 10 | 2503 | 5689 | 0 | 0 | 1340 |
| 12 | 1498 | 6693 | 1 | 0 | 638 |
| 13 | 5688 | 2502 | 2 | 0 | 833 |
| 14 | 5583 | 2608 | 1 | 0 | 1437 |
| 15 | 6986 | 1206 | 0 | 0 | 3260 |

The restored state, export and [pass-002](../maps/pass-002.json) matched before editing. Byte occupancy and sorted intervals independently yielded exactly the authorized physical complement `[[104195,1],[110442,1],[110722,1],[120904,1]]` including header in the offset origin. Four bytes fall within the ten-byte limit. Applied only four unlabeled generic Data annotations via map.annotate, Manual provenance with zero structural confidence. Each $60 has unknown meaning and could encode RTS or be spare. No claim of execution, padding or use.

| Physical hex | CPU address | Effective PRG slots |
|---|---|---|
| $19703 | $96F3 | [12,13,14,15] |
| $1AF6A | $AF5A | [12,13,14,15] |
| $1B082 | $B072 | [12,13,14,15] |
| $1D848 | $D838 | [null,null,14,15], also $9838 under [14,15,14,15] |

Reused the [stack and alias review](redirect/r2-stack/review.md) and [progression through staff roll](scenarios.json). No new experiments. The [isolated-returns lead](leads.json) remains structurally blocked because no distinct exit or layout separates these possibilities. Reopen only on discriminating evidence. Ground-release, ground-clock and last-minutes remain verified.

Internal and stock validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) share SHA256 f83e5e11bfeb05c6f7701e3b932a5660287a28d592e819621bbb5e9e57b34367. [Assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) against unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 20 GiB, prior scratch 6 MiB. Current-source commentary review passes to the next phase.

## Round 3 commentary handoff on pass-003

[Current-source readability](../commentary/progress.md) complete across 834 reviewed regions and 1,264 units. Preserved [round 2](round-2/commentary/) and checked all carried ranges. [Reading copy](../commentary/reading-after.asm) lines 7004 and 13992 connect the skipped $60 with stacked air dispatch. Line 16573 shows bank selection and page offset arithmetic. All four exceptional bytes retain [unknown meanings](../commentary/uncertainties.md). No deferred ranges. [Fresh verification](../commentary/verification.json) byte-identical and reading copy refreshed. Final editorial acceptance pending.

## Round 3 redirect closure | pass-003

Verified the ROM digest, all 830 unchanged pass-002 regions and contiguous coverage of [pass-003](../maps/pass-003.json) against state and current export. Unknown complement is empty. Of 131088 bytes, 131084 have structural support. Only physical $19703, $1AF6A, $1B082 and $1D848 count by user exception as Manual Data of unknown meaning. Redirect proposed and accepted zero further bytes.

The [rejection review](redirect/r2-stack/review.md) still applies. [Stack and alias results](redirect/r2-stack/results.txt) and [current source](../commentary/reading-after.asm) show the motion transfer and late phases bypass the first two bytes, stacked $B072 enters $B073, and the indexed $9838 read uses pair six. These paths leave a separate RTS and spare storage indistinguishable. [Leads](leads.json) unchanged, none added or updated. Three verified, isolated-returns structurally blocked pending an independent path or layout, none ready. Reused [scenarios](scenarios.json) through the staff roll without new experiments. Ready for final editorial acceptance.

## Round 3 terminal handoff | pass-003 | accepted under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Evidence supports 131084 bytes. Only the four singletons at physical offsets 104195, 110442, 110722 and 120904 count by explicit user authorization as Manual Data. The [prior review](redirect/r2-stack/review.md) still leaves RTS versus spare byte unresolved. See [retained conclusions](investigation.md) and [lead history](leads.json). No new lead or outstanding phase work.

Confirmed the four additions against pass-002 and all prior regions unchanged. Store and portable map validation passed. The [checkpoint](pass-003-verification.json) and [commentary](../commentary/verification.json) both rebuilt byte-identically. Frozen inputs match the [map](../maps/current.json). All 834 review entries match its physical inventory and metadata. Checked the [reading copy](../commentary/reading-after.asm) for packed coordinate carry and cursor commit, banked page offsets, stacked air and ground continuations, timer expiry and both vector axes. Confirmed the revised phase-two skip and WorkHi store explanations. No address-derived names found. [Strict editorial audit](../commentary/audit.json) passed again with 1264 units, assembly SHA256 52c3fef7bab45f562a21fc100675ec52f3a6ab4174489687c1388b49a4fce62c. [Commentary handoff](../commentary/progress.md) records the remaining uncertainties.

Checked scripts/archive.py selection and [archive options](../archive-options.json). Six additional findings and handoff documents selected, six byte-identical instruction duplicates omitted, no unaccounted Markdown. Preserved the [US game profile](gameplay.md) and recorded the exception. No archive, cleanup, publication or toolkit changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 20 GiB, prior scratch 6 MiB.
