# Limits of the pass-002 interpretations

The [previous questions](../analysis/round-1/commentary/uncertainties.md) led to
the [contract review](../analysis/redirect/r1-contracts/notes.md) and the
[pass-002 decisions](../analysis/pass-002-notes.md). No additional physical
interval needs redirect. The following limits concern semantics or use.

* [Reuse dispatch](reading-after.asm#L5527) accepts sixteen even though its
  entry would consume a JSR. The upper selector values at the volleyball
  control dispatch, null action slots and soccer goal class seven likewise
  have no established handlers. The four soccer flight biases fit states
  six to nine without evidence that every state reaches that read.
* [Overlap](reading-after.asm#L19426) uses three calls into fixed $FF fill
  under PRG 12/13/14/15. No successful return or callee was inferred.
  The signed reversal describes the local continuation if reached.
* [RAM selector](reading-after.asm#L28515) and its
  [other copy](reading-after.asm#L58982) contain executable content as data.
  No in-place PRG fetch is implied. The six-byte signature that remains
  after each copy belongs to the selected half.
* [Transfer guard](reading-after.asm#L52822) remains a static primary view.
  The overlapping TAY has 98 ordinary and 20 edited fetches. No malformed
  producer or useful fallback is known. See [NES-01](../analysis/toolkit-issues.md)
  for the primary-view limitation.
* The team and action descriptions follow how the slots are used. Scratch
  fields overlap. Exact authoring boundaries within some graphics, stream,
  palette and trajectory blocks, the first password field, and use of
  alternate service entries remain uncertain. Generic intervals were
  checked for references, indexing, layouts and competing instruction
  flow in the [ledger](../analysis/redirect/r1-contracts/ledger.json).
