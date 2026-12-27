# Power Punch II · pass-002

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 byte unknown).

**Terminal incomplete.** The rounded percentage includes 22,378 bytes of code and 370,853 bytes of data including the header and CHR. [Progress](progress.md) gives per-bank totals. The [current map](../maps/current.json), state and frozen commentary baseline match pass-002. The checkpoint rebuilt byte-identically. All 257 mapped regions have static evidence.

## Decisions and limits

[Round 1](redirect/r1/review.md) produced R1-WORK-JUMP. Pass 002 accepted the three-byte helper at file $006B4–006B6, bank 0 at $A6A4, based on independent control boundaries and two matching jump helpers using the same RAM pair immediately after returns. Its entry and destination remain unresolved.

[Round 2](redirect/r2/review.md) found no new lead. File $1E0AD in bank 15 at $E09D remains unknown. The reset loop jumps away and RAM initialization starts at the next byte. A bare RTI could use an IRQ frame, though it could not directly unwind the extra NMI saves. No supported vector setup, synthesized frame or repeated layout distinguishes that stub from a literal or separator. Reopen on independent evidence of a matching handler convention, address source or spacing rule. Byte reproduction cannot resolve this decision.

[Scenarios](scenarios.json) distinguish ordinary play through the first bout from patched later leagues, championship and victory. The first pass sampled 6,976 instruction bytes across both route types. [Follow-up runs](redirect/r1/milestones.md) reached credits, title return and TKO. Accelerated credits had stale tiles. These samples provide no assurance of full execution coverage. NES-01 affected single-button requests. Sending the full controller array and an empty array on release worked.

The [commentary](../commentary/progress.md) preserves mechanical descriptions where actor fields and resource subdivisions remain [uncertain](../commentary/uncertainties.md). The [lead ledger](leads.json), checkpoints and trace evidence remain local. The two redirect reviews above preserve the decisions independently of those files.

[Final editorial acceptance](../commentary/editorial-audit.md) covers all 258 regions including the gap and 624 units. The [audit](../commentary/audit.json) verified a byte-identical rebuild and refreshed the reading copy.
