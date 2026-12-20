# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed current-source review

The pending preparation status above is historical. Input pass-001. Both frozen JSON files still match their workspace counterparts, SHA256 fb8b2010596ae292d41d07a11c05366a7719fc13d30508c741652a88579efabc. Preparation, an integrated edit batch, the subsequent naming corrections and the final handoff rebuild all passed byte comparison.

[Source](source/game.asm) and [reading copy](reading-after.asm) now cover all 28,940 code bytes and 102,137 classified data bytes, including the header. [Review](review.json) retains 500 original entries with 821 unit pieces split at inventory boundaries. The 490 named code units include shared helpers and significant control-flow sections. Eight unknown entries have boundary notes, totaling eleven bytes. All source locations were checked against the current assembly, with no gaps in unit lengths. Final editorial review remains pending.

Names distinguish CPU aliases in separate windows, including the sprite and actor updates. The task stack contract, interrupt queue resumption, spawn cursor, projectile ownership, map restoration, channel arbitration and both vehicle controls are described beside the instructions. Branch corrections include AimAtSlot_TargetSecondPlayer and FindEntryLane_ProbeNextCandidate. [Open questions](uncertainties.md) record semantic limits and physical candidates for redirect. No pending current-source ranges. No toolkit issues found.

Final [verification](verification.json) gave source SHA256 e857a8dd4006c1d6581860319c0ef343e448a14344b0c92836b86ac43b266c89 and the original ROM SHA256 927888561317230c2fc0d92ada8fa0409ce0c050c4aba4346ed7b0ea4cb9812e. The toolkit read command then refreshed reading-after.asm. No audit was run. Preserve this source and review for later carry. The local editing scripts and drafts are round-specific records and should never be applied over subsequent edits.
