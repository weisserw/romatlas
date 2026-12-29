# Round 2 commentary handoff

- Input: pass-002. Map, state, ROM and toolkit unchanged. Structural corrections for the map: none.
- Result: commentary/source/ covers the whole ROM and rebuilds it byte for byte (commentary/verification.json).
  commentary/reading-after.asm is the same source in one file. Remaining ranges: none.
- Round 1 commentary is preserved complete in analysis/round-1/commentary. Regions 183 and 184 were reviewed again.
- review.json: 596 regions and 291 code units reviewed; every source location was checked against its label. editorial_audit
  is pending; the final audit was not run.

## Leads
R1-T1 to R1-T5: all confirmed and applied; status verified in analysis/leads.json.

| Lead | Result |
|---|---|
| R1-T1 | $FB is now RandomCallCount. Equal scores, burst sound and spark type follow its bit 7. New: sound and sparks therefore nearly always pair up |
| R1-T2 | Stub purpose explained once at ResetStub0. Bank 1: works for X from $16 to $80 by the code. Bank 7's own stub seems unused |
| R1-T3 | Music restart after 74 s, beyond any limited turn; first bonus cell is 11 |
| R1-T4 | Stale top edges are drawn, then covered in the same blank |
| R1-T5 | Levels 1-2 alike, 3-5 alike; the MoveKind slip matters only with three or four players |

## Other corrections
- Three wrong symbols, same bytes: AdvanceTurn (rules.asm), VictoryScreen (ending.asm), DrawPlayerTypePanel (menus.asm).
- CheckCursorArrival compares the wrong register, so its three-frame pause restarts while the cursor rests.
- Reel columns in DrawReels; colour bits in StepSignLamp; the out-of-range note of sound $14.
- Fifty constants added; see commentary/progress.md.

## Open
- Names that rest on limited evidence and data without a reader: commentary/uncertainties.md.
- Questions for redirect: none. Toolkit issues: none new; TK-001 stands.
- Next: final editorial acceptance, scheduled by the coordinator.
