# Round 2 source handoff

Complete current-source readability on pass-002. See ../commentary/progress.md, ../commentary/uncertainties.md, ../commentary/verification.json and ../commentary/reading-after.asm. The local source and review are authoritative. commentary2-index.json records physical names, comments and aliases. Preserve the full directory before changing either frozen input. Do not apply build2.py to a later baseline. Round one remains under round-1/commentary/. No phase-one map or evidence edits. No classified ranges deferred. Final editorial audit pending.

Physical intervals still unclassified, including header in offsets, are [102AB,102AC) in pair 8/9, [1A458,1A459) and [1B090,1B091) in 12/13, [1E34E,1E34F) and [1E46A,1E46C) in fixed 14/15, all hexadecimal. The independent return handlers surrounding the middle byte at CPU A448 are the strongest local analogy, but both have selectors while the middle one lacks a selector. Caption sources start after B080. A preceding return breaks fallthrough into each island. The two NOP-like bytes precede an independently entered scroll routine. No additional selector found in the handler and branch review. See redirect/r1/findings.md and progress.md for the earlier checks. No reason to force execution.

Earlier questions about the fixed signature, idle initializer, password records and transform are resolved. The bracket path can only reach the out-of-PRG jump with four threshold successes. The ordinary tie resolver removes candidates or bypasses packing in that case. This says nothing about other RAM inputs. The new source also distinguishes attribute A from the three later getters, includes the dispatch destinations and explains corner corrections, presentation timing, and fixed-bank sprite list format.

No toolkit issues found. See toolkit-issues.md. No blocker to redirect.

## Final acceptance after the redirect decision

[Audit](../commentary/audit.json) passed and supersedes the pending status above. Use [final symbol index](editorial2-index.json) with the current source. Pre-editorial source and review are retained under pre-editorial/. Source line numbers in the rejection review still apply.
