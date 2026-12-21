# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly underway

Initialized workspace, no input checkpoint or prior leads. Initial free space 23 GiB, no scratch directory.

Round 1 intermediate saves (superseded by final map below). Initial inspect matched workspace SHA. [Raw baseline](../maps/baseline.json) verified byte-identical, map SHA cfdb87b83a80430732d6cec24a52b67df71553274b5d5dc536f3869ea078285b. [Base map](d1/base-map.json) validates iNES sections, vectors and long FF runs. [Code batch](d1/apply.py) validated 172261 classified including previous data, 89899 still unknown before data review. See [scan](d1/scan.py) for complement. Traces from clean boot, stage and boss branches, plus structural dispatch review. No prior leads.

## Round 1 disassembly · incomplete

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

[Internal state](state.json) and [current export](../maps/current.json) validated. [Pass 001 map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm) and [verification](pass-001-verification.json) confirm byte-identical SHA-256 82a9aaa2d9b390bfb9961f5f97d4ff9c370a480f846b637d5412ed36bbac0631 and map SHA-256 b6aefb3cf2e7fe0f1408489f79cc20aac3b5ace5dfde4926c44f4b4394409bc9. 937 regions with structural evidence, 43 labeled. No editorial pass yet. Code 27082 bytes. Sampled execution across all scenarios gave 5936 distinct ROM starts including edited runs. Observed regions account for 12649 instruction bytes, excluding alternate entries rendered as static BIT.

| Physical area | Code | Data incl. images/text | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 462 | 7730 | 0 |
| PRG 7 | 1116 | 7076 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 5056 | 3134 | 2 |
| PRG 11 | 2195 | 5997 | 0 |
| PRG 12 | 3209 | 4982 | 1 |
| PRG 13 | 1131 | 7061 | 0 |
| PRG 14 | 7164 | 1023 | 5 |
| PRG 15 | 6749 | 1440 | 3 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

No input leads. See [investigation](investigation.md) for residuals, [routes](scenarios.json) for natural opening, edited five-world samples, four boss loops and ending, and [toolkit report](toolkit-issues.md) for one missing feature (alternate overlapping starts), no confirmed or suspected bugs. Proceed to commentary on all source, then redirect on audio overlap, isolated returns, JMP and trailer. No classification completion claim. 23 GiB free at handoff. No scratch tree.


## Round 1 · Commentary underway

Input pass-001, verified identical. Coordinator confirmed eight gaps totalling 11 bytes from state and reported rounded percentage. No inbound redirect leads.

### Round 1 · Commentary handoff

[All current source reviewed](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json). No deferred classified ranges. All 11 unknown bytes retain explanatory notes. [Redirect questions](../commentary/uncertainties.md) include the reloaded emitter index at $CCA5 and the separate $91 noise command paths. Phase map unchanged. Editorial acceptance remains pending.

## Round 1 · Redirect underway

Input pass-001 with matching frozen map and freshly verified commentary. Investigate eight gaps and map corrections from commentary. No prior lead IDs.

### Round 1 redirect handoff · r1

Input pass-001 b6aefb3cf2e7fe0f1408489f79cc20aac3b5ace5dfde4926c44f4b4394409bc9. [Plan](redirect/r1/plan.md), [exact eight-gap ledger and rejection review](redirect/r1/review.md), [leads](leads.json). No classification edits. 262149/262160, 11 unknown. Propose six Static bytes in R1-BURST, R1-COLUMN and R1-SCORE plus map corrections R1-DEMO, R1-CLOCK and R1-MAPS. Stream parsing and stacked exit tests leave R1-NOISE and R1-RET blocked (five bytes). Two [preset visits](scenarios.json) supplemented existing world and ending evidence. Independent review next, followed by commentary and redirect. 23 GiB free, no scratch tree.

## Round 2 · Disassembly underway

Input pass-001. Review six ready R1 leads from [r1](redirect/r1/review.md), retaining blocked R1-NOISE and R1-RET history.

## Round 2 disassembly · incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Pass 002](../maps/pass-002.json) validated, [assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to 82a9aaa2d9b390bfb9961f5f97d4ff9c370a480f846b637d5412ed36bbac0631. Map SHA-256 31c41fabae03855833732889094be13742c2ab34335122d9ed98faec9b8e4c78. 976 evidenced regions, 84 labels, 27086 code bytes. [Independent checks and outcomes](d2/review.md), [lead history](leads.json), [routes](scenarios.json). R1-BURST, COLUMN, SCORE, DEMO, CLOCK and MAPS verified Static. No new gameplay or execution claims. Reused pass-001 observed 12649 code bytes and subsequent preset evidence. R1-NOISE file 14A82 and 14C18 and R1-RET 18F4C, 1DE81 and 1DEFA remain unknown, one byte each. [Toolkit report](toolkit-issues.md) has one missing overlap feature limiting alternate views, no confirmed or suspected bugs or checkpoint blocker. 23 GiB free before and after, no scratch tree. Next phase commentary on revised source.

| Physical area | Code | Data incl. images/text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 462 | 7730 | 0 |
| PRG 7 | 1116 | 7076 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 5056 | 3134 | 2 |
| PRG 11 | 2195 | 5997 | 0 |
| PRG 12 | 3209 | 4982 | 1 |
| PRG 13 | 1131 | 7061 | 0 |
| PRG 14 | 7167 | 1023 | 2 |
| PRG 15 | 6750 | 1442 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round 2 · Commentary underway

Pass-002, percentage reported. Carry forward reviewed coverage from pass-001, preserving round 1.

## Round 2 · Redirect underway

Input pass-002, matching verified commentary, five residuals in R1-NOISE and R1-RET.

## Round 2 · Redirect complete, classification incomplete

[Pass-002 rejection review](redirect/r2/review.md) and [ledger](redirect/r2/report.txt) update R1-NOISE and R1-RET. Reviewed overlapping starts independently of successful playback, compared handler families through exits and bounded wrapping portal indices by actual stage records. No ready leads. Zero proposed or accepted. 262155/262160 classified. Five bytes remain at 14A82, 14C18, 18F4C, 1DE81 and 1DEFA. NES-001 still limits overlapping views. Coordinator review pending.

### Coordinator rejection review · pass-002

I accept the [round 2 review](redirect/r2/review.md) after checking [aligned branches, vector targets and portal records](redirect/r2/report.txt), [raw words](redirect/r1/report.txt), the corresponding source blocks and the toolkit mapping and decoder checks. Both $2C bytes follow intro loads, strong evidence of attempted skips even if no song needs them. Each three-byte decode leaves the high $07 operand behind. The validator requires disjoint regions with every view decoding from the same start. Neither truncation nor extending into unsupported instructions preserves both ordinary loads. This rules out faithful Code annotation here, without establishing Data. At AF3C the adjacent probe has a margin exit missing from the attached path. At DE71 the six passive targets begin one byte later. At DEEA sibling movement handlers end at the jump, and the stacked address advances to DEEB. None shares the inclusive return template used at EA44. These facts limit the structural comparison independently of any natural caller. No sound narrower claim or new discriminating experiment found. R1-NOISE and R1-RET remain unresolved. Terminal incomplete classification justified, editorial acceptance pending.

Round 2 commentary output for pass-002 is [documented here](../commentary/progress.md), with [verification](../commentary/verification.json) and preserved [round 1](round-1/commentary/progress.md). No map changes during commentary or redirect.

## Terminal handoff · pass-002 · classification incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounded only. 27086 Code and 235069 non-code bytes, comprising 136101 Data, 98304 Image and 664 Text. [Pass-002](../maps/pass-002.json) matches the validated state, current portable export and frozen commentary inputs. [Checkpoint rebuild](pass-002-verification.json) and [final commentary rebuild](../commentary/verification.json) are byte-identical. [Editorial acceptance](../commentary/progress.md) and [audit](../commentary/audit.json) cover 981 regions and 1297 units. The [reading copy](../commentary/reading-after.asm) reflects the local [source](../commentary/source/game.asm).

See [remaining uncertainties](../commentary/uncertainties.md), [rejection review](redirect/r2/review.md), [lead ledger](leads.json) and [scenario checklist](scenarios.json). R1-NOISE covers physical 0x14A82 and 0x14C18. R1-RET covers 0x18F4C, 0x1DE81 and 0x1DEFA. No ready leads. Retain the [NES-001 report](toolkit-issues.md) locally, one missing feature with no confirmed or suspected bugs. Reopen on faithful overlapping instruction support or independent structural evidence for the isolated returns. The progression evidence includes edited runs and makes no claim of natural completion.

[Document choices](../archive-options.json) preserve both redirect plans and results, the independent second disassembly review and previous commentary handoffs. Only superseded copies of worker instructions are omitted from additional documents. Public metadata checked against [gameplay research](gameplay.md). No archive or publication performed. At handoff 23 GiB free and no scratch directory.

## Round 3 · Disassembly complete under user exception · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user waived structural proof only for the five remaining bytes. Before editing, the validated state, current export and pass-002 matched. The physical complement including the header in the coordinate system was exactly `[[84610,1],[85016,1],[102220,1],[122497,1],[122618,1]]` in decimal offset and length pairs, within the ten-byte cap. Each received its own unlabeled generic Data annotation via map.annotate with Manual provenance, zero confidence and unknown meaning (IDs 993–997).

| PRG bank | Physical offsets (hex) | Evidence-backed bytes | Manual exceptions | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| 10 | 14A82, 14C18 | 8190 | 2 | 8192 | 0 |
| 12 | 18F4C | 8191 | 1 | 8192 | 0 |
| 14 | 1DE81, 1DEFA | 8190 | 2 | 8192 | 0 |
| Each other PRG bank and each CHR bank (8 KiB) | unchanged | 8192 | 0 | 8192 | 0 |
| Header | unchanged | 16 | 0 | 16 | 0 |

262155 bytes retain structural evidence and five count only by authorization. Totals are 27086 Code and 235074 non-code including 136106 Data (136101 supported and five exceptions), 98304 Image and 664 Text. Execution coverage is unchanged. Reused [scenarios](scenarios.json) and [prior review](redirect/r2/review.md). [R1-NOISE and R1-RET](leads.json) remain unresolved as interpretations. The two possible BIT skips overlap normal loads ([NES-001](toolkit-issues.md)). The three possible RTS entries lack independent structural support. No new reachability or non-code evidence.

Validated before and after annotation, saved state and exported the current map. Both match [pass-003](../maps/pass-003.json), preserving all 976 earlier regions exactly. The [checkpoint rebuild](pass-003-verification.json) was byte-identical and the input SHA-256 still matches workspace.json. Hand off 981 regions to commentary for pass-003 review. Prior editorial acceptance applies to pass-002. No new toolkit issues. 23 GiB free.

## Round 3 · Commentary underway

Pass-003 verified. Percentage reported with the [five Manual exceptions](manual-fallback.md) separated. Preserve pass-002 review and reconcile the five changed entries.

## Round 3 · Commentary complete and redirect closeout underway

[Pass-003 commentary](../commentary/progress.md) retained all 976 unchanged reviews and reconciled the five Manual Data entries. Checked the five source changes, 981 regions and 1,297 units against the current inventory. The [fresh rebuild](../commentary/verification.json) matches the input and the reading copy is current. No deferred ranges or new leads. Redirect scope is ledger reconciliation only, with no further investigation authorized.

## Round 3 · Terminal handoff under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Coverage includes 262155 evidence-backed bytes and the [five user-authorized Manual Data bytes](manual-fallback.md). Their structural roles remain unproven. The [redirect closeout](redirect/r3/review.md) took pass-003 as input and left it unchanged. The [ledger](leads.json) preserves six verified leads and the unresolved R1-NOISE and R1-RET hypotheses, with zero ready leads or proposals. Reused the prior rejection review. No new execution or reachability claims. The [scenario checklist](scenarios.json) records artificial progression and remaining gameplay limits. [NES-001](toolkit-issues.md) remains the sole missing feature, with no confirmed or suspected bugs.

The validated [state](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-003.json) and both frozen commentary inputs match exactly. Independently compared both [checkpoint](pass-003-verification.json) and [commentary](../commentary/verification.json) rebuilds with the original ROM. The [strict audit](../commentary/audit.json) passed and the separate editorial status check returned complete. All 981 regions and 1,297 units are reviewed with no uncovered bytes. See [commentary handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) account for all 26 Markdown files under analysis and commentary using the toolkit's selection rules. Eleven additional conclusions and handoffs are selected. Six superseded instruction copies are omitted. The NES profile agrees with the [release and manual sources](gameplay.md). 23 GiB free, no scratch directory found. No archive, cleanup, toolkit changes or publication performed.
