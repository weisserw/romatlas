> Current result supersedes the historical pre-fallback result below: [manual-fallback-final-handoff.md](manual-fallback-final-handoff.md). Prior record retained.

> Superseded current result: see [manual-fallback-final-handoff.md](manual-fallback-final-handoff.md). The historical pre-fallback result below is retained unchanged.

# Terminal handoff — justified incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

The percentage rounds up from 99.99694842844065%; ROM classification is **INCOMPLETE**. Five sequential disassembly/commentary/redirect rounds reached the documented terminal-incomplete research handoff after the required primary-evidence rejection review. No ready lead or interrupted useful investigation remains. This does not claim that the blocked overlap work is solved, that every possible research method is exhausted, or that the game/hardware is fully compatible.

## Current artifacts and verification

- Final checkpoint: `pass-005-disassembly`; [portable map](../maps/current.json), [checkpoint map](../maps/pass-005-disassembly.json), local [internal state](state.json). Map/state SHA256 `45e75dd788df12c61e82d395cfda7b34851eabb93e4313c9ba5bb008ab256f24`.
- Classified totals: 44,651 Code, 86,429 Data, 131,072 Image bytes. Exact per-bank/provenance counts and residuals are in [final counts](round05-review/final-counts.json).
- [Checkpoint verification](pass-005-disassembly-verification.json) rebuilds byte-identically. Fresh configured-binary store/map validations passed: [structural validation](final-structural-validation.json).
- Current local readable source: [game.asm](../commentary/source/game.asm), [symbols](../commentary/source/constants.inc), [reading copy](../commentary/reading-after.asm). Final editorial acceptance passed: [judgment](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [verification](../commentary/verification.json), [editorial handoff](final-editorial-handoff.md).
- All 1,394 scaffold rows and 887 unique meaningful units are reviewed. The final audit counts 1,669 nested unit records because shared units occur in multiple regions; that is not a unique routine count. Five missing links to already-reviewed units and established-role alias gaps were corrected, then independently rebuilt. The initial audit failure is retained locally.
- Original ROM SHA256 remains `6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e`. Input, toolkit, maps and classification were not changed during final editorial acceptance. Prior commentary trees, checkpoints, investigation plans/results and evidence remain local and preserved.

## Exact residual and resumability

Physical intervals below are end-exclusive and include the 16-byte header. CPU aliases require the bank contexts in the [exact residual ledger](redirect/round05-20261204-a/residual.json).

| Physical range | CPU | Bytes | Disposition |
|---|---|---:|---|
| 0x105D7..0x105D8 | 0x85C7 | 1 | Isolated return versus scalar/layout ambiguity |
| 0x11F62..0x11F63 | 0x9F52 | 1 | Isolated return versus scalar/layout ambiguity |
| 0x11FC3..0x11FC4 | 0x9FB3 | 1 | Separator versus exceptional overlapping code ambiguity |
| 0x12D6C..0x12D6E | 0xAD5C | 2 | Scalar pair versus unofficial no-op prefix ambiguity |
| 0x1C642..0x1C643 | 0xC632 | 1 | NES-001 overlapping-entry representation blocker |
| 0x1CCFD..0x1CCFE | 0xCCED | 1 | NES-001 overlapping-entry representation blocker |
| 0x1E17F..0x1E180 | 0xE16F | 1 | Isolated zero versus exceptional BRK/trap ambiguity |

Six bytes remain structurally ambiguous. Two bytes have positive overlapping-opcode evidence but cannot be faithfully represented alongside existing interior TAY/LDY entries and their provenance in the current supported model. [NES-001](toolkit-issues.md) is a missing feature, not an implemented fix or full compatibility claim. Preserve the existing entries. Toolkit implementation requires separately authorized work; no toolkit edit is authorized here. These two ranges remain explicitly blocked and resumable, not terminal success.

The [formal rejection review](redirect/round05-20261204-a/rejection-review.md) and [coordinator review](coordinator-rejection-review.md) state each claim, decisive primary artifacts, actual scope of counterexamples, combined constraints and strongest alternatives. Failed ordinary stack paths were not treated as Data proof. Natural callers, semantic names and complete specific table schemas were not universal requirements. Corrected narrower inferences were returned to redirect and independently accepted in later rounds. No useful corrected test remains under current evidence; reuse the sound review on unchanged premises rather than cycling automatically.

Reopen the corresponding range for new structural evidence, a justified discriminating method or a faithful overlap representation. Keep unknown bytes unknown until supported. Start a fresh server only if new runtime work is actually useful; load current state, import a cited durable snapshot and reassert inputs. No live worker/server is needed for this handoff.

## Gameplay and retained limits

[Scenarios](scenarios.json) preserve natural USA play and bounded artificial China/Japan/Italy/Egypt, final-room/form and timed ending/credits routes, including actual execution, exact patches, budgets, captures and snapshots. The ending reached stable The End. Artificial visits do not establish natural progression or defeat. The old boss-deferred checklist entry is retained in history and superseded by the existing final-form visit; [progression check](final-progression-check.json) confirms cited evidence paths exist. Exact game semantics, units, actions, sound names and generic-data partitions remain uncertain where the source says so.

## Archive preparation only

The toolkit `scripts/archive.py` document-selection contract was inspected. [archive-options.json](../archive-options.json) explicitly selects additional final analysis/commentary and historical findings/handoffs; only duplicate historical instruction snapshots are classified for omission. [Document-selection audit](archive-document-selection-audit.json) accounts for every unrecognized Markdown file under analysis/commentary and records why omissions are disposable. No final conclusion or required handoff was omitted to make selection pass.

**No archive execution, cleanup, deletion, commit, publication or external sharing was performed.** Input, internal state, traces, restored source and assets stay local. Only the platform's supported ROM-free portable mapping is a sharing deliverable; internal state is not a portable map.
