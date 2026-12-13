# Commentary uncertainties — retained history

Final current status: 407 PRG + 1191 CHR bytes remain Unknown at the round008 checkpoint. Round-specific counts below are historical; the last section describes current limits. Final editorial acceptance is recorded in editorial-audit.md.

## Round003

Round003 current-source readability is complete; no classified intervals remain pending. Functional assessment and concrete stale-comment triage are recorded in analysis/commentary-round-003/readability-assessment.md. Final editorial acceptance remains pending. The detailed prior semantic limitations below remain useful within their recorded scopes.

- Audio: all 29 supported command pointers and connected handlers now have functional descriptions, including stream call/return, indexed counted branches, relative branches, modulation, timing policies, volume saturation and request queuing. The local command domain is $00..$1C; masked larger values do not establish additional handlers. Exact sound identities and unknown table backing extents remain unresolved. The main producer counts at most five requests under its supported input-length contract, while the fixed-bank producer can retain six; their distinct policies are explicit.
- Video: the fifteen control commands and seven record classes are bounded and explained. Stream calls use one saved return slot, text markers control attributes/termination, numeric fields use repeated-subtraction decimal conversion, and timed output can discard an inner helper return before finalization. Selector domains outside these local contracts, input-mask producers, stream lengths and exact glyph identities remain unresolved. No cycle-exact timing or complete hardware compatibility follows.
- Credits: fourteen local states, scene/palette loading, sprite-zero progression, moving/decorative objects, palette fades/cycles, text-group queues and exit-input waits are described. Uploaded helper calls retain their RAM execution contract; the source does not invent an ordinary PRG alias for immutable CHR code.
- Fight: sequence redirection/fallback, eight-byte action records, actor overlays, event-specific rule counters, display effects, eleven effect dispatch entries and queue marker scanning are explained. Exact move/combo/resource names and the complete producer domains remain uncertain. Bank5 behavior commands, signed-nibble motion, display-copy travel state and asymmetric reaction paths now have mechanical contracts. Exact action names, complete mixed-resource schemas and input/selector producer domains remain unresolved; two-byte travel words alone do not imply fractional units.
- BRK and inline parameters: independent evidence establishes exactly two BRK operands, service index followed by PRG selector, and RTI at origin plus three. Selected target words are data under exact caller/handler contexts. Inline pointer helpers consume two/four bytes and resume beyond them; the four-byte helper installs pointers, while the caller performs any actual memory copy separately. The complete global service/table domains remain unresolved.
- Mixed CHR $38010..$3D00F: 19,265 bytes are now accepted non-code records/uniform intervals, with boundary and uncertainty notes. The main 577 executable bytes have an independently proven immutable CHR upload origin. Static six-byte descriptors now establish all three immutable upload origins (main $39D10, secondary $3A610, third $3A910); global natural reachability remains separately bounded. All 1,215 executable bytes remain Unknown in this map because NES-001 prevents a supported uploaded-code representation. The data classification makes no graphics-only, generator or fill-purpose claim.
- Journey and other retained code: sound prior movement/collision, rendering, encounter, frame/mapper/controller and audio reviews remain valid. Descriptive names represent established mechanics; some event meanings, unknown successors and object domains remain unresolved. Numeric consumer-view addresses do not classify unknown backing tables.
- Unknown intervals retain exact physical boundaries and honest role notes. An explained unknown is not classification credit or a claim that bytes are unused.

Research/evidence remains in analysis/redirect/r001-contracts/decisions.md, analysis/disassembly-round-002/review.md and linked records. Current review/scope records are analysis/commentary-round-003/. The prior queue-tail question is resolved by this map; historical records remain preserved. Remaining redirect questions concern producer domains, dynamic bank/script targets, unknown renderer wrap/end-pointer invariants and uploaded-code representation; none is a deferred classified readability batch. This phase made no structural edits or redirect experiments.

- Final fixed-bank review: help-screen text timing/queue formats, encounter outcome/consequence phases, unsigned delay clamping, sixteen-object effect dispatch, reflected orbit arithmetic, OAM ordering and password keyboard UI are explained. Numeric resource/action identities and complete mixed-resource tail schemas remain uncertain. Twelve carried BRK payloads previously described as target words now have exact byte-role explanations; their legacy aliases are retained. No new structural question or toolkit issue was raised.


## Round004 boundary and mechanical limits

The newly accepted static wrappers do not establish natural invocation. BRK operand pairs are service index then PRG selector; seven selected handler words are null. A return slot exists structurally but does not guarantee successful service return. Five aligned help veneers literally JMP $0000; no valid callee or address-zero Code is inferred. The fixed JMP veneers retain their target-specific inline/caller contracts.

The guarded NMI path inserts synthetic RTS address $F50E below the interrupted foreground frame. Its accepted $F50F trampoline saves status/A, adjusts the original caller return by one, reconstructs an RTI frame and enters NMI service. This stack-mediated target does not justify arbitrary stack-derived roots. The mask wait tests TransferFlags at $22, not a PPU mask shadow; its AND result narrows the remaining mask. The paired $0752/$0753 restore helper restores an action-sequence pointer, not an object/facing pair.

The corrected five-byte $FF subinterval is $0B7DF..$0B7E3. Byte $0B7DE is $0D and remains Unknown. Positive numeric, pointer, encoded text, queue-packet and repeated-pattern evidence supports the new resource intervals. Exact field names, complete pool schemas and global selector domains remain local or unresolved where stated in source. Physical ranges and effective-bank-resolved operand aliases are retained; CPU views ending in View name consumer addresses, not extra storage.

All 1215 executable CHR candidate bytes remain Unknown despite three immutable upload-origin contracts. NES-001 cannot represent their uploaded CPU execution views; there is no Data workaround. Remaining 464 PRG bytes retain the localized unresolved entry/boundary contracts in analysis/redirect/r003-local-residuals/unknown-ledger.json, with the corrected $0B7DE exception. Nothing here establishes whole-ROM classification or hardware/game compatibility.


## Round005 current boundary limits

The finite service families establish common RTS slots even after a JMP bypasses them. Inert RTS/zero/zero/RTS twins have literal middle Data bytes, not BRK operands. The accepted menu suffix starts after the malformed preceding call, consumes service07/PRG01, and requires a caller return beneath the interrupt frame; cancellation removes exactly that frame. Movement/contact preserves the actor index and reloads scratch. Both mirrored optional state-service calls are bypassed by the preceding complementary branches. These are structural static contracts, without natural invocation or original-generator claims.

Current remaining Unknown is 433 PRG plus 1215 CHR bytes; exact ranges are analysis/disassembly-round-005/unknown-ranges.json and localized dispositions are analysis/redirect/r004-family-residual-review/decisions.md. Earlier round counts above describe their historical checkpoints. NES-001 still blocks uploaded CHR execution views. No source readability work remains pending; game/resource identities and complete selector/record domains remain qualified where unresolved.


## Round006 current boundary limits

The new complete mask/return suffixes require A and one caller return, independently of unresolved preceding $03 bytes. The bankcall/RTS suffix requires valid service arguments/scratch; selector restoration closes its bank and stack contract. The 77-byte duplicate is 39 numeric Data plus 38 Code bytes; its copied RTS does not imply a caller. The fade JMP uses A as sound request and balances temporary status/A pushes before returning through the existing caller frame. Prefix $70 is not an inferred LDA operand. Static structure does not prove natural invocation.

Current Unknown is 419 PRG plus 1215 CHR bytes; exact ranges are analysis/disassembly-round-006/unknown-ranges.json, with retained localized limits in analysis/redirect/r005-complete-suffix-contracts/decisions.md. Earlier counts describe historical checkpoints. NES-001 remains the uploaded-CHR execution-view limitation. No source readability work remains pending; final editorial acceptance remains separate.


## Round008 current boundary limits

Current Unknown is 407 PRG plus 1191 CHR bytes; exact intervals are analysis/disassembly-round-008/unknown-ranges.json. Earlier counts above are historical. The 24 embedded pointer/index bytes are independently Data despite the surrounding executable upload remaining Unknown. RAM coordinates are descriptor/consumer coordinates, never ROM aliases. Natural secondary invocation and semantic command identities remain qualified. NES-001 prevents supported portable uploaded execution views; no readability frontier remains.
