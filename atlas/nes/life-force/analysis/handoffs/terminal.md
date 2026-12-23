> Superseded by [terminal-round-3.md](terminal-round-3.md). The text below describes the stop at pass-002.

# Terminal handoff: incomplete by two bytes

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
The percentage is rounded from 99.9985%. Whole-ROM classification is NOT complete.

- **Unknown:** file 82480 (5:8220) and file 126845 (7:EF6D), each $60 between two code regions.
- **Checkpoint:** pass-002 (maps/pass-002.json, same as maps/current.json and analysis/state.json).
- **Source:** commentary/source, reading copy commentary/reading-after.asm. Toolkit verify and audit pass, byte-identical.
- **Workflow:** two rounds of disassembly, commentary and redirect, then the final editorial audit. No ready leads remain.

## Why the coordinator accepts the stop
The [rejection review](../redirect/R2-A1-residual-review/README.md) was checked against the ROM. In a separate search,
no address word (or address minus one) for either byte occurs anywhere in the ROM, and no branch opcode in range
reaches either one. RTS is the likeliest reading, but nothing ties either byte to a routine, and evidence-policy.md
does not accept an unreferenced return opcode on its own. One such byte is not visibly non-code either, so
generic data is also unsupported. Only new evidence, such as another revision of the game, would reopen this.

## Limits
- Most later-game visits used patched RAM; they do not show natural reachability.
- Enemy, sprite and sound names are ours. The final audit had one reader and corrected about 107 comment errors,
  so a few may remain. Bulk graphics, map, music and metasprite data were described by format only.
- Open questions: [uncertainties](../../commentary/uncertainties.md). Toolkit issues TI-1 and TI-2 are in analysis/toolkit-issues.md.
