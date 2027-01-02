# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1, pass-001. Prepared byte-identical working baseline, 1,059 scaffold entries. Drafted staged annotations for fixed $c000-$ffff in scratch/ed/notes with parser scratch/ed/base.py. Pending bank 0 and 2, stage predicates, all data, symbols, integration, source review, verification and reading copy. No scaffold credit yet. For redirect, see analysis/progress.md residual list. In particular compare the four tile-only transfer paths and their own returns before treating the adjacent $60 bytes as extra epilogues.

## Round 1 handoff, pass-001

Completed the current reading pass. All 1,059 scaffold ranges have reviewed
source locations and summaries, with 1,921 unit records including fragments
across evidence boundaries. The inventory includes 837 code ranges (23,882
bytes), 182 data, 15 text, 16 image and nine explained unknowns. No pending
current-source ranges. Editorial audit remains pending for final acceptance.

[Buildable source](source/game.asm) and [reading copy](reading-after.asm)
use descriptive branches, hardware and RAM aliases, alternate scratch layouts,
named control bytes and split RTS tables. All origins were checked for labels.
The two BIT mode selectors retain their literal absolute operands to show
the overlapping immediate loads. The stage directory and 25 headers link
their source tables, masks and bounds to the consumers. Names for ordinal
groups refer to six directory entries per group and can differ from stage
ID low bits. See [uncertainties](uncertainties.md) for residuals and scope.

Representative reading checks, with line numbers in reading-after.asm

* 3007 and 1256 unpack the volume envelope and use its phase and dividers.
  5283 labels the final music continuation after the inline credits text.
* 5305 and 5488 consume the inline screen descriptor, fetch PPU data and
  combine quadrant offsets with the source color before a buffered rewrite.
* 7632, 8259, 18902, 18975 and 19016 connect the folded stage index to
  the PRG pair, 58-byte header and tagged RAM destinations. 8396, 11701
  and 12421 show how a matching exit invokes a carry predicate, then passes
  an eight-byte destination to the partial reload path.
* 14981, 15201 and 15420–15565 unpack spawn positions, dispatch actor
  tokens and distribute signed movement across a line using a carried
  error and two timing nibbles. 20052–20176 explain mirrored bounds,
  signed extensions, the 48-pixel bias and the subsequent unbiased clip.
* 17357, 18316, 16478 and 7188 connect camera movement, shared attribute
  masks, NMI priority and the differing mirrored row and column lengths.

[Fresh verified rebuild](verification.json) passed byte-identically for
ROM 9557237573db52cf71aa871d39fc01b6144bac1e283f0c9f132dcf4da1eaf610,
source 03c2f98bde93212c19deeff713b19e505f12a43143d2a5b421047be6058fcb2a.
The toolkit refreshed reading-after.asm after this build. Frozen map and
state match the workspace pair at e858ecde40d836fac67b35b6fde8ec0b13bc091ac4396fc0d46005e87b4dae4d.
The [inventory](review.json) retains the original scaffold. No lead IDs
were consumed or issued. No changes to the phase-one map, ROM or toolkit.

## Round 1 final editorial acceptance · terminal incomplete

The [final audit](audit.json) passed on pass-001 for 1,059 reviewed regions
and 1,940 unit records. The original 1,921 records retain review credit.
The bank-three image split adds nineteen records for seventeen images and
two adjoining payloads. Updated source locations follow the edited listing.
The earlier handoff records its original hash and line numbers.

The current [reading copy](reading-after.asm) now gives both biases in
Group1Entry3Header at line 10245. Group1Entry3ActorImages at 8192 has
seventeen words, including the empty image for selector $16. The exit
predicate at 10337 remains executable. Group1Entry3FrameBounds at 10349
lists the signed contact box for each selector up to the first northwest
tile at 10371. ProjectActorBounds at 20218 and ClipActorTop at 20322
explain the lookup and signed clipping. Other checked paths include
StartCreditsMusic at 5286, TestExitX at 11862, DecodeSpawnPosition at
15142, ReadActorToken at 15362 and StepRasterLine at 15704.

Revised both noise overlaps and seven isolated return candidates from
the [redirect results](../analysis/redirect/r1-overlaps/review.md).
No address-derived symbols flagged or outstanding editorial defects known.
The audit rebuilt the entire ROM byte-identically and refreshed the reading
copy. Source SHA-256 b43d85048f0e7e99ad08cf7817ee6988cec5a6d7580fd8581b2279782e5f750c.
No map, evidence classification or toolkit changes. The structural result
remains 262151 of 262160 bytes, with nine [unresolved](uncertainties.md).
