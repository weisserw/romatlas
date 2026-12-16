# Commentary uncertainties — round 2

Current-source readability covers all 238,404 classified bytes. These are remaining
semantic/structural limits, not deferred readability ranges. The 23,756 bytes in
232 exact residual intervals remain unknown. Prior round-one uncertainties and
all original prose are preserved in ../analysis/round-002/commentary-pass-005/.

- Shared E000/E003/E006/E009/E00C helpers have bank/stack/return contracts which
  still limit some caller continuations. R2-D02 in ../analysis/leads.json requests
  bounded contract review; current source describes supported portions without
  treating every JSR as conventional return. No structural edits were made here.
- Inline field payloads, twelve additional menu dispatch slices, mapper/palette
  catalogs and the accepted command tables now have source format explanations.
  Other unknown selector domains/entries remain local. The music table supports
  seven words, not an eighth word manufactured from the first handler's bytes.
- Championship stage is RAM $07F8. The stage wraps modulo sixteen; first place on
  wrap enters the ending state. $07F9 low bits are not the GP number. Artificial
  finish/ending evidence does not establish natural championship completion.
- Course programs, curve containers, audio streams, display scripts and encoded
  dialogue/dictionaries now have consumer-backed boundaries and mechanical names.
  Curve strides are row-start metadata: two decoder reads reach the next row and
  three consume fewer bytes. Exact original packing/generation remains unresolved.
- AudioReadAuxiliaryWord loads a catalog high byte and then overwrites A with RAM
  $26. This is preserved, not repaired. Unreferenced event-like slices and nearby
  generic bytes have no invented sound identity, unused-space or duration claim.
- Display rows use $FF return, literal/RLE payloads and nested indices; zero is
  not the terminator. All roots were parsed, but every script's natural selection,
  rendering and CHR-picture association are not established.
- Text source can contain high tiles, controls and dynamic RAM substitution.
  $FF-delimited backing does not guarantee a self-contained rendered message.
  Existing literal Text fragments retain their content labels and classification.
- RAM overlays remain important: menu coordinates share course-pointer/wait bytes;
  racer motion arrays become result time digits in the result routine. Source uses
  consumer-scoped aliases. Some equipment/license choices, motion-pair game units,
  physics scales and exact original author names remain uncertain.
- Generic patterned Data at $1A010..$1ADB1 and $1ADF8..$1AEF0 retains the bounded
  reference/neighbor/conflict review in the disassembly handoff. No specific consumer
  or single-table format was established. Other generic/fill Data retains sound
  prior inspection, without claiming it is padding, dead or available storage.
- CHR remains sixteen 8 KiB banks of NES two-bitplane patterns. Individual picture,
  animation, palette and nametable associations remain unresolved.

Prior useful mechanical explanations/reviews were carried by physical boundaries,
then reverified against the current source. Final editorial/archive acceptance is
pending; no full-ROM classification or full hardware/game compatibility claim follows.
