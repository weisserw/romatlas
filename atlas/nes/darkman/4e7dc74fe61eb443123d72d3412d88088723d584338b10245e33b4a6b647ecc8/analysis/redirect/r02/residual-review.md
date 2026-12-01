# r02 residual review (9 unknown bytes, checkpoint pass-002)

Tools: residual.py -> residual-refs.json (all references, any region kind); convention.py -> convention.json
(post-terminal instruction idiom scan over classified code); gap-check.json from disasm r02 (0 data refs, 0 cf refs).

## A. Bank 4 `jmp SoftReset` stubs: 0x12DCF-0x12DD1 ($ADBF) and 0x12E16-0x12E18 ($AE06), bytes 4C 06 C2

Prior decision (pass-002 / L010): rejected as "single unreferenced instruction"; left unknown.
What that rejection tested: absence of an entry path (no branch, jsr/jmp, pointer, RTS-trick word, split lo/hi pair,
observed fetch). It establishes "no known reachability", which is a reachability claim. It does not test the
code-versus-data question (workflow: structure and reachability are separate claims).

Independent constraints now combined (none is a restatement of "it decodes"):
1. Exact target identity: operand $C206 is the entry of the established fixed-bank routine SoftReset
   (Code, Static; context-independent since $C000-$FFFF is fixed bank 7). Random 3-byte data equal to a jmp to an
   established routine entry is very unlikely (2 of 256 opcode values, then a specific 16-bit target).
2. Exact fit and position: each 3-byte gap is bounded by independently established code on both sides
   (prev: Observed ObjInit_Type36 rts / Observed State0 `@return: rts`; next: Observed ObjUpdate_Type36 $ADC2 /
   Static State1 $AE09 reached through ObjUpdate_Type36_StateTable). No data table, consumer or indexed load lies in
   or points into either gap (gap-check.json: data_refs 0).
3. Source-copy correspondence: ObjInit_Type36/ObjUpdate_Type36 are an edited copy of ObjInit_Type09/ObjUpdate_Type09
   (identical init sequence; State0 equivalent). In type 9 the routine boundaries are directly adjacent
   (init rts at 0x12B8A is followed by update code `bd b8 03`; State0 `@return: rts` at the end of `...8d 38 03 60` is
   followed by State1 `bd 3a 03`). In type 36 exactly these two routine boundaries carry the inserted `jmp SoftReset`
   (other type-36 boundaries, e.g. the one ending at 0x12F9C before `bd 39 03`, have none, so this is not a
   per-routine assembler artifact). Insertion at
   routine boundaries of a copied code file is an instruction-level source edit, not a data object.
4. Idiom present elsewhere: the only other `4C 06 C2` in PRG is $F62A (classified Code, the NMI Select+Start+Left
   debug reset). The program uses `jmp SoftReset` as a terminal instruction.
Strongest competing interpretation: 3 data bytes with no consumer. It has no supporting constraint (no reader,
no table stride, not fill: not $FF/$00 and not the dev-memory stripe pattern found in bank tails, not alignment:
$ADC2/$AE09 are not aligned).
Conclusion: code versus data is not materially ambiguous; propose Code, Static, confidence ~0.6, reachability
"no known entry (dead stub)". Lead L013.

## B. Lone $60 bytes: 0x001EA (b0 $81DA), 0x184DC (b6 $84CC), 0x1EF1D (b7 $EF0D)

Checked: no branch encoding (any region kind, +-130 B), no absolute/RTS-trick word, no split lo/hi pair in labelled
data, no indexed-load consumer, no observed fetch. Exact-copy search: the 10-byte prefixes occur nowhere else, so no
parallel copy constrains them (unlike A).
Convention scan (convention.json): in 20,559 classified instructions, 15 cases of `rts/jmp` followed directly by
`rts` exist and all 15 second rts are referenced (shared `@return` labels); every other unreferenced post-terminal
instruction is an indirect jump-table target. So the ROM shows the authors place an `rts` after a terminal
instruction only as a branch target; it offers no example of an unreferenced post-terminal rts that is proven code.
Padding/alignment: following addresses $81DB, $84CD, $EF0E are not aligned; $60 is not this ROM's fill
($FF / $00 / dev-memory stripes) and is the blank tile code in text/tile data, so a stray data byte cannot be
excluded by value.
Remaining reason: the only positive observation is the byte value (one opcode). Under evidence-policy.md
("An unreferenced return opcode ... lacks sufficient structure on its own") and with no discriminating second
constraint (no target, no copy correspondence, no fill convention), the code-versus-data decision remains
materially ambiguous. Retain unknown. Revised test that would change this: discovery of an identical routine copy,
an assembler listing/convention evidence (e.g. a macro that always appends rts) or a reference. None is available.
