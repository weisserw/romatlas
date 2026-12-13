# Round003 current-source readability assessment

Current-source readability is complete for the unchanged round003 map. This conclusion combines the functional catalog review, reuse of sound prior work, a concrete stale/inconsistent-comment sweep and current fidelity checks; zero pending inventory alone is not its basis. Final editorial/archive acceptance is still pending and its audit has not been run.

## Covered scope and reuse

The full 262160-byte scaffold remains intact: 68361 Code, 90877 Data, 98304 Image and 4618 Unknown bytes. All classified source has reviewed explanations; unknown intervals retain exact storage boundaries and explicit uncertainty notes. New accepted scope comprises 579 Code regions/51857 bytes and 311 Data regions/57717 bytes. All 759 prior classified-region records and all 542 prior functional unit identities remain represented, with original source aliases and operand definitions retained. Frozen originals and the prior snapshot are unchanged.

Sound prior descriptions of audio, frame/mapper/controller services, sprite rendering and journey collision/movement were reused. The round003 pass covered every newly accepted region, affected dependencies and older concrete defects; it did not require a cosmetic rewrite of sound material. The 203 earlier operand-data inspections remain useful, but the assessment also caught twelve carried BRK payloads incorrectly described as little-endian targets. Their exact service-index/PRG-selector roles are now explained, with byte directives, descriptive aliases and legacy labels preserved.

## Functional source quality

The listing explains algorithms, contracts and state changes in source, beyond inventory metadata. Representative examples include:

- Bank0 audio event/timing paths preserve paired gate/duration reloads, distinguish the two queue-capacity policies and explain request arbitration and counted branches. The accepted reset continuation is no longer presented as missing.
- Bank1 renderer code describes complete-record queue chunking, five-byte metatile quadrants, attribute merging, scene commands, nested menu definitions and packed tournament state. Its inline frame pointer at physical18054 is explicitly Data consumed by a return-address helper.
- Banks3/4 describe relative direction flags, asymmetric collision rectangles, attachment/contact effects, signed surface motion, 240-line world wrapping, scene object fields and palette packet construction. World-table CPU views retain the caller-selected bank requirement.
- Banks5/6 explain eight-byte fighter actions, behavior and signed-nibble motion, mirrored target setup, timing/contact profiles, rule-scene input/debounce and temporary display copies. Overlapping RAM meanings use context-scoped symbols rather than global scene/fight substitutions.
- Bank7 progression and vitality paths describe decimal carry/saturation, threshold records and both-byte underflow clamps. The password codec explains bit packing, compacted zero bytes, the seeded alphabet and twelve-bit weighted checksum. The status-window transfer explicitly covers 64 bytes from $06C0 plus 256 from $0700, with saved PPU state restored through its shared tail.
- Physical120624 onward explains the six help strings, per-tile timing, blinking/erasing packets and input exit. Physical121195 onward describes signed edge travel and display-copy placement; the paired-copy path documents its never-taken BEQ after A=1 instead of inventing a parity-based skip.
- Physical123036 onward separates encounter primary/consequence states, outcome flags, resource adjustments and nonlocal stack unwinds. The delay policy is modulo-byte addition followed by an unsigned 40..100 clamp.
- Physical124449 onward explains sixteen-slot effect updates, movement arrays, lifetime reload contracts, reflected orbit coefficients, fixed-point component multiplication and alternating OAM order. Physical130779 onward explains keyboard token insertion/deletion, the special three-token path, validation/error timing and five eight-token keyboard rows.

Meaningful entries and control paths have functional symbols; established fields and consumer table views are used consistently within their physical scopes. Generic scratch names remain for shared temporaries whose game meaning is not established. Legacy aliases remain for preservation and do not replace the newer functional explanations.

## Concrete stale/inconsistent-comment triage

The final sweep inspected source comments and scaffold/unit summaries for claims of omitted/unknown accepted continuations, inline-payload uncertainty and pending work. Physically scoped corrections address audio timing/reset fragments, credits dispatch, menu repeat handling, timed-effect BRK operands, player recovery/movement/direction/clamp fragments, map boundary masks, facing-adjusted fight targets, palette packets, transfer-source bank selection, the timed-match loop/table and fixed script service. Source-level stale claims at the inline frame pointer, journey timed-effect service and timed-match loop were corrected. Twelve prior inline BRK Data records now say what their two bytes mean; their legacy pointer-like labels remain aliases only. Remaining words such as “unknown”, “missing” or “pending” describe actual unresolved storage, absent participants, queued events or unsupported domains, not a deferred classified readability batch.

No classified readability backlog is concealed in uncertainty notes. Remaining semantic limits are investigated limitations: numeric game/action/resource identities, incomplete producer domains and mixed-resource schemas, unknown backing-table extents, dynamic bank/script targets and exact physical motion units where not established. Source-local comments state established mechanics without inventing those meanings. Generic numeric resource tails and uniform runs have bounded consumer/pattern inspection notes, not fabricated record schemas.

All 1215 executable CHR bytes remain Unknown under NES-001 despite three static immutable upload origins. CHR storage, uploaded RAM execution and CPU PRG views remain distinct. This assessment does not claim whole-ROM classification, exhaustive reachability or full hardware/game compatibility.

Fresh byte-identical verification and the current reading copy are recorded in commentary/verification.json and analysis/commentary-round-003/scope-check.json. No final editorial audit, structural edit, disassembly, redirect experiment, toolkit change, archive, deletion or publication was performed. Source, assets and internal state remain local.
