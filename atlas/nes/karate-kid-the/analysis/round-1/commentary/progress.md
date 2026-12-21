# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Round 1 commentary handoff on pass-001

Reviewed the full physical range [0,65552) in [source](source/game.asm). All 531 [inventory rows](review.json) cover 646 distinct named units with 993 portions across region boundaries. No deferred ranges. The 8340 instructions now use named branch and call targets, hardware and RAM operands, local scratch aliases and constants. Stage methods, CPU vectors and sound dispatch use symbolic words. See DecodeColumn for terrain expansion, DetectContacts for the two hit queues, ScoreStrike for the ice timing lookup and FindScene for banked packet access. Data review includes stage pointer bases, split world triggers and CHR packet extents.

The first assembled draft exposed a field name collision, resolved by distinguishing field scroll from actor coordinates. The complete assembly and subsequent alias and data edits all passed byte comparison. [Fresh verification](verification.json) matched input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7. [Reading copy](reading-after.asm) refreshed. No runtime replay was needed. Static annotations do not establish natural reachability. Final editorial audit remains pending.

[Redirect questions](uncertainties.md) concern apparent fly code fragments, evidence for world triggers, embedded CHR scene records and three unassigned constants. No new unknown bytes or changes to structural maps. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
