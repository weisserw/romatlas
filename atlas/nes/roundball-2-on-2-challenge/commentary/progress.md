# Commentary progress

## C2 — pass-002

Current-source readability complete for the header and all 16 PRG and 16 CHR pages. Preserved the [C1 tree](../analysis/round-1/commentary/) before preparation. [Transfer checks](../analysis/c2/transfer.py) compare physical bounds, phase evidence, CPU views, input and layout. The only baseline assembly change is the three-byte [InterruptRestoreFragment](source/game.asm#L27622). Its comment gives the stack precondition and explains why TitleBottomSplit cannot fall through. See [uncertainties](uncertainties.md) for the remaining semantic limits.

All 800 [regions](review.json) and 995 unit fragments cover 262,160 contiguous bytes. Carried 799 unchanged regions, shifted source references after the fragment and corrected 195 CPU view addresses to their unit starts within the original mapping. All unit names resolve to labels and all 87 distinct direct JSR targets have introductory comments. No deferred ranges or further structural questions. No new execution claims.

[Verification](verification.json) byte-identical with input. Assembly SHA-256 3c08361e10f66793dd28111da158e2ff07e34aac96d70442435a29a154c14ab5. Refreshed [reading copy](reading-after.asm). Editorial audit pending.

## Final editorial acceptance — pass-002 with R2

[Editorial review](editorial-audit.md) complete. R2 resolves STEALS and OUTS, the edit directory and string format. Updated variables, branch labels, constants and partner offsets. Reviewed all 800 scaffold regions and 998 fragments with current source locations. [Uncertainties](uncertainties.md) retain the limits of the team size model, interrupt entry and grouped data. No deferred ranges.

[Audit](audit.json) passed with a fresh byte-identical rebuild. Final game.asm SHA-256 c7d587045c8e9ac94c9b6d073810ea997cd3ac56ab1407ed570821d3f22da8c7. Checked [reading copy](reading-after.asm) against the full listing. Historical C2 and R2 line references refer to the pre-acceptance listing. Use [current inventory](review.json) for revised locations.
