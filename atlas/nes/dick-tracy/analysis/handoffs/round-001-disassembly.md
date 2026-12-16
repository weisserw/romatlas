# Round 001 disassembly handoff

ROM classification: 10.15% (13310 / 131088 bytes classified; 117778 bytes unknown).

Exactly one disassembly phase ran from initialized workspace. ROM remains incomplete.
Header16 Data; PRG12312 Code +982 Data. Per-bank counts and exact unknown complement:
`analysis/round-001/metrics.json`, `final-unknown.json`; full phase summary in progress.md.

Fresh checkpoint: `maps/round-001-disassembly.json`, source
`generated/round-001-disassembly`; report `analysis/round-001-disassembly-verification.json`.
Internal validation, export, checkpoint validation/generation and byte-identical rebuild
passed. Current and checkpoint map SHA256:
5463d5ae5539d50a67c4cc245ebc28ae0904178e928da6ce33722f09da28c40b.
Input hash unchanged: cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02.
`analysis/state.json` is authoritative internal state. Baseline was separately verified.

Structural gains: validated reset/NMI/IRQ vectors in effective banks14/15, accepted
fetch roots, inspected connected branch and JSR-target routines, iNES header/vectors,
six-record safe table/sentinel, and maximal uniform generic-data slices with boundary
checks. Static and observed provenance kept separate. Natural roots4314 and artificial
roots1809 overlap; these are execution metrics, not additive classification counts.
Trace detail intentionally zero; aggregate_dropped=0. All annotations have evidence.

Game identified visually as Dick Tracy, Disney/Bandai1990; exact revision unconfirmed.
Natural route visited title, conversation, office case-one briefing, city and walking.
Clean city978 snapshot has scene8. Later-case RAM shortcut from clean office744:
release buttons, operation step1, patch $064E=3, set PC=$F8B9 (fixed banks14/15),
step30+20 then A2/release10 four times, idle15 => case5 BANKS ALOT at frame857.
F8B9 increments case, initializes evidence flags via F820, and enters stack-reset path;
actual post-edit fetches prove artificial execution. Ending: write only $2B=14,
step35 => newspaper/GAME OVER at892. This matches supported final-case branch effect.
Ending A pulse +20 idle added no distinct screen. Exact recipes/patches/budgets,
clean and successful snapshots, observations/screenshots live in scenarios.json.
No natural arrest/completion claim. No interior yet confirmed.

L001 verified code batch. L002 verified table/next-case contracts, safe UI unresolved:
Right+A and Down+A restored snapshots were already inside pending title transition;
do not repeat unchanged inputs. L003 ready: overlapping BIT-skip idiom at1F8E3
shares LDA operands. Current physical split preserves observed LDA; investigate a
merged region/source representation rather than treating the opcode as data or dead.
L004 ready: city-to-interior/location/arrest contracts. L005 ready: broad unknown asset
banks/consumers and unsupported return-bank continuations. Full recipes in leads.json.

Commentary must now cover full current classified source. Redirect should investigate
L003/L004/L005 and connected consumers; this is a phase handoff, not terminal exhaustion.
Last call-target batch added540 bytes; ending scenario added83. More blind gameplay
has reduced prospect without position/location contracts, while focused redirect has
concrete prerequisites and reproducible snapshots. Neither all-byte classification
nor full current-source readability/editorial completion is claimed.

No toolkit issues found; see `analysis/toolkit-issues.md`. No toolkit changes,
publication, archive, deletion, cleanup or commits performed. Everything remains local.
