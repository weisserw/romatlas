# Rambo • Round 1 coordinator decision

The investigation ends incomplete on pass-001. The [per-bank ledger](progress.md) counts 26,710 code and 104,377 non-code bytes, including the 16-byte header. The internal store, exported map and pass-001 map share SHA256 374415b0cef20891ae4cb3441e176604adb002df5eef0bcb8582ebfc0dafebaf. The checkpoint rebuild and original share SHA256 b9c0530abaad9ab98a714f03aa5aa2e135fed82f2f2f990da62d9e9505e78cb3. See [commentary](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md) and [scenario history](scenarios.json). Execution covered 11,581 distinct bytes across natural and edited routes.

## Rejection review

I reproduced the [redirect review](redirect/r1-return/review.md) calculations with the local audit and compared its output byte for byte with the recorded results. I checked the actual scene exit, inventory bounds and double-return comparison in the listing. The disjoint complement is exactly [0x1C4CA,0x1C4CB), CPU $C4BA in fixed bank 14. The active lower page at the scene call is five.

- **r1-return-entry** remains unsupported. The call at $C4B6 stacks $C4B8, so a balanced return resumes at $C4B9. That instruction returns to the outer caller. The stack checks cover 12,682 starts including five operand entries under the recorded dispatch and ordinary stack assumptions. None of the three dispatch directories supplies an independent target. At $D71E the second return has four incoming match branches. That example validates a dual exit there, without establishing a general two-return convention. An isolated $60 lacks a distinguishing stub contract even if actual execution is left open.
- **r1-boundary-data** remains unsupported. The inventory reader would need index $6F from $C44B, while selection wraps at seven. The adjacent identical byte belongs to the established return, leaving no repeated run in the gap. The independently entered transition starts at $C4BB. An extra boundary byte is plausible, but neither missing execution nor an absence of directory references distinguishes it from a redundant RTS.

These negative tests concern the supported call and access models. They do not exclude arbitrary memory corruption or establish dead code. No independently motivated narrowing or new test remains. Both IDs are historical blocked hypotheses in local analysis/leads.json, with zero ready proposals. Reopen for a supported stack change, alternate entry, repeated stub layout or non-code boundary convention. The [plan](redirect/r1-return/plan.md) and [review](redirect/r1-return/review.md) preserve the investigation even when local scripts, logs and captures are unavailable.

## Round 2 terminal decision on pass-002

This decision supersedes the round 1 stopping status. The user explicitly waived structural proof only for the verified physical complement `[[115914,1]]`. We recorded $60 in fixed bank 14 at CPU $C4BA as generic Data with Manual provenance and zero confidence. The earlier review still applies. It cannot distinguish a redundant RTS from a boundary byte. There is no new claim about execution or meaning.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map covers 26,710 code bytes, 104,377 evidence-backed non-code bytes and the single fallback. All 522 earlier regions survived unchanged. The [map](../maps/current.json) and [state](state.json) match pass-002, SHA256 f90cd7596547cf4510b7a7354d56a7bc0896bee4d6d50444a7d50036a1e14c6b. Both validated. The checkpoint and [reviewed source](../commentary/source/game.asm) independently rebuilt to the original ROM hash above. The [strict audit](../commentary/audit.json) passed for all 523 regions and 779 unit fragments. See the [editorial decision](../commentary/editorial-audit.md), [uncertainties](../commentary/uncertainties.md) and [lead history](leads.json). Neither prior hypothesis gained evidence. No further pass is indicated. The workspace is ready for archive under the exception.
