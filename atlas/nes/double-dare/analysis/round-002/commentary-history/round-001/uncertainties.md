# Commentary uncertainties — round 001

All currently classified source has functional explanations and bank-aware symbols.
Unresolved meanings below are explicit limits, not omitted readability batches.
The ROM is still structurally incomplete and final editorial acceptance is pending.

## C001 — uploader pointer tables overlap existing static Code

Priority: redirect boundary review before expanding these static graphs.
Current classification is retained unchanged, with local source warnings.
Readability review does not endorse this structural choice.

- AxROM bank 1, effective PRG slots [4,5,6,7]: physical [32990,32991),
  CPU $80ce, is the final byte of Static Code [32811,32991). It is emitted
  exactly as `.byte $f2 ; kil`. The loader at CPU $8022/$8027 reads the
  low/high pointer bytes from $80ce,X / $80cf,X after doubling Work05.
- AxROM bank 6, effective PRG slots [24,25,26,27]: physical [196809,196815),
  CPU $80b9..$80be, lies in Static Code [196771,196815). The loader at
  $800d/$8012 indexes low/high bytes at $80b9,X / $80ba,X after doubling
  Work05. The six bytes encode three little-endian pointers while the
  current listing calls them two branches and an unofficial instruction.

The competing claims are pointer-table data accidentally included by linear
fallthrough, versus intentional dual-use code/data or an impossible-path trap.
Both uploader loops end in `inc` of the source high byte followed by `bne`
back to their copy loop; only high-byte wrap falls through into these bytes.
Pointer-table use is an independent consumer constraint. Static decode and
lack of normal execution alone cannot settle intentional dual use. No natural
caller is required merely to establish a consumer-backed data interval.

Bounded next check: compare table word targets with the loader's record contract
(count, mode, source and PPU destination), adjacent established boundaries and
existing entry contexts. Assess the narrow overlap independently of a full-table
extent claim. If data is supported, split only affected map records and reverify;
otherwise retain the code/data ambiguity explicitly. Do not require proving
complete table length to correct a supported initial subinterval.

Primary local artifacts: [exact annotations and bounded prefixes](../analysis/commentary/structural-conflicts.json),
[bank1 consumer](../analysis/commentary/bank1-uploader.json),
[bank1 boundary](../analysis/commentary/bank1-table-boundary.json),
[bank6 consumer](../analysis/commentary/bank6-uploader.json),
[bank6 boundary](../analysis/commentary/bank6-table-boundary.json).
The decoder probes use explicit physical offsets/CPU aliases and do not infer
runtime bank selection; effective contexts are stated above.

Source warnings: [source](source/game.asm:7015); [source](source/game.asm:9695).

## Remaining game and format meanings

- The question decoder/compressed storage and some related handlers remain
  outside current classified source. Continue R001-L07 from the disassembly
  handoff; the rendered-text consumer now explains punctuation, delimiters,
  word measurement and 22-column wrapping without inventing the compressed
  format or table extents.
- Physical-choice routing is mechanically explained at ResolveAnswerOrDare,
  but the natural acceptance/initialization contract remains R001-L05. Saved
  failed gameplay attempts are evidence against those recipes, not against
  every possible valid entry. Prefer source-backed caller/state research.
- Bank-1 and bank-7 RAM-program copy/operand-patching routines are now named
  by observed mechanics. Their backing templates are still structurally
  unknown in the map. Explicit copy loops identify particular upload origins;
  unrelated RAM instruction fetches cannot establish additional origins.
- Audio command fields describe pitch, timer, volume/envelope and stream
  control mechanics. Instrument identities, statistical properties of the
  entropy mixer, and the meaning of each animation/obstacle shape remain
  unresolved. Unknown command branches and missing routine tails stay local
  source gaps; no invented complete engine is claimed.
- Twenty uniform data runs retain generic non-code roles after the prior
  bounded boundary/conflict review. Their fill/graphics consumers are unknown.
  Text spans have exact printable boundaries; adjacent controls and complete
  message ownership are not inferred solely from readable text.
- All 233,115 unknown bytes remain raw fidelity emission with explicit boundary
  notes. No whole-bank generic-data conversion or broad compatibility claim
  follows from this commentary pass.

Related evidence: [disassembly handoff](../analysis/handoffs/round-001-disassembly.md),
[existing leads](../analysis/leads.json), [investigation](../analysis/investigation.md),
[gameplay recipes](../analysis/scenarios.json). No emulator experiments were
needed for this phase; bounded immutable decode probes above clarify C001.
