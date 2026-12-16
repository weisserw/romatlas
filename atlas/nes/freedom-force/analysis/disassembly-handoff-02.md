# Disassembly02 handoff — incomplete ROM; ready for full current-source commentary

ROM classification: 74.82% (196152 / 262160 bytes classified; 66008 bytes unknown).

Checkpoint **pass-002** ([verification](pass-002-verification.json)), mapSHA256 `acce36ceaa0828ee44d15e364ece76870d6501f6b8461d3a9f07bd38477f9b26`. Byte-identical generation/rebuild passed using configured unchanged release binary; ROM unchanged. Saved internal [state](state.json), portable [current map](../maps/current.json), [generated source](../generated/pass-002/game.asm). Preserve existing commentary/source and review history; next commentary reconciles all current source, coordinator manages redirect.

Accepted original48182 proposed unknown bytes plus4173 connected data bytes =52355 new:12022 Static code+40333 Static data. All370 prior regions/IDs/annotations preserved; total591 regions,21055code,175097noncode. Observed7155/Static13900 code bytes; no new runtime or Observed promotion. All196152 classified bytes carry nonempty evidence/structural comments.

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 582 | 621 | 6989 |
| 1 | 0 | 2000 | 6192 |
| 2 | 136 | 462 | 7594 |
| 3 | 1710 | 0 | 6482 |
| 4 | 0 | 8192 | 0 |
| 5 | 1355 | 0 | 6837 |
| 6 | 0 | 8192 | 0 |
| 7 | 1541 | 0 | 6651 |
| 8 | 297 | 513 | 7382 |
| 9 | 0 | 0 | 8192 |
| 10 | 937 | 7168 | 87 |
| 11 | 0 | 8192 | 0 |
| 12 | 5621 | 2475 | 96 |
| 13 | 3987 | 4205 | 0 |
| 14 | 2860 | 782 | 4550 |
| 15 | 2029 | 1207 | 4956 |

Header16 Data; CHR0–15 each8192Image/0unknown. [Exact residual complement](disassembly-02/unknown-final.json):92ranges/66008unknown. Exact [per-bank](disassembly-02/per-bank-counts.json) and [lead counts](disassembly-02/lead-counts.json) retained.

[Independent review](disassembly-02/review.md) records structural evidence and limitations, [decode checks](disassembly-02/decode-checks.json) freshly verify7531 contextual instructions in112 bounded runs, [data-window record](disassembly-02/data-window-review.json) retains full-span bounded pattern inspection. Independent control/stack/descriptor/consumer contracts, not decoding/no-overlap alone, justify code. New annotations remain Static despite research runtime.

- L03 both intro5-state tables and all44 actor bodies/shared services accepted. Full natural timer selector domain unresolved, does not invalidate supported static contracts. Actor immediate0406/0407 tile pointers and indexed consumers checked; generic data where complete schema unknown.
- L04 historical42FE..4331/4350..43A5 accepted as instruction fragments with possibleCPU C000 view[0,1,2,3]. C305's original callee is overwritten; do not describe whole historical program as runnable. Old6000 store is not MMC1 banking.437D genuinely distinct from patterned bank4/6 data.4412..45E0 accepted separately; mixed45E0..45E2 unknown. No blanket bank2 claim.
- L06 bonus/ending bodies,28glyph/10digit9-byte objects,64puzzle records, strings/PPU streams/coordinate/template/ending data accepted with independent bases/endpoints. Saved artificial interactive bonus, Select exit, ending and all five scenes reused. L05 C2-only immediate-stageclear remains rejected within tested state; spritezero OAM/PPU contract unresolved.
- L07 audio stack/modulation/command closure through8400 plus97periodwords and generic descriptor/note/control payload throughC000 accepted. Payload grammar/pattern and actual consumers support generic noncode; no invented song boundaries.
- L08 common scene services accepted with2/3,4/5,6/7 contexts. FixedC30F changes CHR. All raw graphB67D remains excluded (mistaken fixedC67D transcription); do not re-import.
- Connected extension [exact4173bytes](disassembly-02/connected-data.json): residual tile/frame/offset/award lookups, five64-byte scene spawn lists independently basedB4EC/B52C/B56C/B5AC/B5EC, low-value suffix and patterned B71C..C000 tail. Split at actual bases/pattern changes; unknown semantics retained as generic Data.

No productive new runtime question arose; no startup/stalledC2 replay. Next redirect uses exact residuals and new commentary, notably remaining bank2 mixed historical fragments/adjacent graphics, scene-related unknowns in banks3/5/7, bank8/9 systems, audio8096..80ED interstitial unknowns and fixed-bank routines/data. These are frontiers, not blanket proposals or a terminal-exhaustion proof. Any missing original callee/natural selection is scoped to its actual claim.

Toolkit: no new toolkit issues found; existing one documented missing featureNES-PERIPHERAL-01(Zapper), zero confirmed/suspected bugs and no blocker this pass ([report](toolkit-issues.md)). No toolkit edits, archive/cleanup/publication/delegation. Local evidence/checkpoints kept; scratch224KiB/free25GiB.
