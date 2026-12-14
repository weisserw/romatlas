# Coordinator primary check of the one-byte residual

Checkpoint: pass-002. This checks the existing rejection rationale against primary evidence; terminal workflow acceptance remains pending round002 commentary and redirect.

Immutable ROM reads reproduce the section-to-group and group-to-selector tables at CPU $CC86/$CC94. Selector1 applies to sections0–6, selector2 to7–10, selector3 to11–13. In selector2, valid section palettes start at $8340, $8350 and $8360. The fixed sixteen-byte consumer ends the last palette at $8370. Inactive sections11–13 point to $8370, but select a different bank during actual section setup. The physical byte at $008380 is $60, followed by143 $FF bytes before the independently established code at $8400. The suffix's uniformity does not establish the different prefix's role.

The independent selector1 counterexample is decisive against treating each inactive pointer as a complete palette extent: inactive slots point to $8448, the real palette-pool end, with only8 $FF bytes before accepted code at $8450. A sixteen-byte palette claim from that pointer would encompass that code. Thus those pointers can be end aliases rather than additional palette records. This falsifies that extent-proof route; it does not disprove all possible data interpretations of the selector2 byte.

I also inspected the supported consumer instructions in preserved source: D871 loads the word at $801C+2*section into $26/$27; EEBA stages sixteen bytes. These establish consumer mechanics and the valid palette endpoints, not an extra inactive palette record. Factual reads are recorded in [residual-primary-check.json](residual-primary-check.json).

Competing interpretations remain a one-byte empty routine with an unidentified entry, versus a palette-adjacent data/boundary byte. A lone RTS has no independently supported calling/body contract, unlike coherent unobserved helper variants elsewhere. The surrounding data pattern likewise does not settle this different byte. Forcing PC to it demonstrates execution mechanics; selecting an invalid bank/section pair demonstrates palette mechanics. Neither discriminates the intended structural role. The rejection is localized to one byte and does not inherit reachability as a universal classification prerequisite.

No corrected inference or discriminating test emerged from this primary check. Preserve the byte unknown unless later evidence supplies an entry, independently bounded record or other material structural constraint. This check does not itself terminate the workflow or claim ROM classification complete.
