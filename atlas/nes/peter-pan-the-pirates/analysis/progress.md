# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace without a baseline or prior checkpoint. No incoming leads. Verification and output pending.


## Round 1 disassembly, pass-001

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Verified [raw baseline](baseline-verification.json) once. Loaded initialized empty store. Internal map.validate passed, saved state.json and exported maps/current.json. [pass-001 verification](pass-001-verification.json) confirms stock validation and byte-identical generated/pass-001. Current and checkpoint SHA256 be757a8880f228027d5a761f69af6f74416956e064ab0415f08cd0898f6f1dc7. No incoming leads or residual gaps. Structural classification complete, full readability and editorial verification pending. Next review generated source and alternate fragments against [graph](r1/graph.py), especially $DA7C and $E3AF. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

All 167 regions have labels and structural evidence, Static provenance, confidence .99 or .96 for isolated alternate code. Data totals include Image. Internal physical 8 KiB banks start at 16 + 8192*i, CHR follows PRG15.

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 0 | 8192 | 8192 | 0
PRG1 | 0 | 8192 | 8192 | 0
PRG2 | 0 | 8192 | 8192 | 0
PRG3 | 0 | 8192 | 8192 | 0
PRG4 | 0 | 8192 | 8192 | 0
PRG5 | 0 | 8192 | 8192 | 0
PRG6 | 0 | 8192 | 8192 | 0
PRG7 | 0 | 8192 | 8192 | 0
PRG8 | 0 | 8192 | 8192 | 0
PRG9 | 1907 | 6285 | 8192 | 0
PRG10 | 0 | 8192 | 8192 | 0
PRG11 | 3518 | 4674 | 8192 | 0
PRG12 | 139 | 8053 | 8192 | 0
PRG13 | 0 | 8192 | 8192 | 0
PRG14 | 8042 | 150 | 8192 | 0
PRG15 | 5243 | 2949 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
CHR4 | 0 | 8192 | 8192 | 0
CHR5 | 0 | 8192 | 8192 | 0
CHR6 | 0 | 8192 | 8192 | 0
CHR7 | 0 | 8192 | 8192 | 0
Total | 18849 | 177775 | 196624 | 0

[Scenarios](scenarios.json) and [gameplay](gameplay.md) distinguish 2530 sampled natural opcode offsets from 3180 total unique offsets including artificial trials (6719 instruction bytes combined). All sampled starts and bank identities match the static graph. No aggregate drops. Detail deliberately discarded at capacity zero. Initial 30-frame trace timing probe hit a 10s timeout and was discarded before restarting. Neutral startup was initially accidental because the single-button protocol form was ignored. Corrected to full buttons arrays as in [play helper](r1/play.py). Retries across selectors used clean title snapshot, cleared trace and explicit inputs. The manual presses and stage edits agree on the loading contract. Longer normal play gave forest enemy contact opportunity. No new structural gaps surfaced in later trials.

[Classification script](r1/classify.py) documents the original empty-store build, do not append it to saved state. Scripts use PRG-relative indices until annotation (+16 for physical offsets). Boot [discovery](r1/base.py) yielded 14 candidates and 2 references, no diagnostics. Direct CFG closure extends past mapper barriers using inspected board contracts. Reset writes MMC1 reset and $1E, C434 callers only use $1E/$1F so upper [14,15] fixed, lower slots unspecified for fixed routines. C448 serial writes select 16 KiB bank via five bits. C07C/F1A1 call with 5 for [10,11], C144/15D, C298, D309, E79F, FEA6, FF56/78 use 4 for [8,9]. D505 temporarily selects 6 for [12,13] note services then restores $0643. No indirect JMP in graph. Direct branch, JSR, JMP and fallthrough instruction extents agree with analysis.decode throughout. RAM writes gave no ROM evidence by themselves.

Isolated paths in graph.fragments have inferred entry contracts only. BA21/35 test sprite bounds then converge on same hide/return. DA7C skips to an existing movement handler with the same DCCB call/DC4D exit as DAFF. DC47 matches the life-loss tail at DE83. DE68 transforms facing before the shared direction compare. E3AF converts a zero-based A to one-based before common RTS, beside the bounded remainder routine. Exact aligned gaps, matching state/flags, nearby duplicate behavior and shared exits favor alternate code over embedded constants. No caller or execution claimed. Other gaps resolve to screen pages, tile backing, stage arrays, sprite layouts, sound streams, controller masks, vectors and constant runs using consumers and patterns detailed per region. Roles do not imply every byte actively used or exact original table organization.

### Round 1 final label revision, pass-002

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Label revision](r1/labels.py) replaces address placeholders with role names, leaving uniform data unlabeled. 167 evidence annotations and 159 labels. Counts and reachability above unchanged. F54B ends 4,4,5 selecting ship screen banks with twelve $400 nametables each through AFFF, then B000 code. F4C7 gives page limit 11. Updated map.validate, save and export passed. [Verified pass-002](pass-002-verification.json) rebuilt byte-identically, map SHA256 91ff3e556ba3fd39dcfcb85dab8cdcff9efa9230d589f29cda63400cd9477018. Use generated/pass-002 for commentary. No new leads, no toolkit issues found ([report](toolkit-issues.md)).

## Round 1 — commentary active

Input pass-002 verified. No incoming leads. Full source review and verification pending.

## Round 1 commentary complete

[Handoff](round-1-commentary.md) on pass-002. All 167 regions and 392 units reviewed, 0 deferred, [verify](../commentary/verification.json) byte-identical and reading copy refreshed. No incoming leads or structural changes. Cross-bank calls clarify some alternate seeds. Redirect next, final editorial audit pending.

## Round 1 — redirect active

Input pass-002, [commentary handoff](round-1-commentary.md), no incoming leads. Check remaining structural and caller questions.

## Round 1 redirect complete, pass-002

[Attempt r1-edges](redirect/r1-edges/review.md) compared direct control flow and stack depth against the internal map and followed writer, palette and bank contracts. Exact residual [] across 196624 bytes, 100% classified. No classification edits, proposed or accepted bytes, or new execution observations. [Ready IDs](leads.json) R1-facing, R1-music and R1-colors correct direction, bank switch and palette evidence. Return together to disassembly for metadata validation, then commentary and redirect. No other actionable gaps. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly active

Input pass-002. Verify R1-facing, R1-music and R1-colors together. Reconcile stage limits with cartridge.

## Round 2 disassembly, pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Loaded pass-002 state, verified [three leads](leads.json) against physical ROM and applied metadata only via map.annotate. [Static checks](r2/check.py) verify exact changes and byte counts. Fixed slots [null,null,14,15] unless specified. Supersedes earlier D505 and direction references.

- R1-facing verified. DE68 XOR 2 yields 3 or 0 on 1 or 2. Both miss CMP #1 and store 1 to $32. Renamed 139 AlternateFacing. No entry claim.
- R1-music verified. D505 writes $4003 and returns. D509 loads 6 for D50B JSR C448. D541/D548/D54F transfer to 9196/91CC/9200 in [12,13,14,15]. D51F restores from $0643. Corrected 111–113 and clarified 110 track indexing.
- R1-colors verified. C67F clears scroll and PPU address. Five distinct immediate bases and nine FDA6 words cover [FBD8,FDA6) in 33-byte steps matching E0DD copy to $2007. Corrected 154 and clarified 155 index origin.

CB0A clamps stage before TAX. CB13 reads $0B (11) from $F4C7,X, then CB16 stores it at RAM $38. Clarified 150 and ship pages 66–77, 87–98. All 167 physical intervals, contexts and Static confidence unchanged. Header 16/0 classified/unknown. PRG0–15 and CHR0–7 each 8192/0. PRG9/11/12/14/15 contain 1907/3518/139/8042/5243 code bytes respectively, all other bytes data including images. Total 18849 code and 177775 data.

Reused [routes](scenarios.json) through later stages, artificial final contact and victory. No new runtime observations. Further selector variants repeat established loaders and cannot resolve a new structural question. No retries warranted absent contrary evidence. map.validate passed, saved state.json and exported maps/current.json. [Verified pass-003](pass-003-verification.json) byte-identical, map SHA256 7ce72741667b50f5c0d468671f55b1ace7daadc103702c972459ac3b5d74b21a. Next reconcile commentary with generated/pass-003 and verify, then redirect and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-003 after three verified corrections. Carry valid review across unchanged intervals.

## Round 2 commentary complete

[Handoff](round-2-commentary.md) on pass-003. All 392 units across 167 regions reviewed, 196624 bytes classified and zero unknown. All three leads reconciled. Fresh commentary verification byte-identical and reading copy refreshed. No new execution observations or map changes. Next phase is redirect. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect active

Input pass-003 and [current commentary](round-2-commentary.md). Recheck corrected evidence, no unconsumed leads.

## Round 2 redirect complete, pass-003

[Review](redirect/r2-reconcile/review.md) confirms [three verified leads](leads.json), no new proposals. All 196624 bytes classified, zero unknown. No map changes or new runtime claims. Both existing verification reports byte-identical. Proceed to editorial audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal handoff — whole ROM complete

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Pass-003](pass-003-verification.json) is final. The configured binary validated [state](state.json) and [portable map](../maps/current.json) again. Static evidence covers 18849 code bytes and 177775 data bytes. Natural and assisted execution samples remain separate in [scenarios](scenarios.json), including artificial victory. No claim of exhaustive play or natural use of all paths. [Three leads](leads.json) verified and no outstanding proposals after [redirect](redirect/r2-reconcile/review.md).

[Editorial review](../commentary/editorial-audit.md) clarified the demo timer. The [final audit](../commentary/audit.json) passed all 167 regions and 392 units, rebuilt byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). [Source](../commentary/source/game.asm) and [remaining uncertainties](../commentary/uncertainties.md) are local. No toolkit issues found ([report](toolkit-issues.md)). [Archive options](../archive-options.json) retain both handoffs, investigation and review records. Superseded generated instructions are excluded. No archive, cleanup or publication performed.
