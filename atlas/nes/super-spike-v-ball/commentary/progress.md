# Round 2 commentary • pass-002

Reviewed the full physical interval [0,262160), including 40,123 code bytes (18,683 instructions), 222,037 non-code bytes and no unknowns. [Inventory](review.json) covers 1,016 regions and 1,616 unit fragments. No deferred ranges. Final editorial audit passed.

Preserved [prior work](../analysis/round-1/commentary/progress.md) before preparing the new baseline. Matched 992 unchanged regions by physical bounds, kind, views and evidence. Relocated their review links and revisited affected readers. Replaced three earlier entries with 24 reviewed structures and routines. The [migration script](../analysis/commentary-2/carry.py) documents the initial edits only. Rerunning it would overwrite later manual edits.

### Reading checks

Line numbers in [game.asm](source/game.asm) precede [reading copy](reading-after.asm) lines by two.

- 9123, 9208 and 9254 separate the eight partner triples from the server lookup. Depth cutoffs and the team bit select two high-first coordinate words.
- 10058 and 10173 trace plan, profile, circuit and draw through the paired directories. At 21418 equality terminates the weight scan. The final four weights end just before the paired stores and register restoration at 10289.
- 17831, 18207, 18378 and 18416 connect type and frame lookup to box reflection, the four aliases, the alternate rectangles and the phase guard.
- Inspected the full listing for unexplained stretches, unresolved direct transfers and stale interpretations. Expanded depth and cover selection at 8424, team record indexing at 10980, signed jitter around 18724 and row skipping at 22850. The three numeric calls remain explained locally.

[Fresh verification](verification.json) passed byte-identically against ROM SHA-256 48f3ebb95f2436b9ba9f50ab4fe9d3509409f38727a56e6e4f376ce2f03849f9. Source SHA-256 b5359a2d1d2d807a96b4af8a397a2597e7c8264db5b8dc031fc44737dd0334d6. Both frozen JSON inputs match current map and state. No new execution or structural leads. See [remaining uncertainty](uncertainties.md). No toolkit issues found.

### Final editorial acceptance

[Audit](audit.json) passed. The rebuilt ROM is byte-identical, all 1,016 entries and 1,616 fragments are reviewed and the reading copy is current. Rechecked the [redirect findings](../analysis/redirect/r2-context/result.md) against the pass-002 source, preserving prior reviewed claims and adjusting locations throughout. The redirect's line numbers refer to the pre-audit source.

- TrialDeflection at 16172 and DeflectionWeights at 19571 show the control gate, class bit, unmasked strength, threshold rejection and carry result. The store before the directory preserves the nonzero result for the return branch.
- DecisionRecords at 3389 and nearby directories now distinguish 26 pointers from the number and stride of unique rows. The charge structures at 19583 and DrawCharge at 19618 distinguish mode and strength indexing, overlapping offsets, separate pointer arrays and four trailing bytes. FadeStep at 27192 bounds the two ending sequences.
- No pending editorial ranges. Unknown readers, possible index overruns and unproved callers remain documented. No map changes.
