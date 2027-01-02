# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001 (incomplete)

No incoming leads. [Replay checklist](scenarios.json), [game identification and route hypotheses](gameplay.md), [toolkit issue](toolkit-issues.md), [checkpoint](../maps/pass-001.json), [verification](pass-001-verification.json). The following scripts are historical evidence. [Classifier](pass1/build.py) expects the original empty store and writes state, so do not rerun it against current work. [Traversal](pass1/cfg.py), [contexts in input order](pass1/args), [reference review](pass1/check.py), [candidate scan](pass1/scan.py), [small gaps](pass1/more.py) and [counts](pass1/count.py) retain methods. Internally script variable i indexes PRG only, add $10 for physical file offset. All reported residuals below include header.

**Banks and roots.** Initial [0,1,14,15]. $E637 selects register 6 then 7 with consecutive values, lower four bits effective. Seven 16K pairs carry self-selectors at $8000 and $BFFF accessed via $E672/$E64E. $EA67/76 and $EA80/88 save and restore. $E696 updates CHR slots. High bank entries use null lower slots for static code unless observed. Actual contexts retained in pass1/*.json including RAM IRQ stub, excluded from ROM coverage. analysis.pointers on $2000A count 3 confirmed reset and NMI high slots and RAM IRQ. analysis.discover_context (300 requested instructions, first 30 candidates) inspected ordinary vector flow and PPU refs, no initial diagnostics. Supplemented with toolkit opcode decoding and local traversal using contextual fetches, explicit wrapper pairs and branch/stack checks. Bank-crossing instructions at file $1600F and $1E00F resolve consecutive slots in their pairs. No overlapping instruction starts or unsupported opcode diagnostics in accepted graph. Unconditional loops stop fallthrough where flags force the branch ($E062 follows loop terminating at X=0 and pair 10 $A97C follows LDY #4).

**Dispatch.** $E789 pulls the JSR return address, indexes little-endian inline words with A*2+1 and jumps via $1A. 25 barriers, counted using adjacent handler starts, domains and paired selector array $F24D. No erroneous inline fallthrough. Other explicit dispatch lists in cfg.py use indexed low/high loads followed by indirect JMP or IRQ operand copy. Examples include pair 4 $8038/$8052 to $8001 through $10, pair 12 $945E/$9EE4/$AF7F into JMP ($00), and audio pair 0 $8B65 indexing $8B7C after subtracting six. Repeated short words, neighboring entries and coherent targets constrain these handler groups. Cases do not imply every selector occurs. Pair 4 $844C searches object slots, $9D3F derives signed motion from indexed fields. Pair 8 $ACDE and $AD14 consume pad bits and update coordinate arrays. Fixed $E6F7 sets up the multiply loop, $E9BB masks PPU control, $F7C8 toggles the $F0 latch. Entry contracts independent of natural calls. Scan inspected remaining data for embedded code, return/branch conflicts and indexed consumers, including bodies that did not require a caller. Repeated tile sequences, fixed-point increments, numeric gradients, split pointer/record regions, uniform runs and audio streams support generic data without claiming exact original object layout. For short gaps, adjacent terminating paths and incompatible local instruction sequences support isolated values. Tiny return-shaped conflicts retained. CHR classified as dedicated graphics space per cartridge geometry.

**Gameplay.** No ready leads. [Scenarios](scenarios.json) cover replay, budgets and images. First full-trace timing test exceeded 20 s, replaced with windows on deterministic frames. Zero event capacity discards all details intentionally, no aggregate drops. 9,104 distinct physical instruction starts on normal paths including split-screen. Further 1,568 sampled after edits only, all also independently contained in static closure from ordinary fetches plus vector, IRQ and indirect dispatch contracts (checked excluding artificial roots). 26,866 instruction starts total in map. Ending reached via $A2C3 records in pair 4, $9C90 and $A341 in pair 2. Additional late encounter samples after helicopter added only 10 and 17 new starts on those individual branches. Split-screen skip omitted initialization and corrupted visuals, replaced by normal play through active dogfight. No natural success claim for bosses, carrier or ending. Further broad control permutations unlikely to discriminate remaining gaps.

**Questions for redirect.** Physical inclusive. Check $0458D–E (RTS/DEY after RTS, next indexed data at $857F), $0845B (RTS after object field table), $0B2BB (RTS before $B2AC data), $17D56–7 (RTS/00 before $BD48 records), $1F55F (RTS just after three mode words), $1F7F3 (RTS between latch paths). Examine alternate entry contracts or indexed extents before deciding. $1E1D4–6 looks like timing JSR $E1C7 returning to RTS between a JMP and the branch convergence point. Need discriminate intentional cycle delay versus incidental bytes via parallel raster paths. No automatic inference from opcode legality, recovered map fidelity or lack of visits. Review adjacent generic blocks if independent control flow changes. Disassembly easy gains exhausted, full source commentary and redirect pending.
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

## Final pass-003 bank totals

All offsets include the header. Data includes all non-code classifications. Manual is a subset of Data. Each CHR bank has the same totals.

| Physical bank | Code | Data | Manual | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 3456 | 4736 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 4386 | 3806 | 0 | 0 |
| PRG 3 | 2357 | 5835 | 0 | 0 |
| PRG 4 | 7108 | 1084 | 1 | 0 |
| PRG 5 | 5221 | 2971 | 1 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 4942 | 3250 | 0 | 0 |
| PRG 8 | 2182 | 6010 | 0 | 0 |
| PRG 9 | 2473 | 5719 | 0 | 0 |
| PRG 10 | 6897 | 1295 | 0 | 0 |
| PRG 11 | 5211 | 2981 | 1 | 0 |
| PRG 12 | 2198 | 5994 | 0 | 0 |
| PRG 13 | 5037 | 3155 | 0 | 0 |
| PRG 14 | 64 | 8128 | 0 | 0 |
| PRG 15 | 6249 | 1943 | 2 | 0 |
| CHR 0–15 each | 0 | 8192 | 0 | 0 |
| Entire file | 57781 | 204379 | 5 | 0 |

Execution sampling remains 11,483 of 26,867 instruction starts, including 2,379 seen only after artificial edits. No new execution is inferred from the manual batch.
