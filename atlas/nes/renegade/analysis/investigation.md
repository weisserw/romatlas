# Investigation ledger

The final structural decision is recorded under Redirect R2. See the [terminal handoff](progress.md) for editorial acceptance.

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

### Evidence and review

All offsets hexadecimal and end exclusive. Mapper 2 selects 16 KiB page p as [2p,2p+1,14,15]. Fixed-only static views intentionally leave the first pair null. Reset enters FE98 with [0,1,14,15], sets up PPU/APU/stack and selects page 6 via FF26 before D6DD. FE71 reads $0100 to route NMIs, D600 returns from IRQ. Bounded static analysis.discover_context from those vectors (3000 budget, no exhaustion) confirmed the roots. [walk.py](walk.py) extends with manual service contracts and [extra.py](extra.py) static routine review. Reproduce on the pass 001 hits only. [classify1.py](classify1.py) was the initial annotation batch for the empty store and [refine1.py](refine1.py) adjusted selected names/evidence. Do not replay over a populated store.

Page 6 gameplay spans BFFF into fixed C000. D9D8/DD54/DDCA and ending/map setup select page 4, which opens with four dispatch JMPs to map update code. DD82 and F787/F79E select page 5 for BFF0/BFF3/BFF6 then restore. D252/D327/D41A save the current page and use page 3 audio lists. F5F5 uses the catalog at F66B/F6B8 to copy into $2007 and restores page 6. Data references in walk.py are operand hints. For switchable reads in fixed code use these contracts over its page-6 default. Observed views use exact contextual fetches, cross-checked against each cited .hits file. No overlaps or unofficial opcodes admitted. Static selector dispatches use doubled indices feeding ($25), ($27) or ($00), including the pushed 803C return at 803A. Contiguous pairs stop at handler starts or a different compact array. Handlers consistently operate on indexed object fields ($73/$78 state, $B1 type, $B6 frame) and return or tail into shared state logic. No assertion every selector is produced. Explicit barriers after paired complementary branches at A109 and AB21 protect D9-indexed threshold data from false fallthrough.

Checked complement against indexed reads, neighboring control exits, repeated records and instruction-like spans ([scan.py](scan.py)). Data in 0–2 and page 3/4 tails tracks aligned CHR loads. Page 3 sequences include repeated duration pairs, page 4 contains VRAM commands and page 5 nested frame/coordinate records. Smaller bounded islands include signed steps, repeated frame numbers, low/high pointer pairs and masks. No complete schema claimed for generic blocks. Monitor if later conflict. Map evidence is per physical interval.

[Runtime helper](r1.py) uses frames with max_operations=31000*n+50000 and 180000 ms after early 30 s exploratory timeouts (discarded, no retained hits). Unmentioned buttons released, port 2 idle, trace configuration Instruction capacity 0. Detail intentionally discarded, aggregates show zero drops. Begin used 30 s timeout and the same operation bounds. Snapshots are local. Clear trace on reload. Scenarios list gains in checklist order. $EC52 loads the nine-byte record, $D8F4 indexes stage and room pointers, $E03A gives counts. $9B41 tests $0439 OR $39. Zero at room $10 increments room to $11, sets game-over and zeros lives before DEB1 decrements, DEDF selects DF15 credits. See [end111](end111.png), [end205](end205.png). Later ordinary alternatives yielded little new coverage beyond static paths. No remaining unknown currently has a supported gameplay selector.

### Redirect handoff

* 8000–8009 page 1 BFF0 repeats page 5 service veneers at 18000 but targets resolve to tile rows. BFF0–C010 page 2 BFE0 repeats page 6 1BFF0–1C010 including start of BFF5 handler. Separate copied constants from routine prefix using the live twin, compare instruction boundaries and discriminating overlap into C000. Check whether structural remnant or coherent local entry best describes each.
* F724–F7BF page 3 B714 is exact copy of 1F72A–1F7C5 within longer F6ED–F81D match. FF26 would remap its own return path in the copy. Examine whether the fixed twin and saved-page wrappers support static copied code independent of native execution. No natural use established. Independent transfer descriptors and zero runs already classified on either side.
* 18DF3–18DF5 page 6 CPU 8DE3 is 05 04 between RTS and dispatched 8DE5. No direct indexed base identified. Investigate shifted bases or sibling behavior to distinguish two constants from ORA $04 prefix.
* 1C32E fixed C31E is lone RTS after JMP C35C and before BMI target C31F. Check analogous action exits or alternate control entry. Encoding alone insufficient.

These questions require separate duplicate-origin or alternate-entry analysis. No incoming lead IDs or prior rejections. This is an easy-gain handoff, not terminal exhaustion.

### Redirect R1 · pass-001

[Complement and rejection review](redirect/r1/review.md) and [bounded comparisons](redirect/r1/results.txt). [Leads](leads.json) R1-01 through R1-04 ready as Static Data, 198 proposed. R1-05 blocked at 1C32E–1C32F. No map changes, 199 still unknown. The narrower copy-role tests use transfer endpoints and switched continuations. The two-byte alternative loses all outputs. A single possible return remains ambiguous after comparing analogous branch targets. No additional gameplay milestones outstanding.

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

## Redirect R2 · pass-002

[R1-05 rejection review](redirect/r2/review.md) tests the structural orphan exit, sibling display paths, alternate stack and bank mechanisms and singleton data. File 1C32E fixed C31E remains ambiguous. No ready leads.

## Round 3 · pass-003 · disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This total includes **one user-authorized fallback**. Structural evidence still supports 131087 bytes, comprising 26072 code and 105015 non-code including the 16-byte header. Each PRG bank 0–15 has 8192 classified and 0 unknown. Bank 14 alone includes the fallback, with 8191 supported and 1 manual. The header has 16 classified and 0 unknown.

Before annotation, the state and current map matched the [verified pass-002 map](pass-002-verification.json) byte for byte. Counting every physical offset exactly once across non-Unknown regions gave the sole complement `[[115502,1]]`, file [$1C32E,$1C32F), fixed PRG bank 14 CPU $C31E. The user explicitly waived structural proof only for this byte. Applied map.annotate once as unlabeled generic Data, Manual, confidence 0, region 934, meaning unknown.

[R1-05](redirect/r2/review.md) remains structurally unresolved. The preceding JMP $C35C and BMI target $C31F bypass $60. Prior checks could distinguish neither a standalone RTS nor spare data. No new claim of role, execution or reachability. R1-01 through R1-04 remain verified. No new research or gameplay.

map.validate passed. The saved state, [current export](../maps/current.json) and [frozen map](../maps/pass-003.json) match. All 928 previous regions are unchanged. Only the added region and next_id increment differ. Physical coverage now has no gaps or overlaps. [Checkpoint verification](pass-003-verification.json) rebuilt the [source](../generated/pass-003/game.asm) byte-identically. Map SHA-256 7a7d87541f385382183c400d5e2dd725b7bd576480edcb6da717e04829400602. ROM SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Pass-003 commentary pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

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
