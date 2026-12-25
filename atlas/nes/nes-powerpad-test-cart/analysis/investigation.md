# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

No incoming leads. [Listing](pass1.lst) from E000 reset/IRQ and E06E NMI with [0,1,0,1] static traversal gave 546 instruction candidates, no diagnostics or budget stop. Reset and NMI use direct calls and branches. Reviewed inline gaps independently. E0C5..C8 is the least certain helper. Immediate stack setup followed by return between initialization routines matches the neighboring helper boundaries and no nearby table consumes the bytes. A meaningful return requires prepared stack bytes at $0181/2. No call or actual stack preparation established. E205..218 and E223..22C complement adjacent PPU control routines. E245..26F includes a local JSR precisely past the caller's RTS to two nibble writes. These classifications are structural only.

[Classification script](classify1.py) and [map](../maps/pass-001.json) document boundaries. F000..F011 pairs are all loaded by screen wrappers. E1CC parses exactly nine terminated streams with no gaps or code overlap, including both result scripts before E4FA. E113 and the two 12-step edge loops bound palette and attribute arrays. Uniform FF tails run to pointer and vector boundaries. The complete lower PRG bank is identical including routines, streams and vectors. C000..DFFF views describe that copy with local branches and upper absolute destinations. Only E000..FFFF has fetch evidence. Identical CHR halves hold tile bitplanes including blank cells.

Bank 0 and bank 1 each have 1257 code, 754 data, 6181 padding, 0 unknown. CHR 8192 image, header 16 data. No unresolved ranges. [Scenarios](scenarios.json) show why late patches failed and how synchronized post-read writes reached both completions. Zero detail capacity discarded events by design with zero aggregate drops. Coverage union 521 starts / 1128 instruction bytes including edits, 182 / 388 natural. [Checkpoint verification](pass-001-verification.json) passed. Remaining questions concern physical peripheral behavior and callers of isolated routines. No lead IDs consumed or produced.
