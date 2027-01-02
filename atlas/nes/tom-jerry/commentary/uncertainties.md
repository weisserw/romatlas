# Commentary uncertainties

## Round 2 · pass-002

The [manual exception](../analysis/manual-fallback.md) records nine bytes as
generic Data with confidence zero. Their roles remain unresolved. The evidence
below carries forward from round 1. Reading-copy lines still apply.

### Nine manually classified bytes

The [redirect review](../analysis/redirect/r1-overlaps/review.md) and its
linked tests resolve the prior investigation questions as far as the
available evidence allows. Line numbers there refer to the pre-audit listing.

* File $00A9A / PRG 0 CPU $8A8A and $00C20 / $8C10 have unknown roles. See
  CheckNoiseBedIntro and CheckNoiseEffectIntro at lines 2473 and 2704 in
  reading-after.asm. Five music and eleven effect-noise paths yielded no
  $91 setter or cross-channel $8c. Nonzero intro and pitch could still lead
  into these bytes under another state. A forced intro timer cannot establish
  authorship or reachability. BIT would absorb only two bytes of the direct
  three-byte load. In music the displaced sequence touches a PPU mirror
  and pushes status without balancing the stack. In the effect sequence
  it misses the expected hardware writes and rejoins with unrelated flags.
  Both direct loads have observed fetches. The supported mapping cannot
  preserve both overlapping instruction views, as recorded under NES-01.
* File $04BDB / bank 2 $ABCB, and bank 15 $1E913 / $E903, $1E9DD / $E9CD,
  $1EA8C / $EA7C, $1EB58 / $EB48, $1F0BE / $F0AE and $1FF1C / $FF0C
  each hold $60. Direct targets, dispatch words including RTS bias,
  known computed continuations and retained fetches support no separate
  entry. The pickup, four edge builders, health and rebound paths all
  already terminate. Padding and unused returns remain plausible. No
  additional discriminating test is pending.

### Limits on names and formats

* Static source review reused analysis/pass1 map evidence and inspected direct
  references, array spacing, table entries, mixed stage pairs and the dispatch
  consumers. Descriptions identify interfaces and useful anchors inside local
  payloads. Endpoints of individual compressed or scripted objects and every
  use of repeated fill remain uncertain. Several stage fields share a default
  address, especially when no actors are present. Some extra header fields and
  command flags have only mechanical names. CHR pages describe planar storage,
  not a complete art catalogue. PPU reads do not imply PRG identity.
* Group1Entry3Header, file $14132, selects physical PRG 10/5. Its
  FrameBounds pointer equals Group1Entry3FrameBounds minus four. Zero
  skips contact, and even selectors $02 through $22 index seventeen
  ordered signed rows at $141CF through $14212. The numerically biased
  base falls inside RequireFourthGroupTally, which retains its code view.
  The matching image directory uses R7 bank three and a bias of two.
  Two example script uses and all seventeen image structures are documented
  in [crosscheck.txt](../analysis/redirect/r1-overlaps/crosscheck.txt).
  The frame set is structurally supported without proving that each
  appears during play. StageExtra has no established specific consumer.
* The software channels share hardware. The effect-noise alternation handler
  actually resumes via AdvanceNoiseBed. The pulse effect is omitted from
  QueryVoiceActivity. The listing retains both behaviors without assuming intent.
