# Commentary uncertainties — round 1

Current-source readability is complete; these are semantic/structural unknowns,
not deferred editorial ranges. All 80,083 unknown bytes remain structurally unknown.

- Menu dispatch: the stack-consuming E155 contract is clear, but most inline
  target-list extents/selector domains remain unclassified. Only the two existing
  tables at physical 0x16615+32 and 0x1663A+34 are accepted here. See R1-D01.
- Mapper recipes: E400 applies a flag byte followed by optional CHR0/CHR1/PRG
  values. Software shadows at RAM 0431..0434 are register encodings, not effective
  8 KiB PRG identities. Recipe/table extents and returned bank contracts require
  physical consumer review in redirect (R1-D02).
- F429 consumes A inline field bytes and writes parallel sixteen-byte object
  arrays at slot X, then jumps past those bytes. This supplies a concrete new
  data-boundary lead R1-C01; no source/map classification was changed.
- Driver/license/points/free/F1 bit roles follow observed paths and consumers.
  Championship stage/results/award and ending remain unresolved; low bits of
  07F9 are not established as GP number. Do not repeat the failed 4F shortcut
  without new evidence (R1-D03).
- Scratch RAM and menu/race work fields are overlaid. Scoped aliases identify
  the current consumer, and ObjectMotionStateOrFraction explicitly covers two
  established uses. Saved car parts, some racer fields, track command grammar,
  road lookup extents and exact physics units remain mechanically explained
  without speculative original-game names.
- Audio events, envelopes and effect commands are explained from their consumers;
  full track/effect catalogs and some command bodies remain unknown. No complete
  music stream table or unused/available sound claim follows.
- Text fragments are literal ASCII, with named fragment labels. Adjacent screen
  controls/terminators remain separate unknown bytes. The fixed-bank producer
  explains control/dictionary/substitution mechanics without assigning all streams.
- CHR is documented as sixteen 8 KiB banks of NES two-bitplane tiles; individual
  picture/animation identities and palette/nametable associations are unresolved.
- Generic Data retains exact phase-one boundaries. Prior reference/layout/conflict
  inspection is reused: uniform or repeated patterns establish non-code, not
  padding intent, a specific record grammar, or original author intent.

No runtime research was needed for readability. Static purpose/mechanics were
accepted where coherent, with incomplete continuations explained locally. Unknown
branches/callees remain numeric when no classified physical target exists under
that region's effective bank context. Final editorial/archive acceptance remains
pending; no audit or whole-ROM completion claim was made.
