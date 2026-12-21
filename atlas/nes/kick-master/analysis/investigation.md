# Investigation ledger

Historical findings follow in pass order. See the [terminal assessment](redirect/r3a/report.md) for final coverage.

### R1 pass-001

ROM classification: 90.30% (236741 / 262160 bytes classified; 25419 bytes unknown).

Incomplete. 37598 code (12117 observed instruction bytes across 5946 distinct sampled file starts, 9103 trace keys separating artificial from natural, artificial and natural combined), 199143 non-code. Evidence on all 1064 regions. Static confidence .97, observed 1.0. Full source commentary pending. [Exact unknown file offsets, hex end exclusive](r1/unknown.txt).

|Storage|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1744|6401|47|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|2587|1|5604|
|PRG 8|3654|1|4537|
|PRG 9|3073|1|5118|
|PRG 10|6491|271|1430|
|PRG 11|6818|673|701|
|PRG 12|662|1|7529|
|PRG 13|669|7517|6|
|PRG 14|4983|2927|282|
|PRG 15|6917|1110|165|
|CHR block 0|0|8192|0|
|CHR block 1|0|8192|0|
|CHR block 2|0|8192|0|
|CHR block 3|0|8192|0|
|CHR block 4|0|8192|0|
|CHR block 5|0|8192|0|
|CHR block 6|0|8192|0|
|CHR block 7|0|8192|0|
|CHR block 8|0|8192|0|
|CHR block 9|0|8192|0|
|CHR block 10|0|8192|0|
|CHR block 11|0|8192|0|
|CHR block 12|0|8192|0|
|CHR block 13|0|8192|0|
|CHR block 14|0|8192|0|
|CHR block 15|0|8192|0|

No prior leads. [Scenarios and sample gains](scenarios.json) include natural forest play and menu branches plus artificial room visits and ending. [Evidence and next work](investigation.md). Baseline and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate OK, map.save state.json and map.export ../maps/current.json. Checkpoint map SHA256 81fc81f1abca130149d663eb828c4febf04949b70623f81ed02556e54949d5e9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

#### R1 structural basis and limits

The raw baseline was verified once before restoring the empty internal store. [r1.py](r1.py) contains the serve helpers, [scenarios.json](scenarios.json) is the corrected replay record and [log](r1/log) records terminal state, sampled budgets and trace summaries. The initial singular input syntax had no effect through hold. A first session interrupted at terminal cursor pagination was restarted from reset. No scenario timed out or dropped aggregates. Detail intentionally dropped at capacity zero. The NES trace marks artificial instruction addresses separately, so new_trace_keys counts natural and patched visits separately. [All contextual tuples](r1/all.json) retain PC and four effective 8 KiB banks, not artificial flags. [Stage 1](r1/stage1.json) predates all patches. Forest extension from advance to later added only five trace keys but zero new physical starts. Delayed kick demo added fourteen. No natural defeat of the final boss is claimed.

CF9F/CFA2 flow, $D031 and D1BB identify room index $9A. D23F[27] is FF. The boss branch saved a clean room endpoint before the second edit. From the D910 wait loop we entered C79D, the JMP gateway to D1AA also used at bank 8 BDB8. That transition reads room RAM, sets up its own registers and eventually resets the stack on room entry. D1CB selects bank 9 A012 for the ending. [Castle](r1/ending.png) and [narration](r1/credits.png) confirm the transition. No assumption that this reproduces every game flag after normal victory.

[Static analysis](static1.py), [action tables](dispatch1.py) and [annotations](map1.py) document the first-pass method, not a command to reapply to a populated map. Vector words F0BB/F010/F7B1 point to register saves/SEI and interrupt setup in fixed slot 15. discover_context stopped early at hardware stores (9/3/5 candidates, no diagnostics). Local traversal uses lengths from analysis.decode, sampled instruction starts, fixed slot vectors and JMP arrays, direct calls, conditional successors and same-slot or fixed-slot destinations only. D6C3 and D926 establish R6/R7 switching and save/restore via bank tags. Unresolved switchable slots remain null in static views. IRQ raster handlers set PPU and counter registers and share RTI epilogues. F15A masks the NMI table index and feeds JMP ($E5). No conflicting instruction boundaries, rejected opcode candidates or missing sampled starts in the accepted traversal.

D766 compares object ID $03DD,X with $46, selecting banks 11/10 respectively below/above at $8000. Each dispatcher doubles its adjusted selector then stacks high and low bytes for RTS. Word runs stop at the independent comparison routines $8091 and $8051. Nested dispatchers use E2F9 doubled action Y and converge on indexed object updates and common C7A3 handling. Local tables stop at first adjoining handler. Likewise bank 1 B286 masks the effect ID and selects stacked handlers ending at B2E7. These are structural slices, not claims that every index occurs. Exact static and observed splits are in state.json.

For non-code the scan compared absolute/indexed references, adjacent routines, repeated layouts and candidate instruction chains with writes or returns. Apparent long paths in PRG 0–6 data were repeating words, indexed tile runs or incoherent stores, with no conflicting sampled or direct control paths. D90C/CC28 support the audio region, A015 in bank 13 reads the sprite pointer run. CHR header extent and repeated paired plane rows support image storage, without claiming tile use or excluding embedded constants. Internal divisions of generic data remain unresolved.

Redirect should prioritize bank 12 $8436 area and callers, in particular vector/record consumers around physical 18289 and 1843C, then bank 7 A0xx JMP entries and indirect options/password selection, bank 8 stage tables and bank 9 story handlers. These mixed gaps need independent target and record boundary checks. Also inspect 145CD and 14E5E for nested behavior entry contracts outside the adjacent table pattern. Reuse the recorded routes and avoid repeating stalled forest inputs. No previous lead IDs required disposition.

### R1 commentary observations

No structural changes. [Candidate prefixes, indirect transfers and short indexed gaps](../commentary/uncertainties.md) include the ten-point motion dispatch in PRG 11, audio decoder continuation in PRG 14 and parallel level tests in PRG 8. These are additional bounded checks for redirect alongside the pass-001 priorities.

### Round 2 disassembly — pass-003

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Incomplete. 45545 code and 216607 non-code. All 1300 regions carry evidence. 12134 Observed bytes (includes artificial), remaining classifications Static. New confidence 1 and .97 respectively. [Scenarios](scenarios.json) reused through artificial quest 3 sign-off, END and demo. The eight new sampled starts in [contexts](redirect/r1a/contexts.json) use [2,9,14,15] in PRG 9. No additional replay needed after forest saturation, menu branches, later areas, final chamber and this ending. No remaining question calls for a distinct progression state.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1791|6401|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|5127|3062|3|
|PRG 8|5455|2737|0|
|PRG 9|5087|3105|0|
|PRG 10|7298|893|1|
|PRG 11|6834|1355|3|
|PRG 12|1099|7093|0|
|PRG 13|675|7517|0|
|PRG 14|5249|2943|0|
|PRG 15|6930|1261|1|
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

[Leads](leads.json) all verified against pass-001. R1a-screen +15,256, R1a-object +9,709 and R1a-fixed +446. [Validation script](round2.py) is historical, for the pass-001 internal input only. Rechecked 3,792 lengths via configured decoder opcode lengths, old and new boundaries, effective slots, all proposed direct successors and ledger data references against ROM. See [ledger](redirect/r1a/ledger.json) and [structural arguments](redirect/r1a/report.md). Gained 7,947 code and 17,464 data. No natural entry inferred from a static contract.

Local script reused a subprocess variable before annotation, so the first checkpoint pass-002 preserved the unchanged pass-001 map. Corrected script, reloaded state and validated, saved and exported. [pass-003 verification](pass-003-verification.json) byte-identical, map SHA256 9ae7a08aa661d3441e8a575b90d33a8c0045d17c72ab9d2d11b5553fc1443621. Use pass-003 for commentary migration from R1. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Unknown physical single bytes E191, E383, E38E, 14A6C, 1619F, 16D23, 1778A and 1E288. See [comparison evidence](redirect/r1a/check.log). No incoming relative branch in the combined decode. Reconsider whether repeated JMP/RTS boundaries support detached returns independently of a live edge. The even-indexed E260 family ends before 1E288, which lacks this parallel. Artificial PC entry cannot distinguish padding from a return.

#### R2 discriminating checks

* R1a-screen. E260's 12 words all resolve into the R7=7 JMP array. A629,X addresses A669 at X=40. Recomputed the split and contiguous vectors, including B099's paired sets and AAA5/AB87 via BF3E. All 229 behavior words align. Local frame pointers end at FF on four-byte strides, keeping the external 83A1 exception outside this inference. 1288A..12894 has separate A87A and A87F indexed reads at 12722 and 1271C, so even its terminal 60 fits the second field. BF8C shifts CD then rotates carry into one, computing 2+parity, matching nearby explicit CD parity and A=2 handling. The level prefixes join the corresponding established comparisons. Free scanners at 1102F and 13FE3 match through RTS.
* R1a-object. Verified every biased action run plus the 16 spawn words with +1 including fixed targets. 17206's A=0,Y=1, C7A0 and stacked reads align exactly with the preexisting table. 842C's four unadjusted targets match the 06F4/F5 stores after AND 06. Recomputed 32 room pairs with exceptions 1,13,15,26,27, retaining generic data through irregular fields. Indexed data show small steps, reversals and repeated patterns between supported boundaries.
* R1a-fixed. CA92 AND 1F and ASL index 32 valid command words without bias. D178's zero and D3BC's one both reach D17A's PHA with a matching PLA/test after the banked call. D6AB's cross-slot call maps to physical 12013. 7:B71F jumps to F6EA then CFA2. The neighboring F6E0 loop calls D90C until input bits 90, then returns. No selector frequency inferred.

### Round 3 disassembly — pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. 45553 code and 216607 non-code, evidence on 1308/1308 regions. Observed coverage remains 12134 bytes including artificial play. Static coverage 250026. [Scenarios](scenarios.json) retained through later rooms, final chamber, quest 3 END and return to demo. No new replay or edits to RAM. Forced entry cannot distinguish a return from fill. R2 commentary preserved for migration. Current-source review and editorial audit pending.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1791|6401|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|5130|3062|0|
|PRG 8|5455|2737|0|
|PRG 9|5087|3105|0|
|PRG 10|7299|893|0|
|PRG 11|6837|1355|0|
|PRG 12|1099|7093|0|
|PRG 13|675|7517|0|
|PRG 14|5249|2943|0|
|PRG 15|6931|1261|0|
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

[Leads](leads.json) R2a-scroll +1 and R2a-tails +7 verified as inferred detached RTS instructions. [Independent check](round3.py) on pass-003 and [output](round3.log) supplement the [address and context ledger](redirect/r2a/report.md). No known execution of these bytes. Internal validation passed, saved state and exported regions match exactly. [Checkpoint verification](pass-004-verification.json) byte-identical, [map](../maps/pass-004.json) SHA256 57839969508632a263ff5c8ec234babccc5578d18bf2d6beb9ca64be2f12a8fe. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

#### R3 role and bounds

All offsets below are physical hex. Each byte precedes an independent instruction start. The configured decoder confirms one-byte RTS in the [listed views](redirect/r2a/report.md). Confidence .90 for the scroll exit and .84 for each tail. No live branch, fallthrough from a JMP, historical source edit or selector into these bytes is inferred.

* R2a-scroll. 1E288 is outside the 24 bytes indexed by DB & 6 at E260, E268 and E270. The next byte is a separate JMP destination from 1C7D4. All twelve gateways resolve exactly to the three split arrays indexed by (DB >> 1) & 3 in bank 7. The indirect JMP leaves a return frame in either design. Bank 7 supplies six explicit branches to E148 immediately beyond its third array. A retained exit explains both position and value across the two implementations. An extra literal has no matching field in either dispatch. The fixed caller restores R7 and returns separately, so the inferred exit has no assigned runtime caller.
* R2a-tails. Recomputed from all 21230 decoded starts. Of 503 absolute JMPs, 62 have an immediate physical successor byte 60. Of those 55 have incoming relative branches and seven lack them. The latter constitute every one-byte gap between code, all in returning handler families. The annotations favor branch targets, so the seven leftover bytes are a selected group. Their unanimity alone is weak evidence. What adds support is the independently delimited right side, actual helper return behavior, and the specific local matches below. The next addresses A182, A374, A37F, 8A5D, 8190, 8D14, 977B include both parities. Adjacent returns would be equally cheap as padding, but no common alignment, literal reference, or matching standalone filler convention explains this distribution. Larger runs ending in 60 are excluded by their separate data evidence. An intentional one-byte RTS guard would still implement this return contract.
* E191 is between dispatch handlers 6 and 10. ExpandAttributes stores the job and returns. E383 and E38E separate 8/9 and 9/4. Both coordinate setups call WrapPageHeight and transfer to the same row cache ending in FinishCellRow RTS. E191 lacks a second identical suffix at its helper, but shares these handlers' two independent dispatch origins, return contract and exit layout.
* 14A6C follows the converged room test. GateHighAction can discard a local JSR frame on the early path. The release path clears object fields and returns. Two other jumps to this exact helper have branched-to RTS at 14D8E and 14F36. JSR at 14A4C fixes the next start.
* 1619F and 1778A follow matching clock reset, frame cycling and first/second landing transfers. Both converge at 8CCB with two RTS outcomes. 16D23 repeats the latter transfer on the cycling branch opposite a reroll tail. Three JMPs confirm 8190. The three 8D13 and two 977A table words use RTS bias, fixing 8D14 and 977B. Other transfers lacking the suffix show that it is optional. No unresolved connected storage or reason to repeat these tests absent contradictory evidence.

### R3a — pass-004
[Terminal cross-check](redirect/r3a/report.md) reconciles sampled starts with static provenance. No conflicting instruction boundaries, remaining unknowns or pending leads.
