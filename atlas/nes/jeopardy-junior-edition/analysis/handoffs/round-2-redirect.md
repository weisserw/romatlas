# Handoff: round 2 redirect

Input: checkpoint pass-002, 131,088 bytes classified, 0 unknown, 685 regions. ROM, map, state, source, commentary and toolkit were not changed.
Proposed: 0 bytes change kind or owner; 5 region labels change. Accepted: none yet; the disassembly phase decides.
Scripts and logs: `analysis/redirect/round-2/`. Ledger: `analysis/investigation.md`.

## Ready leads (details in `analysis/leads.json`)
| Lead | Region id, offset, length | Change |
|---|---|---|
| R2-L01 | 64, 4236, 1 (0:$907C) | `UnusedReturn` -> `LoneReturn` |
| | 170, 12545, 3 (0:$B0F1) | `UnusedJumpShowClue` -> `JumpToShowClue` |
| | 657, 12883, 68 (0:$B243) | `TxtUnusedMustWager` -> `TxtMustWagerFromBoard` |
| | 287, 32811, 3 (1:$801B) | `VecUnused` -> `VecReturnOnly` |
| | 329, 39822, 1 (1:$9B7E) | `UnusedVectorTarget` -> `ReturnOnly` |

## Answers
1. Labels: ready (R2-L01). The map is the sharing deliverable, and "Unused" claims more than the evidence: no reference found, reachability unknown (evidence-policy.md). The archive would otherwise ship two names for the same bytes. Reverting the source instead would bring the overclaim back. The cost is low: only names change. The disassembly pass is a scripted rename with asserts. Commentary needs no rewording; carry the reviews over with `carry_review.py`. If the coordinator decides that renames alone do not justify a cycle, the lead can wait for the next cycle that changes the map for another reason. It must be applied before the archive.
2. Archive policy: coordinator decision, no action.
3. `BoardFrame`: **confirmed, no correction needed.** The run was `computer_row.py` from a one-player board (snapshot `b1`; see Reproducing). Patches, all artificial: `ChoosingContestant` $83=1, `ComputerColumnMoves` $97=0, `ComputerRowMoves` $98=v. No buttons were pressed; each case ran for up to 600 frames. Results:
   - v=0 or 4: the cursor moves one amount down, then presses A, so row 1 is chosen.
   - v=0 with row 1 already taken: row 2. With row 0 taken: row 2, one below the first remaining amount. With only row 0 left: the cursor wraps back to row 0.
   - v=1, 2 or 3: the first remaining amount (row 0, or row 1 if row 0 is taken).

   "One time in four" assumes that the low two bits of `RandomB` are evenly spread, which was not measured. Optional, more precise wording for the comment at `BoardFrame` `@ChooseAmount`: "Take the first amount that is left, or, when the low two bits of the random value are 0, the next amount down that is left (wrapping to the top): 0 becomes $FF after one step, so the second look finds the low bits set."
4. Sweep: no structural defect.
   - `audit2.py` checked 1,553 control targets, 12 vectors, 51 far calls, 12 frame-handler installs, the stream command table and all indirect jumps. None of them reaches Data, Text, Image or Padding, and none lands inside an instruction.
   - No Code region straddles its end, and nothing dispatches through RTS.
   - `incbin_text.py` compared 117 quoted text slices. All match, except that code $66 (the P-in-circle sign in the credits, `TxtCreditsRest`) is missing from the character code list in `game.asm`. Commentary correction: add "$66 the P-in-circle sign" to that list.
   - `review_locs.py`: all 2,184 `review.json` locations are inside their own region. Each of the 750 unit lines leads to its own label.

## Rejection review (terminal for classification)
| Candidate claim | Decisive evidence | What it rules out | Independent constraints together | Strongest competing interpretation | Verdict |
|---|---|---|---|---|---|
| `LoneReturn` 0:$907C (1 byte) is code | $60 right after `ReadPadsDone`'s RTS. Nothing references $907C or $907B (`callerless.py`: operands, words, address-1 words, far calls, indirect jumps, stack pushes) | not a jump target of any known path. Reachability stays unknown | a 1-byte RTS between two routines, after a boundary that R1-L03 split and confirmed | a leftover byte with no role. An RTS alone is weak evidence of structure (policy) | Code/Static stays. It is one byte, and calling it Data would claim a non-code role that is just as unsupported. Name it per R2-L01 |
| `JumpToShowClue` 0:$B0F1 and `DrawResponseAndWait` 0:$B932 are code | complete instructions that rejoin live code (`JMP ShowClue`; `JSR DrawResponse` falling into `FinishRevealFrame`). The instruction before each is unconditional. No reference | data inside them. Natural use is unknown | the bytes are a well-formed JMP/JSR to verified entries, and the boundaries come from live code on both sides | dead leftovers of an edit | Code/Static stays |
| `ReturnOnly` 1:$9B7E and `VecReturnOnly` 1:$801B are code | the vector `JMP $9B7E` sits in bank 1's far-call table, and $9B7E is an RTS. No `ldx #$1B` reaches FarCall with bank 1 | a caller | the table layout ($8000 + 3n JMPs) | the vector slot of an entry that was removed | Code/Static stays |
| `B1_Delay`, `B2_Delay`, `B3_Delay` at $FF9D are code | byte-identical to bank 0's `Delay`, which is Observed. No JSR to $FF9D in banks 1-3: at $FFE3 each bank calls its own loader | being called in banks 1-3 | the $FF80-$FFFF block is copied into every bank so that code survives a bank switch | copy-filler that is never executed | Code/Static stays: the bytes decode as the known routine. Unreachable in those banks, which the comments already say |
| `CheckResponse` $C457-$C4B5 is code | complete decoding, same helpers. $0A is cleared and never raised before `cmp #4` at $C453 (R1-L07, `responses.py`) | entry from this routine. Data | runs over 1,952 responses; patched clues stop at $C455 | an unfinished second matching method | Code/Static, never entered (already in the evidence) |
| The 13 padding regions (8,378 bytes) are filler | all $FF; each follows an RTS or RTI; no operand, vector, word or far call reaches them (`audit2.py`) | code or tables in them | uniform runs and bank-tail layout | erased data | Padding/Static stays. The comments say "no reference found" |
| Observed vs Static is right | 51 Observed regions fully fetched in ordinary play. Four regions are complete only with RAM-patched runs | over-claiming | convention: Observed means ordinary play | the policy also allows "observed in an artificial scenario" | Keep Static. Promoting them would only change provenance, not classification, and would mix the two kinds of evidence |

## Is another cycle justified?
Only to apply R2-L01: a light rename pass and a commentary re-prepare, together with the $66 note and, optionally, the `@ChooseAmount` wording. No classification lead remains. Every byte is classified, and the sweep found no code/data conflict. Further research would need new evidence about the caller-less entries, which the ROM does not contain.

## Reproducing
`make_title.py` writes `scratch/title.snap`. Next, `analysis/redirect/round-1/play_setup.py 1` writes `b1`, and `computer_row.py` reads it. `scratch/` was cleaned afterwards. The static scripts run as they are.
