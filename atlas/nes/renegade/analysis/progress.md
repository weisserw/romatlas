# Disassembly progress

Renegade reached terminal incomplete at pass-002. See the final handoff below. The entries that follow record each phase in order.

## Round 1 · disassembly active

Input is the initialized mapper 2 workspace, no baseline, checkpoint or incoming leads.

## Pass 001 · Renegade · incomplete

ROM classification: 99.85% (130889 / 131088 bytes classified; 199 bytes unknown).

|PRG 8 KiB|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8183|8183|9|
|4|0|8192|8192|0|
|5|0|8160|8160|32|
|6|0|8192|8192|0|
|7|0|8037|8037|155|
|8|1042|7150|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|1322|6870|8192|0|
|12|6744|1446|8190|2|
|13|5691|2501|8192|0|
|14|6700|1491|8191|1|
|15|4573|3619|8192|0|

26072 code bytes across 12726 instructions and 104817 non-code including the header. 920 annotated regions have evidence. Observed opcode coverage is 4463 distinct starts covering 9053 instruction bytes in sampled windows including edited states. No editorial audit yet.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document menu choices, subway, waterfront, highway, alley, warehouse approach, final boss and credits. No incoming leads. Static evidence from vectors, selector consumers, transfer catalog and local routine contracts. [Investigation](investigation.md) gives physical gaps and tests.

Baseline verified once. Internal validation, save and export succeeded. [pass-001 verification](pass-001-verification.json) validated the [map](../maps/pass-001.json) and rebuilt [game.asm](../generated/pass-001/game.asm) byte-identically to SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Map SHA-256 8075588796e8ba4ec776adec8932b60e69f0e6d7f9071e4b97d9218266c95431. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Unknown physical intervals, half-open hex, are 8000–8009, BFF0–C010, F724–F7BF, 18DF3–18DF5 and 1C32E–1C32F. See investigation for duplicated page tails and alternate-entry tests. Next phase is full current-source commentary.

## Round 1 · commentary active

Disassembly handed off pass-001, verified byte-identical. No lead IDs consumed or produced. Five gaps carried to commentary and redirect.

## Round 1 · commentary handoff

Input and output structural checkpoint pass-001. ROM classification: 99.85% (130889 / 131088 bytes classified; 199 bytes unknown). No lead IDs consumed or issued. [Commentary progress](../commentary/progress.md) covers all classified source, 925 entries including five explained unknowns, and 593 distinct reviewed units. [Verification](../commentary/verification.json) is byte-identical to input SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. [Reading copy](../commentary/reading-after.asm) refreshed. Editorial acceptance still pending.

[Redirect questions](../commentary/uncertainties.md) supplement the [investigation](investigation.md). StreamActorTiles queues 22 tiles from page two CPU $BE80. The fixed loader's explicit count bounds that run to physical BE90–BFF0, directly before the copied page tail. Compare the live StaggerActor page split at BFF5 and the preceding LandingSettings with the unknown copy. Other gaps remain the duplicated service jumps, page-three loader and two possible alternate entries.

## Round 1 · redirect active

Input pass-001 with verified current commentary. No incoming IDs. Investigate the five gaps and commentary questions.

## Round 1 · redirect handoff

Input and output pass-001 unchanged, 130889 / 131088 classified, 199 unknown. Same bank counts, verification and execution coverage as above. [Investigation and rejection review](redirect/r1/review.md) compared copy boundaries, switched targets, handler register liveness and exit patterns. [Leads](leads.json) added R1-01 through R1-04 ready, 198 Static Data bytes proposed and zero accepted in redirect. R1-05 blocked at 1C32E–1C32F, one ambiguous RTS-like byte. Next is independent disassembly review. Correct projectile search commentary in the next readability pass. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · disassembly active

Input pass-001. Verify R1-01 through R1-04, preserve R1-05 review and projectile correction.

## Pass 002 · Renegade · incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

|8 KiB PRG bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|1042|7150|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|1322|6870|8192|0|
|12|6744|1448|8192|0|
|13|5691|2501|8192|0|
|14|6700|1491|8191|1|
|15|4573|3619|8192|0|

26072 code bytes and 105015 non-code including header. All 928 regions carry evidence. Preserved all 920 prior regions and added eight Static Data regions. No new execution claims. Prior [scenarios](scenarios.json) include ordinary combat, edited progression through all four missions, motorcycle, final boss and credits. Observed coverage unchanged at 4463 starts covering 9053 bytes including artificial scenarios. No missing broad milestone or supported state edit discriminates the remaining byte.

[Independent checks](pass2.py) against pass-001 and [redirect evidence](redirect/r1/review.md). Run python3 analysis/pass2.py without --apply to check. File ranges are hex, half-open, followed by effective PRG slots. No retry unless code evidence conflicts.

* R1-01 verified. 8000–8009 [2,3,14,15] repeats the page-five service jumps with matching zero flanks. All local targets fall inside the ADF0–B5F0 tile span. Service callers select page five.
* R1-02 verified. BFF0–C010 [4,5,14,15] starts exactly after BE80 plus 22 tiles of 16 bytes. The page-six match cuts a JSR, repeats both exits and landing settings, then the stagger prefix. Split at BFF5 and C005. Even though an initialized actor could branch into fixed code, both dispatchers use page six and a fresh action here calls tiles at 91AA.
* R1-03 verified. F724–F7BF [6,7,14,15] matches fixed code within a longer descriptor-to-padding duplicate. Split wrappers at F791 and F7A8. Bank selection substitutes E0, 55 and 4A for the JSRs at CPU B76C, B78D and B7A4. A working early exit does not explain the copied queue and wrappers as local routines.
* R1-04 verified. 18DF3–18DF5 [12,13,14,15] is a short pair after both pose exits, before the 189E6 dispatch target. Like the pairs at 18FF1 and 19002 it follows RTS. ORA $04 would lose every output at the partner test. No credible indexed consumer or pose schema, so generic data only.

R1-05 stays blocked. File 1C32E–1C32F, fixed bank 14 CPU C31E, is skipped by BMI C31F and follows JMP C35C. The [comparison](redirect/r1/results.txt#L76) excludes the branch-to-return pattern of ten other exits, leaving a possible orphan RTS or a spare byte with no positive data pattern. Preserve the [review](redirect/r1/review.md) pending computed entry, duplicate exit or data structure evidence. Forcing RTS would establish neither role. Next is full current-source commentary including the projectile search correction, then redirect.

Internal validation passed, state saved and map exported. [Checkpoint verification](pass-002-verification.json) validated the [map](../maps/pass-002.json) and rebuilt [source](../generated/pass-002/game.asm) byte-identically. Map SHA-256 12e487f20006b80218d076fdadcd0c5d5e34848563203eb0b701b1d8ac366c4e. ROM SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active

Input pass-002. Carry forward pass-001 review, revise eight new regions and projectile explanation.

## Round 2 · commentary handoff

Input and output pass-002 unchanged. 131087 / 131088 bytes classified. [Current-source review](../commentary/progress.md) complete across 929 entries and 601 distinct units including eight new regions. Corrected projectile logic and four misleading inventory boundaries. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No new lead IDs. [R1-05](../commentary/uncertainties.md) remains blocked at physical 1C32E. Next is redirect. Editorial acceptance pending.

## Round 2 · redirect active

Input verified pass-002 and current commentary. Review R1-05 against primary evidence and any changed constraints.

## Round 2 · redirect handoff

Verified pass-002 unchanged. [Rejection review](redirect/r2/review.md) and [lead record](leads.json) retain R1-05 as the sole unknown byte, file 1C32E CPU C31E fixed bank 14. Sibling display transfers and frame use, duplicate and alias tests and all-bank indexed references supply no independent return or data role. No new execution or map annotations, zero proposed and accepted. Incomplete pending coordinator review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator decision · pass-002 · final editorial acceptance active

I accept the [R2 rejection review](redirect/r2/review.md). Reproduced its [results](redirect/r2/results.txt), checked the restraint source, display tail transfers, button translation and [R1 branch comparisons](redirect/r1/results.txt#L76). The same inherited frame explains both display transfers and is consumed at ShowStruggle. No separate return is needed between the first transfer and the BMI destination. The ten branch-selected examples distinguish that specific exit pattern only. The two pose clears recur without a matching return. The indexed HoldChoices read requires Y=127 to reach this byte, incompatible with successful ReadRelativeButtons returning 0 or 1. Unlike the short pair in R1-04 there is neither a repeated data layout nor an instruction whose output is lost. Without a second constraint the singleton cannot distinguish an orphan RTS from spare data. This is terminal structural incompleteness, with no operational blocker. All 12 scenario entries visited, including artificially initialized later play. No remaining discriminating shortcut or improved test identified. The pass-002 map remains unchanged.

## Terminal handoff · round 2 · pass-002 · ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 byte unknown).

Rounding hides one unresolved byte at file $1C32E, fixed bank 14 CPU $C31E. The [lead ledger](leads.json) records R1-01 through R1-04 verified and R1-05 unresolved after the [second review](redirect/r2/review.md). No actionable continuation or process blocker remains. The [checkpoint](pass-002-verification.json) and [current map](../maps/current.json) retain 26,072 code bytes and 105,015 non-code bytes including the header. Execution evidence covers 9,053 instruction bytes in sampled windows including edited states. See [scenarios](scenarios.json).

Final editorial acceptance used pass-002 unchanged, with no new lead IDs. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed. Checked the [reading copy](../commentary/reading-after.asm) against the final [source](../commentary/source/game.asm), SHA-256 1e5b1c7de05a29c1915039e5c564694440811314a6cde24680881f35bc2169f9. All 929 entries and 1,084 spans covering 601 distinct units reviewed, including the [explained uncertainty](../commentary/uncertainties.md). The rebuilt input SHA-256 is c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Internal and portable validation passed. Current and frozen state and maps match pass-002. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the release record, both redirect plans and reviews, and prior commentary handoffs. Only the prior round's three duplicate instruction files are listed for omission. All 19 Markdown files accounted for under the toolkit selection contract. The [release record](release.md) supports the public game description. No archive, cleanup or publication performed.

## Round 3 · pass-003 · disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This total includes **one user-authorized fallback**. Structural evidence still supports 131087 bytes, comprising 26072 code and 105015 non-code including the 16-byte header. Each PRG bank 0–15 has 8192 classified and 0 unknown. Bank 14 alone includes the fallback, with 8191 supported and 1 manual. The header has 16 classified and 0 unknown.

Before annotation, the state and current map matched the [verified pass-002 map](pass-002-verification.json) byte for byte. Counting every physical offset exactly once across non-Unknown regions gave the sole complement `[[115502,1]]`, file [$1C32E,$1C32F), fixed PRG bank 14 CPU $C31E. The user explicitly waived structural proof only for this byte. Applied map.annotate once as unlabeled generic Data, Manual, confidence 0, region 934, meaning unknown.

[R1-05](redirect/r2/review.md) remains structurally unresolved. The preceding JMP $C35C and BMI target $C31F bypass $60. Prior checks could distinguish neither a standalone RTS nor spare data. No new claim of role, execution or reachability. R1-01 through R1-04 remain verified. No new research or gameplay.

map.validate passed. The saved state, [current export](../maps/current.json) and [frozen map](../maps/pass-003.json) match. All 928 previous regions are unchanged. Only the added region and next_id increment differ. Physical coverage now has no gaps or overlaps. [Checkpoint verification](pass-003-verification.json) rebuilt the [source](../generated/pass-003/game.asm) byte-identically. Map SHA-256 7a7d87541f385382183c400d5e2dd725b7bd576480edcb6da717e04829400602. ROM SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Pass-003 commentary pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · commentary handoff

Verified pass-003 unchanged. Preserved [round 2](round-2/commentary/progress.md). [Current-source review](../commentary/progress.md) complete for all 929 entries, 1084 spans and 601 distinct units. No deferred ranges or new leads. [SkippedRestraintByte](../commentary/source/game.asm#L10505) explains the single Manual Data fallback at file $1C32E. R1-05 remains structurally ambiguous between an orphan RTS and a spare byte. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial acceptance pending.

## Round 3 · pass-003 · redirect closure

Verified the [commentary handoff](../commentary/progress.md), source digest and reading copy. The [frozen map](../maps/pass-003.json) matches the current export. All 131088 bytes are covered once, with unknown complement `[]`. All 928 inherited regions are unchanged. The sole addition is region 934, user-authorized Manual Data `[[115502,1]]`, confidence 0 and meaning unknown. Structural support remains at 131087 bytes.

Reused the accepted [R2 rejection review](redirect/r2/review.md) unchanged. At [file $1C32E, fixed bank 14 CPU $C31E](../commentary/source/game.asm#L10505), both transfers skip $60 and ShowStruggle consumes the return frame. This leaves an orphan RTS and spare data indistinguishable. R1-05 remains structurally blocked only. The fallback supplies no evidence of role or reachability. [Ledger](leads.json) updated with no new or ready leads, zero bytes proposed or accepted by redirect and no new experiments. No process blocker. Final editorial acceptance pending.

## Round 3 · terminal handoff under the user exception · pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map is complete under the exception. Structural evidence covers 131087 bytes. The user authorized Manual Data only for decimal `[[115502,1]]` at file $1C32E. The meaning remains unknown. The [R2 review](redirect/r2/review.md) and [source](../commentary/source/game.asm#L10505) leave both an orphan RTS and spare data possible. The branch and display jump skip this byte. ShowStruggle returns independently. No new evidence changes the [R1-05 conclusion](../commentary/uncertainties.md). No new or ready [leads](leads.json). Execution coverage remains 9053 sampled instruction bytes, including artificial states across the [scenario record](scenarios.json).

| Physical area | Code | Supported non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 1042 | 7150 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 0 | 8192 | 0 | 0 |
| PRG 11 | 1322 | 6870 | 0 | 0 |
| PRG 12 | 6744 | 1448 | 0 | 0 |
| PRG 13 | 5691 | 2501 | 0 | 0 |
| PRG 14 | 6700 | 1491 | 1 | 0 |
| PRG 15 | 4573 | 3619 | 0 | 0 |

Final acceptance used [pass-003](pass-003-verification.json) unchanged. Internal state and [portable map](../maps/current.json) validated and match both frozen commentary inputs. The [strict audit](../commentary/audit.json) passed across 929 entries and 1084 spans in 601 distinct units. [Commentary](../commentary/progress.md) complete with a refreshed [reading copy](../commentary/reading-after.asm). The [fresh rebuild](../commentary/verification.json) matched the original SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) retain the exception and the [verified game profile](release.md). All 24 Markdown files accounted for under scripts/archive.py, including nine additional final documents and six duplicate historical instruction files marked for omission. No archive, cleanup or publication performed.
