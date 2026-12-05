# Current manual-fallback interpretation limits

Pass-006-manual-fallback classifies all 262160 bytes in the map, including 8 explicitly user-authorized Manual generic Data bytes in seven intervals. These eight bytes have unknown meaning and no new structural proof. The prior six structurally ambiguous bytes and two NES-001 overlapping-prefix interpretations remain unresolved facts. Existing interior TAY/LDY entries are preserved; NES-001 remains unfixed. The 262152 evidence-backed bytes and their semantic/reachability limits are unchanged. Source fallback notes retain exact physical boundaries and prior alternatives. No residual research or invented semantics.

## Preserved previous interpretation history

The following historical counts and Unknown statuses are superseded only for current classification accounting by the explicit Manual fallback above.

# Round05 current interpretation limits

Full current-source readability complete on pass-005-disassembly. Classification is INCOMPLETE: 262152 / 262160 bytes classified (rounded 100.00%), 8 Unknown bytes in 7 intervals. Exact residuals: analysis/round05-review/final-counts.json. New static roles: analysis/round05-review/structural-review.md.

Physical [123686,123689), CPU $E316, is reset_after_ending_clause; physical [131079,131082), CPU $FFF7, is footer_reset_trampoline, both with banks [12,13,14,15]. Their $FF84 target masks interrupts and resets SP before boot setup, without an ordinary returning-frame precondition. EF98 remains nonreturning. Actual entry, natural ending/reboot and the reason for the duplicate operation remain unknown. The hardware reset vector targets $FF84 directly, not $FFF7. The former six-byte Unknown question is superseded by the independent structural review.

Six remaining structurally ambiguous bytes are separate from the two NES-001 blocked overlapping prefixes. Keep their seven local boundary/alternative notes and known TAY/LDY interior entries. Existing vectors, NMI paired stack return, IRQ mapper/register frame and MMC3 constraints are preserved. Exact action, coordinate, audio and generic data schema meanings retain their existing source limits. No new structural question arose. Final editorial review is recorded in editorial-audit.md; structural uncertainty remains separate.

## Preserved prior interpretation history

Historical counts and former reset questions below are superseded by the Round05 status above; earlier investigations remain preserved.

# Round04 current interpretation limits

Current-source readability is complete for pass-004-disassembly. Classification remains 99.99%: 14 Unknown bytes in 9 intervals. Exact residuals: analysis/redirect/round03-20261204-a/residual-if-accepted.json. Accepted motion-tail structure: analysis/round04-review/structural-review.md.

Physical [35432,35435), CPU $8A58 with banks [4,5,14,15], now has its supported duplicate motion-tail role. It joins $931D without frame/facing packing; actual entry and the original duplication reason remain unknown. The former bare-JMP uncertainty is superseded. No natural reachability is inferred. All nine remaining unknown intervals retain local alternatives and boundary notes. Only the two overlapping $80 prefixes are representation-blocked under NES-001; preserve their known interior entries and provenance. Other residuals remain individually ambiguous.

Existing vectors, NMI paired stack return, IRQ saved mapper/register frame and MMC3 constraints remain unchanged. Exact action names, coordinate units, sounds, generic data schemas and compact opponent field relationships retain source explanations and limits. No new structural redirect question arose. Final editorial acceptance remains separate.

## Preserved prior interpretation history

The following records retain their historical counts and unresolved questions; Round04 status above supersedes current counts and the former isolated motion-tail question.

# Round03 current interpretation limits

Current-source readability is complete for pass-003-disassembly. Classification remains 99.99%: 17 Unknown bytes in 10 intervals. Current exact residuals: analysis/redirect/round02-20261204-a/residual-if-accepted.json. Independent structural decisions: analysis/round03-review/structural-review.md.

The former opponent distance prefix and paired PPUMASK calls now have supported static contracts and source explanations. Neither proves natural selection. Both NMI latch slices are Data; gameplay selects only the first two cells, while the third zero has a noncode suffix role without a claim of natural selection or original table extent. The isolated preceding E16F zero remains Unknown. The two overlapping $80 prefixes remain Unknown under NES-001; preserve the known interior entries and provenance. Reset-JMP-shaped fragments and other isolated residuals retain specific alternatives in source. No new structural question arose during commentary.

Exact action names, coordinate units, sounds, generic partitions and compact opponent field relationships remain limited as documented in source and prior investigation. Actual vectors, NMI paired stack return, IRQ saved mapper/register frame and MMC3 mode constraints retain their prior explanations. Full compatibility and natural boss defeat remain unclaimed.

## Preserved prior interpretation history

The following is prior-round history, including then-current counts and questions; the Round03 status above supersedes those counts and resolved atom questions.

# Round02 interpretation limits and structural questions

Current-source readability is complete for pass-002-disassembly. Physical offsets include the16-byte iNES header. Classification remains99.98% with47 Unknown bytes; this is separate from source readability and terminal editorial acceptance.

Q01..Q04 from round01 were investigated by redirect and accepted in pass002. Their historical text is preserved below as investigation history, not current skipped scope. State callbacks now use finite128/96/13 selector contracts, audio is79 descriptors/30 commands, geometry has15 stage domains, and scripted final-room/ending mechanics have source prose. Those bounds do not prove natural selection or every exact game-action name. Natural boss defeat remains unclaimed; the artificial ending reached stable The End in preserved evidence.

Current structural redirect questions are the13 exact intervals in analysis/redirect/round01-20261204-a/final-residual.json. Source places their raw bytes and mechanical alternatives beside each incbin. Highest-value local questions remain the opponent distance prefix at$12748..$12759, two call-shaped/PPU-shaped words at$18e5d..$18e63, guarded overlapping$80 prefixes at$1c642/$1ccfd and reset-JMP-shaped fragments at$1e326/$20007. Any future check must establish the exact entry/consumer and effective bank/stack context; no broad decode, generic Data fallback or100% pressure is justified. Other residuals are isolated RTS/FF/scalar/stack-shaped fragments with no structural discrimination. No new toolkit issue was found.

Exact conventions: software NMI mode$A3 does not control MMC3 PRG mode. FCE3 changes PPUCTRL and software mode only; actual NMI vectorFF5F reachesFF70, removes the hardware interrupt frame and returns through the original JSR after restoring old mode/A. IRQ vectorE173 saves A/X/Y and mapper context; callbacks join E196/E169 restoration and RTI. FED7/FEEE clear hardware mode bit6 and preserve PRG slots only for proven incoming mode0. FF1B changes physical pair to2*A/2*A+1; only explicit returned/restoring contexts license caller continuation.

Remaining semantic limits are documented in source: action/character names, A/B coordinate convention and physical units, compact opponent-field overlap, specific audio sounds/instrument intent, generic data partitions and exact metasprite equipment/body-part identity. Generic Data has positive pattern/consumer inspection and honest boundary prose; it does not claim an invented universal schema. The shape helper atFB6F retains its duplicate low-byte store exactly rather than repairing an assumed intended high-byte read.

## Preserved round01 question history

The following record is historical. References to then-unknown expansions were resolved or narrowed by the round02 evidence and must not be read as a current readability frontier.

# Round01 mechanical interpretation and redirect questions

Current classified code has mechanical explanations and symbolic entries throughout. Uncertainty here is interpretation or structural expansion, not a skipped readability backlog. Physical offsets include the16-byte header. The phase1 map/state remain byte-identical to pass-001-disassembly.

- Q01: object/state indirect entry contracts. Bank4 $805c loads the seven-bit state word table at $8076 and jumps through work word0; bank12 $80b2 adds a synthetic return before state dispatch; bank9 $aa41 dispatches the low-seven decision byte except sentinels $ff/$7e. These are different dispatch contracts. Infer bounded target domains from selectors and stack/control contracts before proposing code, preserving the effective paired banks. See named units `update_active_objects`, `dispatch_player_initialized_state`, `dispatch_opponent_decision` in source/game.asm and review.json. Existing unknown targets remain raw. Use analysis/evidence/contexts-all-round01.json and analysis/evidence/final-static-review.md rather than inventing reachability.
- Q02: audio stream/data bounds in physical banks10/11 ($14010..$18010). `load_audio_channel_descriptors` reads sound-ID pointers at CPU$896a; channel streams use split per-channel low/high pointers. `classify_audio_stream_byte` partitions bytes below$40, $40..$bf and $c0..$ff. `dispatch_audio_stream_command` indexes separate low/high handler tables at $830c/$832a with command low6. Known handlers establish counted durations, transposition, two independent counted loops, one saved return pointer per channel, envelope and modulation parameters. These constraints can support bounded pointer/stream hypotheses; they do not establish every target or the complete bank11 format. Track logical channels0..7 separately from hardware channels0..3. Review the sound descriptor header and each consumer's termination/count before extending classification. Unknown tables adjacent to bank10 code remain unknown, despite byte-identical source emission.
- Q03: physical $1828d/$1830b neighboring records. Keep the prior disassembly fallthrough rejection local to those four bytes; bank12 input/state tables may still have bounded non-code subintervals. Consult analysis/evidence/final-static-review.md and immutable bytes. No structural proposal was made in commentary.
- Q04: final boss/ending. `monitor_stage_transition` increments/remaps stage and sets global $35 bit0 for stage IDs at least$0f; `campaign_frame_loop` calls the ending helper when that flag is set. `set_state_seventy_four_substate` only changes slot2 substate around camera-axis threshold$89. This explains the artificial ending route but does not prove boss activation/defeat or terminal credits. Reuse the final-room loader and ending scenario evidence in analysis/scenarios.json, analysis/investigation.md and the disassembly handoff. A bounded next check is the script selector/current record and boss state entry contract, followed by a timed ending input/release route.

Source interpretation limits: object coordinate axes A/B and height are named mechanically; exact world/screen axis convention and units remain unresolved. Compact opponent fields use X=0/1 for real slots2/3, so source keeps `+2` array operands and target-related address-qualified names rather than claiming a universal field layout. Frame bit7 carries facing; state bit7 guards initialization. Exact action/character/equipment names and generic-data record schemas remain unresolved and are said so beside the relevant consumers.

Fixed audio wrapper $fc3f submits sound commands, including pause/resume control bytes; it is not itself a stage-transition API. Palette state $068e/$068f provides the independent transition-ready handshake. NMI synchronization at $fce3/$ff70 has a nonstandard shared stack contract; its classified prefix/suffix do not license decoding the intervening unknown bytes.

Generic Data banks0–3/6–7 retain their previous bounded inspection/evidence, including analysis/evidence/data-bank-inspection.json and data-banks-full.png; no consumer/schema or fill meaning is invented. Every one of282 unknown intervals has an exact boundary note in source. Those bytes remain unclassified. Source spans across unknown gaps are descriptive units, not replacements for the structural map.
