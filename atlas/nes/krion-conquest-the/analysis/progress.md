# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized state with no baseline or incoming leads. Output and verification pending.

## Round 1 disassembly handoff, pass-001

ROM classification: 74.31% (194807 / 262160 bytes classified; 67353 bytes unknown).

Incomplete. [State](state.json) contains 939 regions with evidence. 21765 code bytes include 10276 observed bytes from sampled instruction roots and 11489 static bytes. 173042 data bytes include graphics and header. Editorial review pending. Physical [gaps](r1/gaps.json) use half-open file offsets.

|8 KiB bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|899|7138|8037|155|
|PRG 1|0|8192|8192|0|
|PRG 2|903|6391|7294|898|
|PRG 3|0|8192|8192|0|
|PRG 4|698|3903|4601|3591|
|PRG 5|520|0|520|7672|
|PRG 6|644|172|816|7376|
|PRG 7|1466|269|1735|6457|
|PRG 8|859|6272|7131|1061|
|PRG 9|918|0|918|7274|
|PRG 10|383|393|776|7416|
|PRG 11|1121|56|1177|7015|
|PRG 12|1396|0|1396|6796|
|PRG 13|2359|0|2359|5833|
|PRG 14|4667|408|5075|3117|
|PRG 15|4932|568|5500|2692|
|CHR 0–15 each|0|8192|8192|0|

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) byte-identical to input SHA-256 b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699. map.validate OK, [export](../maps/current.json), [checkpoint map](../maps/pass-001.json), [source](../generated/pass-001). No incoming leads. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [replay notes](gameplay.md) document English The Krion Conquest. 7311 natural ROM instruction bytes through city and magic menu, 2965 additional artificial. At select frame 651, $B8=1 bypasses $8125 round reset, $41/$42 select round and section from zero. $E748 indexes two five-byte CHR arrays. Section 3 dispatches a boss via $E2FA. Round index 4 selects $F8BB. $A9=7 triggers $F96B and $FA30, then $AD=1 triggers $FB17 and bank 2 $8000. See [robot](r1/fight.png) and [victory](r1/ending.png). These cover the major transitions. Later repetitions gave small gains. No natural end or complete fight claimed.

[Map driver](map1.py) and [paths](r1/paths.json) record per file offset [PC, banks, provenance, predecessor offset or seed or scenario, length]. Static uses only relevant slot plus fixed pair, other inherited slots disregarded. Reset context 0/1/14/15. Vector discovery 42 candidates, no diagnostics. Direct edges and coherent three-byte JMP grids at bank boundaries or dispatch bases link to bank-local routines. $FFC0 writes MMC3 registers, so explicit loader calls anchor switchable destinations. Restricted call continuation to inspected main loops, startup and init. $8266 BPL after sound channel index load leads back to $822B. Unsupported fallthrough $8268 rejected at XAA amid pointer pairs. Audio APU writes, $8200 pitch reads and F0..F3 commands support PRG 0–1 data. Intro $A104 maps bank 3 and $A17C copies tile runs. Bank 8 layout rows end before uniform area and $B880 JMP grid. CHR last two 8 KiB blocks have 5025 and 1039 matching bytes at corresponding PRG offsets in banks 14/15, treated as CHR data. Uniform runs checked against code, specific purpose open.

Next review current source. Redirect should trace PRG 6 $8009 stage pointers into layout banks 7/9/10 and distinguish inline dispatch data in PRG 5 ($8000 pulls stacked return) from handlers, then follow banks 12/13 JMP callees beyond unresolved returns. Need consumer bounds and stack behavior before extending. 

### Round 1 commentary active

Input pass-001, no incoming lead IDs. Readability and verification pending.

### Round 1 commentary handoff

Input and output pass-001 unchanged. No incoming lead IDs. [Commentary](../commentary/progress.md) reviewed all 939 classified ranges and explained 282 gaps. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred readability ranges. Editorial acceptance pending. [Redirect questions](../commentary/uncertainties.md) include likely misclassified PRG 8 station intervals [72350,72356), PRG 5 inline tables, bank 12/13 handler returns and PRG 6 layout strides. Classification remains 74.31% (194807 / 262160 bytes classified, 67353 unknown).

### Round 1 redirect active

Input pass-001 and round 1 commentary. No incoming lead IDs.

### Round 1 redirect handoff

Input and output pass-001 unchanged. 21,765 code and 173,042 data bytes classified, 67,353 unknown. [Ledger](redirect/r1-flow/ledger.json) and [research](redirect/r1-flow/research.md) cover [ready leads](leads.json) R1-bounds, R1-flow and R1-assets. Review [proposals](redirect/r1-flow/candidates.json) together. Static only, zero accepted here. Remove PRG8 [72350,72353) false code before reviewing six bounds bytes. 25,647 new code and 41,703 new data bytes proposed plus the three retyped. If all accepted, R1-tails leaves [46658,46659) and [73742,73744) ambiguous. No decisive target or table contract for those fragments. Existing [scenarios](scenarios.json) cover major stages, boss and ending with artificial shortcuts. No new runtime edits. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next independent disassembly review, verification and full commentary.

## Round 2 disassembly active

Input pass-001. Review R1-bounds, R1-flow, R1-assets. R1-tails remains open.

## Round 2 disassembly handoff, pass-002

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Incomplete. 1444 regions, 47409 code, 214749 data. Observed remains 10276. [State](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002). map.validate passed. [Verification](pass-002-verification.json) byte-identical to b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|1022|7170|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|1185|7007|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|3824|4368|8192|0|
|PRG 5|3748|4443|8191|1|
|PRG 6|741|7451|8192|0|
|PRG 7|2100|6092|8192|0|
|PRG 8|1570|6621|8191|1|
|PRG 9|1407|6785|8192|0|
|PRG 10|2447|5745|8192|0|
|PRG 11|5433|2759|8192|0|
|PRG 12|6509|1683|8192|0|
|PRG 13|3861|4331|8192|0|
|PRG 14|6813|1379|8192|0|
|PRG 15|6749|1443|8192|0|
|CHR 0–15 each|0|8192|8192|0|

[Review driver](map2.py) against pass-001 and [candidate list](redirect/r1-flow/candidates.json), [edges](redirect/r1-flow/edges.json), [contracts](redirect/r1-flow/research.md). All changes Static, confidence 0.96. No new execution or selection claims. Reused all 21 [scenarios](scenarios.json) including later rounds, fights and artificial ending. No specific progression route would resolve these isolated bytes.

* R1-bounds verified. Trimmed region 206 by three. BA71/76 read [72350,72356) in PRG8 as three intervals with stride two. BNE/BEQ exhaust Z at BA8A/C.
* R1-flow verified. 26199 including dispatch data. Checked direct predecessors, branch and call alignment, all 19 word lists including RTS bias, and stack-consuming wrappers ending JMP 8000. PRG5 pulls two bytes and reads the words starting at stacked PC+1. Cross-bank examples BF74 selects 6 before BF87, F164 selects 10 before F16E, E4CA selects 13 before E4D1. Fixed 14/15. RAM continuations separate. No conflicting code edge.
* R1-assets verified. 41148. Checked operand references, all 31 mixed sprite directories with 1+4n or 2+3n records, 75 simple quartet frames and 36 count/stride spans. Recomputed 13 dense index domains from PRG6 808D with 208/176/176 bytes per round and final 48. Column ends match origins at 8073 with spare rows described in research. Generic spans retain uncertain semantics including short FF runs and mixed indexed parameters. No repeat needed for verified leads absent contradictory evidence.
* R1-tails partially resolved, remainder blocked. Narrowed prior single FF rejection. [73743,73744) is generic data because all fourteen consecutive banks 1–14 end in FF, preceding 60 cannot span it, no control edge enters, and execution would require a unique unofficial three-byte ISC spanning into fixed C000. No specific fill claim. [73742,73743) PRG8 BFFE follows exactly two copies of six coordinate pairs and count wrap at twelve. A spare value and stand-alone RTS both fit. [46658,46659) PRG5 9632 follows JMP 96BD before independently called 9633. Compared JMP followed by 60 across PRG. Other examples have separate entry evidence, so the juxtaposition alone cannot distinguish a redundant return from a data remnant. No direct or biased entry per redirect. Forced PC execution would not distinguish. Retry only with new layout or entry evidence. Next full commentary then redirect review of these two bytes.

### Round 2 commentary active

Input pass-002, prior review pass-001. R1-tails unresolved.

### Round 2 commentary handoff

Pass-002 unchanged. [Full current-source review](../commentary/progress.md) complete across 47,409 code and 214,749 data bytes, 1,872 unit records. [Saved pass-001](round-1/commentary/), [verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Three station bounds pairs corrected. No readability backlog. Editorial audit pending. Next redirect review of [R1-tails](../commentary/uncertainties.md) only, two isolated unknown bytes at file offsets 46658 and 73742. No new structural leads or toolkit issues.

### Round 2 redirect active

Input pass-002 with full commentary. Review R1-tails and earlier rejections.

### Round 2 redirect handoff

Pass-002 unchanged, 262158/262160 classified, two unknown. [R1-tails review](redirect/r2-tails/review.md), [ledger](redirect/r2-tails/ledger.json), [leads](leads.json). Alternate-slot words are transition and patch data. Same-target tail jumps lack a consistent return trailer. Initializer and wrap bound the station table, and terminal returns elsewhere have executable predecessors. Neither PRG5 [46658,46659) nor PRG8 [73742,73743) has decisive code or generic data evidence. All 21 scenarios visited, no discriminating replay. No proposals or accepted changes. Incomplete pending coordinator review.

### Coordinator rejection review and final editorial check

I accept the [round 2 rejection review](redirect/r2-tails/review.md) for pass-002. Checked input bytes and the assembled control flow. The PRG5 jump leaves no new return address, and DrawBouncers balances the saved fields before returning. The comparable JSR sequences need their returns, while other jumps to this target lack the trailer. PRG8's two repeated six-pair sets and both index wraps support the 24 bytes only. The following FF has a bank-end precedent that the isolated 60 lacks. Other bank-terminal returns follow code. Neither byte has a direct or biased word in its scene slot. I checked the alternative hits against bank 11's FE command stream and the B631 count and two triples ending at B638. Those operands supply no return dispatch. An orphan RTS and a residual parameter remain credible for each byte. These conclusions do not require observed entry. No productive revised inference or route remains. Terminal incomplete on structural evidence, no new leads. Final commentary acceptance in progress on pass-002.

### Pass-002 final commentary acceptance

[Editorial findings](../commentary/progress.md) include the one-store final object reset, ten-byte shot reset and five-band intro transfer. [Audit](../commentary/audit.json) passed all 1,446 regions and 1,872 units with a fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). Structural result unchanged, terminal incomplete at 262158/262160 with the two R1-tails bytes explained. No archive action.

## Terminal handoff for The Krion Conquest

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The rounded figure leaves structural classification incomplete. Final input and output are [pass-002](pass-002-verification.json). The configured binary validated the store and portable map. Both match the checkpoint and frozen commentary inputs. Of 47,409 code bytes, 10,276 were observed, including artificial scenarios. The other 37,133 code bytes and all 214,749 non-code bytes have static evidence. [Lead history](leads.json) ends with R1-tails exhausted at offsets 46658 and 73742 under the [review](redirect/r2-tails/review.md). Reopen on evidence distinguishing an isolated return from residual data. No outstanding phase work. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) retain redirect findings and earlier commentary handoffs. The three omitted paths are duplicated round-one worker instructions. The final audit covers the 1,444 mapped regions plus the two gaps. Verified source hashes and expanded reading copy against the current tree. No archiving or publication performed.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception for the exact physical complement of pass-002, decimal offset and length [[46658,1],[73742,1]]. Only these two bytes received generic Data with Manual provenance and confidence 0.5 via map.annotate. Meaning unknown. The other 262158 bytes retain their prior evidence and all 1444 prior regions are unchanged. Code remains 47409 bytes including 10276 observed. Data totals 214751 bytes.

R1-tails closed by authorization only. The [prior review](redirect/r2-tails/review.md) remains valid. PRG 5 [46658,46659) at $9632 follows a tail jump before a separate entry. PRG 8 [73742,73743) at $BFFE lies beyond the 24 coordinate bytes before terminal FF. Either could be an isolated RTS or residual data. No new structural proof, gameplay, or reachability claim.

[State](state.json) and [export](../maps/current.json) validated. [Checkpoint](../maps/pass-003.json) and [fresh assembly](../generated/pass-003) passed [byte-identical verification](pass-003-verification.json). [No toolkit issues found](toolkit-issues.md). Commentary remains at pass-002 pending review.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|1022|7170|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|1185|7007|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|3824|4368|8192|0|
|PRG 5|3748|4444|8192|0|
|PRG 6|741|7451|8192|0|
|PRG 7|2100|6092|8192|0|
|PRG 8|1570|6622|8192|0|
|PRG 9|1407|6785|8192|0|
|PRG 10|2447|5745|8192|0|
|PRG 11|5433|2759|8192|0|
|PRG 12|6509|1683|8192|0|
|PRG 13|3861|4331|8192|0|
|PRG 14|6813|1379|8192|0|
|PRG 15|6749|1443|8192|0|
|CHR 0–15 each|0|8192|8192|0|

## Pass-003 commentary handoff

[Current commentary](../commentary/progress.md) covers all 1,446 regions and 1,872 unit records after physical reconciliation with [round 2](round-2/commentary/). Both manual Data bytes remain of [unknown meaning](../commentary/uncertainties.md). Fresh verification was byte-identical and the reading copy was refreshed. No deferred source or new structural leads. Final editorial review pending.

## Pass-003 redirect handoff

[Ledger](leads.json) closed R1-tails administratively. [State](state.json) matches [pass-003](../maps/pass-003.json) and covers [0,262160) without gaps or overlaps. All 1,444 earlier regions are unchanged. Only the [authorized Manual Data bytes](manual-fallback.md) at [46658](../commentary/source/game.asm#L4979) and [73742](../commentary/source/game.asm#L9409) were added. The [pass-002 review](redirect/r2-tails/review.md) stands. Neither meaning nor reachability was established. Zero unknown bytes, no ready leads or proposals. Final editorial audit pending.

## Round 3 terminal handoff for The Krion Conquest

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The pass-003 map is complete under the user-authorized [Manual Data exception](manual-fallback.md) for [[46658,1],[73742,1]]. Structural evidence covers 262158 bytes. Both $60 bytes remain ambiguous between isolated RTS and residual data. [R1-tails](leads.json) closed by authorization with no new proposals. No further phase work remains.

The configured binary validated the saved state, portable map and pass-003 checkpoint. All three match the frozen commentary inputs. [Checkpoint verification](pass-003-verification.json) and [final source verification](../commentary/verification.json) both reproduced the unchanged input SHA-256 `b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699`. The [strict editorial audit](../commentary/audit.json) passed for all 1446 regions and 1872 unit records. Checked the final source hashes and [reading copy](../commentary/reading-after.asm) against the current tree. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 24 Markdown files under analysis and commentary per scripts/archive.py. Nine additional documents preserve conclusions, both prior commentary handoffs and redirect history. Only six duplicate instruction files are designated for omission. The NES profile is unchanged. No archive, cleanup or publication performed.
