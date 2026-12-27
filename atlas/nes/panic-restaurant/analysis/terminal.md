# Panic Restaurant — incomplete structural handoff

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides the four single-byte gaps. [Pass-005 counts](d5/counts.md) separate 67,299 bytes of code and 194,857 bytes of non-code from the gaps. Physical offsets include the header. The stock map and internal state have SHA-256 `41c013f7d58e1271edf0016cd2bf0048c905776787d5b9a79b1358fc28d1f891`. The original image has SHA-256 `3f09a26b3b3eb1beefc14ed90f87916cb40a3ffd63a0d0cc2eedda8a3bd7bda0`.

## Coordinator rejection review

I checked the [exit comparison](redirect/r4/handoff.md), [panel correction](redirect/r4-panel/handoff.md) and [saved return investigation](redirect/r5/handoff.md) against their audit outputs, the [independent correction](d5/handoff.md), branch destinations and annotated source. Each gap contains $60. An RTS can stand alone, so the cutoff argument for incomplete multi-byte instructions in [pass-004](d4/handoff.md) does not apply. Position after a jump or return occurs at four known data starts and at known return instructions. The correction removed the only comparison return without separate control evidence. No universal caller requirement was imposed. The accepted return at $07E2A has matching operation operands as well as its own boundary.

| File | PRG bank and CPU | Open lead | Decisive distinction |
|---|---|---|---|
| $17D50 | 11 at $BD40 | r2-17d50-open | The preceding subtraction returns. Longer suffixes match 8–11 bytes, while a one-byte shift matches only $60. The following arithmetic predicts SEC at this position. The BD40 words cross audio instructions. |
| $195C2 | 12 at $B5B2 | r2-195c2-open | The carry branch skips to $B5B3. The jump to SendSound uses the outer return. All three comparable sound transfers followed by $60 use JSR, which needs that return. A redundant RTS after a changed call and a spare byte are both plausible. |
| $1B1D7 | 13 at $B1C7 | r5-1b1d7-open | The indexed palette begins one byte later. The call saves $B145 and the tail through $A074 leads back to $B146 under stable mapping. The direct $B1C7 references use bank 3. The gap has a precise location but no independent role. |
| $1FC07 | 15 at $FBF7 | r2-1fc07-open | Selector copies six and nine bytes later share five and three bytes. A complete one-byte shift would require $F0 where the intact return stands. That rules out a complete copy but permits an isolated remaining return or unrelated residue. |

The ten push-before-return sites restore saved RAM pairs. No encoded continuation independently selects these bytes. The only same-position call candidate for the sound case continues in bank 8. Forced execution would assume the disputed entry. No repeated data layout crosses a gap. Reopen for a bank-correct transfer, a separately aligned instruction sequence or an independently supported data pattern. The [lead ledger](leads.json) has 23 verified outcomes including the withdrawal and four unresolved entries. No actionable lead remains.

## Coverage and reuse

[Scenarios](scenarios.json) include ordinary title, street and combat inputs and artificial later play, bonus games, boss, duel, reels, credits and final thanks. The two reel visits supersede the early slot-machine deferral. The successful credits setup supersedes the broken transition tests. Of 5,263 sampled distinct ROM instruction addresses, 3,837 came from ordinary input and 1,426 additional addresses from artificial scenarios. Static classifications make no general reachability claim.

Use the current [commentary](../commentary/progress.md), [limits](../commentary/uncertainties.md) and [editorial review](../commentary/editorial-audit.md) together. Historical handoffs refer to local captures, scripts and prior checkpoints. Keep these local. Rebuild fidelity and editorial review do not settle any of the four gaps.
