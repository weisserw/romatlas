# Round 4 · remaining questions

The [batch exception](../analysis/pass4/handoff.md) records five individual bytes as Manual Data with unknown meaning. The assignment adds no evidence about execution or use. The earlier findings below still apply.

[Pass 003](../analysis/pass3/handoff.md) identifies a static trap at file $7D2F. Neither selector occurs in the decoded panel streams. A normal interrupt return resumes at the display composer and may damage the cursor. No signature read or independent entry establishes a role for the skipped $60 at $7D30. At $FE4, $54FA, $143C9 and $1614E the extra $60 could be a callable return or a remnant. Revisit with evidence of an independent entry or displaced instruction. The PRG 4 null callback supplies no entry at the PRG 2 alias.

[Room 61](../analysis/redirect/r2/handoff.md) confirms that selector 23 temporarily reads PRG 4 code as colors. Actor setup replaced them before the second stop. Display remains unproven. No room selects 15. No additional PRG 5 palette extent follows.

The Static Data byte at $D3 still has no known purpose. The mask interpretation at $15C44 remains tentative. Staff roll captures used artificial actor state. A natural victory remains unverified. Prior limits on actor names, pose meanings, audio units, shared scratch and mixed asset layouts still apply.

[Round 3 redirect](../analysis/redirect/r3/handoff.md) found no discriminator among the five manually classified bytes. Their common value is consistent with both leftover exits and independent returns. The pose address $9EB0 falls in the data window and carries no fixed physical bank here. The two-frame offset pattern at PRG 2 $A970 is clear, but no direct reader was identified. Direction slots containing $FF do not prove what an invalid selector would do.
