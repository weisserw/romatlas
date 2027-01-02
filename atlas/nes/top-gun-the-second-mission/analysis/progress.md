# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no classified checkpoint or incoming leads. Baseline pending.

Inspection matched workspace. Baseline verified byte identical (map SHA256 8dbc755f8519015c49c73d131c7e5a16a885d8942ff42270c1ad3ef7ee7bbc78). Loaded empty state. MMC3 initial [0,1,14,15]. NMI E8EF, reset E87A, IRQ RAM 03E9 JMP written by E8DE and E5AA. Avoid inline words after JSR E789 which consumes its own return address. See NES-01 in [toolkit report](toolkit-issues.md).

## Round 1 disassembly handoff — incomplete

Verified [pass-001](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [report](pass-001-verification.json). Internal map.validate, save and export succeeded. Checkpoint validation and ca65 rebuild byte-identical, ROM SHA256 ea3eafe036c12c55e452767adea35ec5c3ea29244e7b05e77aa5adaa529edb6b, map 1956fc0a6fa521a238960f6172b316e45af1e06ac1ead4d9ca41c35811b9c7ea. No incoming leads. [Ledger](investigation.md) documents mapper, independent static checks, data inspection, inline barriers and residual questions. [Routes](scenarios.json) include ordinary 1P and 2P combat, artificial later encounters, landing and ending. Distinct ROM starts 9,104 normal plus 1,568 artificial-only out of 26,866 classified instructions. One confirmed input RPC issue with workaround, no blocker, see [NES-01](toolkit-issues.md). Retained 13 MiB pass evidence, about 19 GiB free, no bulk tracing. Next phase full current-source commentary, then redirect on isolated RTS-like gaps and possible raster delay. Rounded percentage does not indicate completion.
ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).
Physical unknown bytes (hex) 0458D, 0458E, 0845B, 0B2BB, 17D56, 17D57, 1E1D4, 1E1D5, 1E1D6, 1F55F, 1F7F3
All 1702 regions have evidence. Code 57778 including 22808 observed bytes. Data 204371

| Bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 3456 | 4736 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 4386 | 3804 | 8190 | 2 |
| PRG 3 | 2357 | 5835 | 8192 | 0 |
| PRG 4 | 7108 | 1083 | 8191 | 1 |
| PRG 5 | 5221 | 2970 | 8191 | 1 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 4942 | 3250 | 8192 | 0 |
| PRG 8 | 2182 | 6010 | 8192 | 0 |
| PRG 9 | 2473 | 5719 | 8192 | 0 |
| PRG 10 | 6897 | 1295 | 8192 | 0 |
| PRG 11 | 5211 | 2979 | 8190 | 2 |
| PRG 12 | 2198 | 5994 | 8192 | 0 |
| PRG 13 | 5037 | 3155 | 8192 | 0 |
| PRG 14 | 64 | 8128 | 8192 | 0 |
| PRG 15 | 6246 | 1941 | 8187 | 5 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 1 — commentary active

Input pass-001, validated byte-identical, 11 unknown. No incoming redirect leads. Full current-source review pending.

## Round 1 commentary handoff to redirect

Pass-001 current-source readability complete. [Reading locations and final source hashes](../commentary/progress.md) cover all bank pairs. The [inventory](../commentary/review.json) has 1,709 reviewed entries, 2,048 unit records and pending editorial audit. Fresh verify byte-identical to ea3eafe036c12c55e452767adea35ec5c3ea29244e7b05e77aa5adaa529edb6b, reading copy refreshed. Representative lines in [reading-after.asm](../commentary/reading-after.asm) include 13347 encounter scheduling, 17483 projection arithmetic, 21565 horizon geometry, 27672 duel separation and 36220 overlay cell lookup.

Classification unchanged at 262149 of 262160. Physical unknowns inclusive in hex are 0458D–E, 0845B, 0B2BB, 17D56–7, 1E1D4–6, 1F55F and 1F7F3. Two [ready leads](leads.json) from commentary. Check cursor-columns at DrawTrackOption with [2,3,14,15] and demo-first-pad at PlayDemoInput with [10,11,14,15]. The demo lead targets only 17D57. Review remaining isolated return candidates and bypassed delay separately. [Uncertainties](../commentary/uncertainties.md) include unconfirmed recording storage and some actor and data meanings. Reuse [NES-01](toolkit-issues.md) full buttons workaround. No new toolkit blocker. Preserve commentary before any new baseline.

Coordinator reading check passed on pass-001. RunEncounterScript explains the byte cursor, hold and retry flags, signed windows, optional palette and partial allocation. MultiplyProjection separates the ninth bit and nibble products. ExpandSpriteFrame traces the frame pointer through group counts, chaining and attribute overrides. No address-derived suffixes found in the checked labels.

## Round 1 — redirect active

Input pass-001 and verified commentary, leads cursor-columns and demo-first-pad. Evaluate all seven gaps.

## Round 1 redirect handoff r1a

Pass-001 unchanged at 262149/262160. [Lead batch](leads.json) proposes six Static bytes, none yet accepted. [Review and exact ledger](redirect/r1a/review.md) combines artificial indexed-read checks for 0458D–E and 17D57 with a newly supported 1E1D4–6 JSR delay contract. Independent review requested in disassembly. Five residual $60 bytes if accepted (0845B, 0B2BB, 17D56, 1F55F, 1F7F3). No discriminating stub vs literal evidence in the additional entry, table and stack comparisons. [Scenarios](scenarios.json) now include credits, Start and restart. No new toolkit blocker.

Round 1 redirect output and Round 2 disassembly active input on pass-001 — cursor-columns, demo-first-pad, raster-return-delay.

## Round 2 disassembly handoff — pass-002 incomplete

[Checkpoint](../maps/pass-002.json), [generated source](../generated/pass-002/game.asm), [verification and hashes](pass-002-verification.json). Loaded pass-001 state, preserved all 1,702 earlier regions, validated, saved, exported and rebuilt byte-identically. [Independent checks](pass2/verify.py) and [results](pass2/result.log) compare immutable ROM, decoding and saved contexts. All three [leads](leads.json) verified Static on [r1a evidence](redirect/r1a/review.md).

* cursor-columns verified at $0458D–E [2,3,14,15]. Cold clear and XOR 1 constrain Y. $853A reads $857D,Y into $069A, matching both Select transitions and adjacent independent control columns.
* demo-first-pad verified at $17D57 [10,11,14,15]. From zero, the duration load and two increments select $BD47 through $BCE5. Replay wait $2D and cursor 2 agree. Neither parity nor recorder supports the previous byte.
* raster-return-delay verified at $1E1D4–6 [null,null,14,15]. The JSR matches both immediate ramp delays. Its operand and its return both target the established $E1C7 RTS, giving two balanced returns with an outer caller and 12 extra cycles. This exact local timing pattern favors code over pointer data. Both mirror branches and the jump bypass it. Actual entry unresolved.

Reused [scenarios](scenarios.json) through carrier, credits, Start and mission restart. No repeated play or new patches. The split shortcut failed but ordinary split combat succeeded. The saved demo, options and terminal windows add 811 distinct ROM starts to the earlier sample. Across these sets 9,104 normal and 2,379 artificial-only starts lie within preexisting Code, out of 26,867 classified instructions now. Observed provenance counts below retain original map assignments. No natural ending claim.

Five isolated $60s remain ambiguous. [Boundary and entry tests](redirect/r1a/review.md) still hold. TypeHealth lacks a supported extra type, DesiredHeights indexes forward, demo uses even offsets, LossTargets consumes its inline return, and the latch tail JMP passes the caller return to audio. None distinguishes a separate RTS from literal residue. No productive gameplay continuation identified. Reopen with independent entry or data constraints. Next reconcile commentary labels TrackCursorColumns, InitialDemoPad and ExtraRasterDelay with the reviewed source and update affected uncertainty notes. One confirmed [NES-01](toolkit-issues.md) input bug, full button lists work, no blocker. Disk 19 GiB free and scratch1 4 KiB.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).
Physical unknown bytes (hex) 0845B, 0B2BB, 17D56, 1F55F, 1F7F3
All 1705 regions have evidence. Code 57781 including 22808 observed bytes. Data 204374

| Bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 3456 | 4736 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 4386 | 3806 | 8192 | 0 |
| PRG 3 | 2357 | 5835 | 8192 | 0 |
| PRG 4 | 7108 | 1083 | 8191 | 1 |
| PRG 5 | 5221 | 2970 | 8191 | 1 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 4942 | 3250 | 8192 | 0 |
| PRG 8 | 2182 | 6010 | 8192 | 0 |
| PRG 9 | 2473 | 5719 | 8192 | 0 |
| PRG 10 | 6897 | 1295 | 8192 | 0 |
| PRG 11 | 5211 | 2980 | 8191 | 1 |
| PRG 12 | 2198 | 5994 | 8192 | 0 |
| PRG 13 | 5037 | 3155 | 8192 | 0 |
| PRG 14 | 64 | 8128 | 8192 | 0 |
| PRG 15 | 6249 | 1941 | 8190 | 2 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 — commentary active

Input pass-002, byte-identical, accepted cursor-columns, demo-first-pad and raster-return-delay. Reuse reviewed material.

## Round 2 commentary handoff on pass-002

[Current-source review](../commentary/progress.md) complete for 262,155 classified bytes. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. All 1,710 inventory entries reviewed, including [five explained unknowns](../commentary/uncertainties.md). [Round 1](round-1/commentary/progress.md) preserved. Three new Static ranges integrated. Raster delay entry and full demo playback remain unconfirmed. No new structural lead or deferred readability work. Whole-ROM classification incomplete and editorial audit pending.

Coordinator reading check passed for biased demo sample fetch, pad vs duration termination, PPU palette and queue paths and delay contract. Earlier algorithm review retained.

## Round 2 — redirect active

Input pass-002 and current commentary, no new leads. Reassess five residuals in light of accepted evidence and r1a review.

## Round 2 redirect handoff — r2a incomplete

Pass-002 unchanged. [Rejection review and exact ledger](redirect/r2a/review.md), [sibling comparisons](redirect/r2a/check.log), [lead history](leads.json). No ready leads or proposals. The nearest parallel at $B3D0 has a fifth maneuver contract absent at $B2AB. The latch tail and demo loop have no equivalent return convention. Five isolated bytes remain ambiguous at file $0845B, $0B2BB, $17D56, $1F55F and $1F7F3. Bank totals above and sampled execution unchanged. Broad progression reviewed through credits and restart. One confirmed [NES-01](toolkit-issues.md) with workaround, no blocker. Coordinator review pending.

## Round 2 coordinator rejection review — terminal incomplete, editorial acceptance active

Checked [r2a comparisons](redirect/r2a/check.log), [r1a reference results](redirect/r1a/audit.log) and assembly against both reviews. In particular ChooseBankCorrection assigns equality to subtraction. The similar ending near HoldOpponentAngles has a separately encoded fifth action, while the comparison tree exhausts its cases in four. The shared store and return do not identify a following byte. DispatchInline consumes its own return, PlaySound does not return to the latch gap, and the demo cursor retains even parity. The nearest type-health read would cross the associated handler domains. These exclude the proposed ordinary consumers, without proving non-code. Unlike the accepted timing call there is no encoded target plus matching local timing or table relationship to distinguish a return from residue. Selection on opcode value invalidates treating the scattered five as a repeated data pattern. No supported revision or new discriminating route remains. Accept [r2a review](redirect/r2a/review.md) with five unknowns on pass-002. No new leads. Proceed to final editorial acceptance only.

## Terminal handoff — Round 2, classification incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The rounded percentage includes 57,781 code and 204,374 non-code bytes. The [final checkpoint](../maps/pass-002.json), current map, store and frozen commentary inputs share SHA-256 e0594860d42fb0b706b3b9d3040b03a66992da2c2fa778b8cb984b77603fb674. Both validators returned ok. Verified non-overlap, region evidence, exact complement and all three [lead outcomes](leads.json). Five ambiguous $60s at physical hex 0845B, 0B2BB, 17D56, 1F55F and 1F7F3 remain after [rejection review](redirect/r2a/review.md). Execution samples cover 11,483 of 26,867 starts including 2,379 artificial-only. All [scenario](scenarios.json) evidence paths resolved.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed on current source, 1,710 regions and 2,054 units. Confirmed refreshed [reading copy](../commentary/reading-after.asm), source hashes, original ROM identity and byte-identical verification. [Uncertainties](../commentary/uncertainties.md) remain. One confirmed [NES-01 input issue](toolkit-issues.md) with workaround, no blocker. [Archive options](../archive-options.json) retain both redirect plans and reviews plus prior commentary conclusions. Only duplicate historical instructions omitted. Nine extra Markdown paths reconciled. No archive, publication or cleanup performed. 19 GiB available, scratch1 4 KiB.

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Preflight and annotations](pass3/manual.py) confirmed the exact pass-002 complement and original ROM hash. [Validation log](pass3/result.log), [checkpoint](../maps/pass-003.json) and [byte-identical rebuild](pass-003-verification.json). Current map, internal state and checkpoint share SHA-256 5693dcf87293236511440aca695c923b5f852d16f2bdacb1c76d51c9cb1c1ab5. All 1,705 prior regions preserved.

The user authorized generic Data for this exact batch without further research or proof. IDs 1706–1710 carry Manual provenance and zero confidence in a structural inference. Each physical range below is one byte including the header in offset calculations. Each $60 remains ambiguous between possible RTS and residue, with unknown meaning and no execution claim. [Prior review](redirect/r2a/review.md) remains applicable.

| Offset | Hex | PRG bank | Prior ambiguity |
|---|---|---|---|
|33883|$0845B|4|Beyond the 24 defaults|
|45755|$0B2BB|5|After four exits and before the height table|
|97622|$17D56|11|Odd index skipped by demo playback|
|128351|$1F55F|15|Inline dispatcher removes the return address|
|129011|$1F7F3|15|Audio tail jump and release branch bypass this position|

57,781 code and 204,379 non-code bytes include five manual assignments. Independent evidence still covers 262,155 bytes. Header 16/0 classified/unknown. PRG banks 0–15 and CHR banks 0–15 each 8192/0. PRG banks 4, 5, 11 and 15 gained 1, 1, 1 and 2 Data bytes respectively. No new research, gameplay or [lead](leads.json) changes. All three earlier leads remain verified. [NES-01](toolkit-issues.md) remains one confirmed input bug with workaround, no blocker. Next review current commentary and editorial artifacts against pass-003.

## Round 3 commentary accepted, redirect closure pending

Input and output pass-003. [Commentary handoff](../commentary/progress.md) covers 1,710 reviewed regions and 2,054 units. [Verification](../commentary/verification.json) byte-identical. No leads consumed or added. Compared the [reading copy](../commentary/reading-after.asm) to pass-002. Only the five Manual sites changed, with uncertainty preserved. Traced PlayDemoInput through held samples, fresh edges and termination, DispatchInline through the stacked address bias, DrawSceneIrq through single and double page changes and selector restoration, and BankUntilExhausted through high-byte underflow, signed step and quadrant wrap. The comments and symbols explain these stages locally. No deferred repairs.

## Round 3 redirect closure — r3a

[Pass-003](../maps/pass-003.json) matches current and covers 262,160 bytes without overlaps or gaps. All 1,705 earlier regions are unchanged. The five single-byte Manual Data assignments above close the map by user direction. Their meaning remains unknown. The [r2a rejection review](redirect/r2a/review.md) still applies because neither the assignments nor the [commentary changes](../commentary/progress.md) supply evidence distinguishing a latent return from residue. No new execution or research. [Lead ledger](leads.json) retains three verified leads, zero ready, added or updated. No further disassembly proposed. Final editorial acceptance pending. Disk free 19 GiB, scratch1 4 KiB.

## Round 3 terminal handoff under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) is the final input and output of editorial acceptance. Evidence supports 262,155 bytes. The remaining five are user-authorized Manual Data with unknown meaning at decimal [offset,length] pairs [[33883,1],[45755,1],[97622,1],[128351,1],[129011,1]]. Each $60 remains ambiguous between an isolated return and residue. See [bank totals and conclusions](investigation.md) and [r2a review](redirect/r2a/review.md). No further lead changes after r3a.

Confirmed original ROM identity, exact non-overlapping coverage, unchanged prior regions, validated store and portable map, matching frozen inputs, [checkpoint rebuild](pass-003-verification.json) and [current-source rebuild](../commentary/verification.json) byte-identical. [Strict audit](../commentary/audit.json) passed, source digests and [reading copy](../commentary/reading-after.asm) match. Editorial status complete for 1,710 regions and 2,054 units. [Review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) retained. [NES-01](toolkit-issues.md) remains one confirmed input bug with workaround, no blocker.

Checked scripts/archive.py selection rules. [Options](../archive-options.json) retain the fallback and verified NES profile. All 15 additional Markdown files accounted for, nine selected and six duplicate instructions omitted. No archive execution, cleanup, toolkit edits or publication. Free space 19 GiB, scratch1 4 KiB.
