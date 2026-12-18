# Investigation ledger

The [final boundary review](redirect/r2-boundaries/handoff.md) confirms pass-002. Earlier entries describe the evidence available at each checkpoint.


## Round 1 – disassembly pass-001 verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The baseline was verified once. The initially empty store was loaded, annotated and validated. [Internal state](state.json), [export](../maps/current.json), [frozen checkpoint](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm) and [verification](pass-001-verification.json) agree. Byte-identical rebuild SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869, map 88e95bed8f87f8323ab03c13853df8c70b6be4768bf089c29bf0cddfacd21cc6. No leads supplied, consumed or rejected. No new classification leads. [Toolkit report](toolkit-issues.md) – no toolkit issues found, no blockers.

| Physical group | Code | Data incl. image/text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 1797 | 6395 | 8192 | 0 |
| PRG 01 | 1558 | 6634 | 8192 | 0 |
| PRG 02 | 5236 | 2956 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 2100 | 6092 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 2201 | 5991 | 8192 | 0 |
| PRG 07 | 0 | 8192 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 4128 | 4064 | 8192 | 0 |
| PRG 10 | 428 | 7764 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7375 | 817 | 8192 | 0 |
| PRG 14 | 7783 | 409 | 8192 | 0 |
| PRG 15 | 6511 | 1681 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

39,117 code and 223,043 non-code bytes. All 1,081 regions have evidence, 54 have labels. Commentary and editorial review remain pending across the entire source. All PRG addresses below use physical offsets with the 16-byte header unless prefixed CPU. Sorted instruction starts and predecessor evidence in [static-flow](r1/static-flow.json) accompany [the walker](r1/walk.py) and [annotation logic](r1/map.py). The latter is a record of the initial pass and deliberately refuses a nonempty store.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) separate natural beach progression from RAM-assisted stages, final encounter and victory. Named snapshots are local to the session. Each retained trace file is a paged analysis.contexts aggregate with exact aliases, slot banks and hit counts. 3,855 distinct physical instruction starts cover 7,954 instruction bytes including artificial scenarios. RAM trampoline fetches excluded. Detail capacity zero intentionally drops individual events. The four-frame run retained 4,139 contextual roots, 34,866 detail drops and zero aggregate drops. A preliminary full-trace 180-frame attempt timed out after 61 frames and was discarded before clean restart. Small traced windows thereafter completed. No claim of exhaustive execution or hardware compatibility.

### Structural basis and handoff

* Header fields and physical section sizes agree exactly. The last PRG words select CPU $E178/$E000/$E4C9. Static analysis.discover_context at those vectors, initial banks [0,1,14,15], budget 1,000, returned 30 candidates with zero diagnostics before conservative store barriers. Reset clears RAM, initializes PPU and calls $F535 to select [4,5,14,15]. The sustained convention is MMC3 mode 0, slot 6 selects low resources or sound, slot 7 changes at fixed-bank gateways with immediate $8000=7 and $8001=bank. CPU $C000–$C0D7 is a continuous JMP service array. The walker only resolves static control transfers in the same slot, fixed slots, or demonstrated switched windows. Other slots remain null where unsupplied. Observed runs keep exact contexts. Instruction boundaries had no overlaps or unsupported opcodes after suppressing the known-taken branch at physical $8574.
* The custom queue follows both branch arms, ordinary JSR returns, jumps and validated handler families. The bank 13 $A088 words feed $07BE/F in the RAM jump trampoline called from $A082. The same mechanism applies to the player action words physically at $1E8A7 via biased base $E81F. Object handlers repeatedly address ($24),Y and reuse fixed services or tail exits. Bank 9 $AE59 stage words select handlers which load X/Y with the succeeding table and jump to $BF5A to dispatch $07AF. Audio $8646 indexes commands after subtracting $90, with channel RAM $03xx, stream ($F7),Y and stack unwinding visible in the handlers. Each family has the indexed staging code, adjacent table boundary and coherent exits, including null holes and shared RTS aliases. This does not establish natural use of every slot.
* Independent slices include physical $D8E5/$D956/$D9A7 named by the preceding five-byte records and using the ($1B)/($1D) item pointers, $13718 touching $07AF and joining CPU $B72C, $1A158 testing object field $0C and invoking $C081, $1B3A8/$1B437 selected by $B330 with $1A/$1C timers, $1C588 deriving a map pointer from $8008/9, $1E62A preserving A across a paired PPU address write like both neighbors, and $1F007 a complete descending ($1B) to ($1D) copy with Y-bounded backedge. Reachability of these structural slices remains open. Split-plane PPU dispatch at physical $1DE9B and IRQ target pairs staged by CPU $E49B explain disconnected transfer routines with shared exits.
* Checked remaining PRG gaps by indexed references, surrounding flow boundaries, repeated records and long apparent decodes. False positives included the $94 high-byte pointer progression at $11211, tiled $4C/$4D rows at $16505 and note-command patterns near $9B12. Banks 0/1/3 have low-window pointer and sprite-like record sequences. Banks 6–12 begin with stage directories, corresponding to setup CPU $BA42 onward. Bank 4/5 audio command patterns cross their physical boundary. Generic aggregates include unused-looking runs where precise schema and purpose remain unproven. The zero at $84C6 is between an unconditional jump and another routine. Its BRK interpretation conflicts with the scanline IRQ contract. No inference of dead code follows from missing calls.
* Commentary should sort regions by offset since insertion order was optimized for validation. Check the labels and explicitly explain routines and branch targets across all banks. Revisit any contradictory evidence found in the audit. No residual unknown intervals, no new ready leads, no editorial completion claim.

### Commentary lead C1-motion-loop

At physical $1B340, three little-endian handler words selected by doubled variant at CPU $B320 lead to $B485, $B427 and $B398. The initial walker omitted this three-word family from its dispatch seeds and began the other two paths independently. In view [unknown,13,14,15], physical [$1B495,$1B49E) is exactly JSR $B843, JSR $C00F, JMP $B485. The first call parks its own return low then high in the object's final two bytes, returning through the dispatcher. CPU $B2F9 jumps to $B84D on later visits, pushing high then low before RTS resumes at $B488. Fixed service $C00F enters $F1E0, which advances motion and returns. The jump at $B48B closes the loop immediately before the separately established entry $B48E. This discriminates a short coroutine from the initial generic-data interpretation. No new execution claim. [Lead](leads.json), [source](../commentary/source/game.asm#L13507) and [limitations](../commentary/uncertainties.md).

## Round 1 redirect handoff on pass-001

[Investigation and exact complement](redirect/r1-motion/handoff.md) and [leads](leads.json) return C1-motion-loop improved by [artificial stage 2 fetches](redirect/r1-motion/sample.json), plus R1-ending-copy from a same-address comparison with the active text decoder. Two Data to Code proposals, 9 observed artificial bytes and 179 static fragment bytes. None accepted during redirect. [Read-only checks](redirect/r1-motion/check.log) confirm 262,160 assigned, 39,117 Code, 223,043 other, zero unknown. Original state, maps, source and verification unchanged. Next phase is independent disassembly review of both leads. No toolkit issues found. See [report](toolkit-issues.md).

## Round 2 – disassembly pass-002 verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Restored pass-001 and verified both [leads](leads.json) against the [redirect evidence](redirect/r1-motion/handoff.md), physical bytes, decoded instructions and retained fetches. [Review script](r2/review.py) and [results](r2/review.log) include the full corrected instruction listing. Run `python3 analysis/r2/review.py --audit` for read-only verification. All 1,079 unaffected regions remain identical. Seven replacements give 1,086 contiguous evidence-bearing regions, 39,305 Code and 222,855 other bytes.

| Physical group | Code | Other | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 1797 | 6395 | 8192 | 0 |
| PRG 01 | 1558 | 6634 | 8192 | 0 |
| PRG 02 | 5236 | 2956 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 2100 | 6092 | 8192 | 0 |
| PRG 05 | 179 | 8013 | 8192 | 0 |
| PRG 06 | 2201 | 5991 | 8192 | 0 |
| PRG 07 | 0 | 8192 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 4128 | 4064 | 8192 | 0 |
| PRG 10 | 428 | 7764 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7384 | 808 | 8192 | 0 |
| PRG 14 | 7783 | 409 | 8192 | 0 |
| PRG 15 | 6511 | 1681 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

**C1-motion-loop verified.** Physical [$1B495,$1B49E) in [0,13,14,15] is Observed Code. The first word at $1B340 selects CPU $B485. JSR $B843 parks $B487 in fields $1E/$1F. The reverse push at $B84D and RTS resume at $B488 to call $C00F, then JMP $B485 closes the loop before $B48E. This contradicts the earlier generic record inference. The [artificial stage 2 sample](redirect/r1-motion/sample.json) confirms all three starts four times each, plus four more first-instruction hits in [3,13,14,15]. Natural selection remains unverified.

**R1-ending-copy verified.** PRG 5 in [4,5,14,15] retains three Static Code fragments. Physical [$AB5D,$AB8C) has the 20-instruction attribute transfer tail with BPL to the first STA and fixed $C045/$C04B calls. [$AB8C,$AC04) contains 60 line-decoding instructions with aligned control branches and three calls to CPU $ABF4. [$AC04,$AC10) has seven cursor instructions ending after the low-byte store. All 87 starts match PRG 2 at identical CPU addresses. The matching preceding zero is a detached immediate operand in this copy, bounded by the $BF sound byte and the STA loop. Keep it as Data. The DAC loop independently starts at CPU $AC00 and reads through $BFFF, replacing the counterpart’s carry, PLA and RTS suffix. The aligned internal flow and exact copy contradict the earlier all-audio description. Missing initialization and unbalanced stack at the cut rule out assuming a functioning duplicate. No execution or build-history claim.

[Gameplay](gameplay.md) and [scenarios](scenarios.json) retain natural beach play, assisted stages 2, 3, 6 and 7, the encounter and victory scroll. Stage 2 contributed 1,994 physical ROM starts, 292 new relative to pass-001, covering 607 additional bytes. Of these, 598 bytes were already Static Code and retain their original map evidence. Combined execution evidence covers 4,147 unique ROM starts and 8,561 instruction bytes, excluding RAM aliases. The stage 2 sample has zero aggregate drops. Reused the recorded runs because no further boundary question depended on additional play. No ready leads or structural blockers remain.

[Internal state](state.json), [export](../maps/current.json) and [frozen map](../maps/pass-002.json) share SHA-256 d3aee7936f08c66c6381b9287fd858036f0c70e87b20b1502869d74eff4fab95. Map validation passed. The [generated source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) to SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869. [Toolkit report](toolkit-issues.md) – no toolkit issues found. Prior commentary is unchanged and pertains to pass-001. Full current-source commentary and editorial review are pending for pass-002.

## Round 2 redirect on pass-002

[Transfer and boundary review](redirect/r2-boundaries/handoff.md) checked the updated 18,922 starts, 4,046 direct transfers, both apparent fallthroughs and uncertain groups. No additional corrections. Both verified leads stand, 188 bytes previously accepted, zero proposed here. Exact unknown complement empty. No pending redirect work. No toolkit issues found. See [report](toolkit-issues.md).
