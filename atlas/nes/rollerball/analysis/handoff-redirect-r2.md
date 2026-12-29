# Handoff: redirect, round 2

Input: pass-003, 163853/163856 classified. Maps, state, commentary and toolkit were not changed. Evidence: analysis/redirect/r2/, details in analysis/investigation.md.

## Proposals
Map: none.

Commentary (ready):
1. **L11**, at 0:87A8, 1:871F, 2:84F1, 3:8506, 4:8705 and in uncertainties.md. "Small random sideways push" is incomplete. When the random size is 0 and the sign is negative, the push is -256. It turns a ball with positive surface speed around at any speed, and a negative surface speed becomes 255. This is 1 hit in 8 in bank 0 and 1 in 16 in banks 1-4.
2. **L11**, limit comment. A sum above 255 becomes -255; a sum below **-256** (not -255) becomes 255. Exactly -256 is kept and later multiplies as 0. "Not watched in play" can go: the swap was measured on all five tables from patched balls.
3. **L12**, comments at 4:A6B3 and 4:AA93 and in uncertainties.md. Replace "open" with: no route was found in normal play, and a search with speeds found none. This is strong evidence, not a proof.

## Rejection review
Residuals: 6:A931 = $CA (file 0x1A941), 5:A931 = $CA (0x16941), 7:F0BD = $60 (0x1F0CD).

### 6:A931, and 5:A931
| Point | Finding |
|---|---|
| Claim for code | A DEX that enters WipeTextLine with the previous message |
| Claim for data | A one-byte value or a leftover byte between routines |
| Decisive evidence | No caller, pointer or reader. The one caller of A932 counts X up after each row, and an entry at A931 would cancel that count |
| What it rules out | This caller using the entry, now or in this form earlier. It does not rule out a removed caller |
| Constraints together | Legal decoding, position after an RTS, no similar prefix elsewhere, no stray byte elsewhere. None separates code from data |
| Strongest competing reading | Leftover DEX from removed code, against a stray byte. Both predict the same ROM |
| Why unresolved | $CA is not visibly non-code, so generic data is not supported. Code would rest on position and decoding only |

The bank 5 byte sits in a full copy of bank 6. It adds no evidence of its own, and nothing selects bank 5. It must follow the bank 6 decision.

### 7:F0BD
| Point | Finding |
|---|---|
| Claim for code | A spare RTS, the exit of a removed or shortened routine |
| Claim for data | A leftover byte before the fill |
| Decisive evidence | No caller, branch, pointer or reader. All nine other single RTS have a branch to them |
| What it rules out | The usual exit pattern of this ROM. It does not rule out an empty routine whose caller was removed |
| Constraints together | Legal decoding and position. The fill starts right after it, and no other bank has a byte before its fill that looks like a marker |
| Strongest competing reading | Leftover RTS, against a stray byte. Both predict the same ROM |
| Why unresolved | evidence-policy.md names an unreferenced return opcode as insufficient. Nothing supports data either |

Leftover code is the more likely reading for all three. That is a judgement, not evidence. Only a caller, a reader or build information (source, a prototype, another version) could settle it. The ROM offers no further test that I can name.

## Answers
| Question | Answer | Certainty |
|---|---|---|
| Can the unknown bytes be decided? | No | Search of the classified code is complete; the conclusion is limited to this ROM |
| Are the bumper limits swapped? | Yes, on all five tables | Code and run time |
| Can a ball reach the cells? | No route found | Strong, not proven |

## Next
- A short commentary pass for L11 and L12, then the final audit.
- No further disassembly or redirect round is justified for classification. The ROM is at a justified terminal incomplete: 3 unknown bytes.
- Not done: a formal proof for the cells, and a run that reaches the last RTS of the routine before 7:F0BD.
