# Round 1 commentary uncertainties

The complete current source is reviewed. These limitations are explained beside the
relevant consumers; they are not unread source or permission to invent classification.
Physical offsets include the iNES header. Fixed PRG context is [0,1,2,3].

- Sound indirect handlers and mixed table/code boundaries remain the principal open
  question (R1-L001). TickMusicModulation uses an indexed pointer at CPU $DC18;
  TickSoundEffects uses pointers at $E0F7. Noise/instrument table bases overlap in
  indexed views around $E144..$E156. Local names describe the actual consumers,
  without claiming the full selector domain, a naturally used handler, or complete
  table extents. Unknown spans remain literal backing bytes. See
  [existing leads](../analysis/leads.json) and
  [sound source](source/game.asm) at TickMusicModulation, ResolveMusicSequence and
  StartNoiseEffect. Redirect can inspect selectors, pointer words and entry contracts
  in bounded decodes before classifying any newly supported subrange.
- Scene handlers have coherent mechanical names. The eight frame targets are message,
  message, scripted-object, menu, selection, maze, rescue and confirm. Exact rescue
  subtype, object identity and rank/progression meanings are partly inferred. Camera,
  object positions, page toggles, input masks, queue records and sprite formats are
  explicit in source. Artificial visits from the disassembly phase do not establish
  natural completion; reuse [scenarios](../analysis/scenarios.json).
- Generic tile/layout/packed-cell storage has pattern and boundary evidence but no
  recovered complete original schema. Known pointer/parallel-table consumer bases
  are named without subdividing the structural map. Unreferenced fill retains its
  unknown original purpose. Review reuses the bounded
  [data-role inspection](../analysis/round1-disassembly/data-role-review.json).
- The 20 unknown intervals (776 bytes) are annotated individually at their exact raw
  spans. Retaining these bytes byte-identically does not classify them. Use the
  [exact complement](../analysis/round1-disassembly/unknown-complement.json) and
  R1-L002/R1-L003 for independent helper contracts or boundary questions.
- Raster waits assume a sprite-zero hit or future NMI. Timed NOPs, jumps and empty
  return calls are retained. Frame timing has not been validated on every game
  state or hardware revision. A linear nametable clear assumes PPU increment one.
- Contextual aliases deliberately name scratch reuse in layout and sprite routines.
  Shared scratch names elsewhere avoid asserting persistent RAM ownership. The
  sound wrapper's saved registers are nonreentrant shared state.

No structural lead is rejected or declared exhausted by this readability phase.
The saved disassembly handoff and toolkit report remain authoritative evidence:
[handoff](../analysis/handoff-round1-disassembly.md),
[toolkit findings](../analysis/toolkit-issues.md).
