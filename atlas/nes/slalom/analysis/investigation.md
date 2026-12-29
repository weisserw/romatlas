# Investigation ledger

Round 1 (disassembly) reviewed the whole image. Each region in state.json carries its own evidence.

## Round 1 method
- Code: recursive trace from the three vectors plus six bounded jump tables ($8142, $8347, $9F3C, $B1C4, $B73F,
  $C4AA) and the 16 sound-effect bodies that start 7 bytes after each header named at $B717.
- Data: each table is bounded by its consumer's loop or index limit, or by an adjacent proven structure.
  Full walks of the music streams ($B943-$C44D), previews ($D84A-$DED5) and metasprites ($E622-$F7E3)
  covered their ranges with no gaps. Course sections and road curves are bounded by consecutive pointers.
- `analysis/build_map.py` holds the tables and asserts these walks; `analysis/static6502.py` is the tracer.
  Do not rerun build_map.py: it predates the $92C5 region added in pass-002.

## Static-only code (no caller found, reachability unproven)
$82FC-$830D, $831B-$8322, $89D2-$8A03, $8A0E-$8A20, $8A33-$8A6C, $8BDD-$8BE6, $8BEE-$8BF1, $8C54-$8C85,
$AEE9-$AEF2. Each joins established code on exact instruction boundaries and uses known tables or RAM.
$89D2 selects par-time adjustments from bits 4-5 of A; it may be a leftover of the arcade DIP switches (unproven).

## Road raster kernel
$FE0A copies $FE8D-$FEDE to zero page $AE and $FE7E jumps to $00AE. The ROM bytes are classified as code from
the copy loop; the observed fetches are in RAM, so the ROM copy has no execution evidence of its own.

## Unknown
None since pass-002. Until round 2, L1 ($92C5) was left unknown because evidence-policy.md says an unreferenced
return opcode is not enough on its own.

## Open questions (not classification blockers)
- $A9E9 holds three words equal to the starts of the mountain-name records, with no reader found.
- Names for poses, object types and sound effects follow rendered shapes, use and structure, not original names. The
  commentary replaced the provisional pass-1 names; what remains open is in commentary/uncertainties.md.

## Round 2: ruling on L1 ($92C5, file offset 4821, value $60)
**Accepted as Code: one RTS, Static, confidence 0.8.** This is an inference. No reference or fetch was found, reachability
is unproven, and why the byte is there is unknown. The facts below were rechecked statically
from the ROM and state.json, using the existing region kinds. Not rerun: the redirect's 8-frame trace, the only fetch check of this byte.

- **Bounds:** `JMP $92B2` at $92C2 ends at $92C4. $92C6 is entered only by JMP, from $99E6, $99EE and $9BB1. The gap is one byte.
- **Stack:** $925D is entered only by the JSR at $9942, changes no stack state and already returns by RTS at $928A and $92B1.
  An RTS is therefore valid at its end. The code from $92C6 leaves by `JMP $81D9` into the slot loop, which has no JSR return address.
- **Readers:** no word in PRG equals $92C5. The nearest indexed reads end at $921C ($9205,Y) and $925C ($921E,X). No immediate
  is $91 or $92, and no entry of the pointer tables checked has that high byte.
- **Padding:** the two proven fills are $FF, and $92C6 is not aligned.
- **Comparison:** exactly six other blocks between code bodies have no reference ($82FC, $89D2, $8BDD, $8BEE, $8C54, $AEE9), and all six
  are code. $AEE9 is an exact ten-byte copy of $AEDF; $8BDD uses the A loaded just before the JMP. Data without a reader
  occurs only at the two copyright texts at the PRG ends and at $A9E9 among menu texts, never alone between routines.
- **Value:** $60 is 19 of 20,690 PRG Data bytes, and the smallest PRG data region is two bytes.

**Policy sentence on unreferenced return opcodes.** It rules out the opcode value alone, which was the round 1 case. Here
the exact bounds, the stack contract and the comparison with other unreferenced blocks are separate facts. Together they
separate an RTS from the one remaining rival, an unread one-byte constant, for which nothing was found.

**Counter-argument.** It is correct that none of the other 241 JMPs has an unreferenced RTS after it (the ten other JMP/RTS pairs all
have a branch to the RTS), that a single byte cannot confirm itself, and that "no reader" and "no fetch" carry equal weight.
So the missing reader was not counted as evidence for code; it only removes specific data roles. These points
limit the confidence to 0.8 but do not make data a comparable alternative. A reader of $92C5 would reopen the ruling.
