# Round 2 redirect handoff (attempt r2-b)

Input: r1-disassembly map (262160 / 262160 bytes classified, sha256 b6286e65...), round-2 commentary. Unknown bytes: 0.
Output: research and lead records only. Details: analysis/redirect/r2-b/findings.md. Texts to apply: corrections.txt. Sample: sample.txt.

## Result
- Sample: 130 comments, 0 wrong, 3 imprecise. No bank needed a further check.
- 2:$BBE5 soft lock: natural. 4:$AB98 wrong slot, at every change from the bench: natural. BounceSpin never nonzero when read: static, natural and one artificial run.
  0:$B2BE two rolls: computer defence artificial. 0:$ACF2 same team twice: natural. 5:$9DC3 label shift: natural. 7:$EED3 walked batter never on base: natural.
- New: 7:$F289 moves every runner one base at strikeouts and walks in simulated games: natural.
- Milestones: field shift and squeeze natural; 100-run ending with a patched score.
- Leads ready: L-006, L-007 (commentary text only).

## Rejection review, extending round 1 (its points A to D stand on unchanged premises)
**E. "The new wild paths show that some byte is misclassified."** Decisive evidence: the only wild jump goes to $C280, an instruction boundary the map already has; the out-of-table reads take existing
data or code bytes as values. Rules out: a second code or data reading of those bytes. Strongest competing reading: a hidden handler behind table index $FF; it ends in a video-memory copy
that destroys the picture. Outcome: classes stand.

**F. "The shifted player 1 label is intended."** Decisive evidence: X is loaded from LabelY, and the label sits where no other label does. Not ruled out: a wish to make the exchange visible.
Outcome: probable slip, wording kept as a judgement. No text in the ROM can decide it.

**G. "Runners in simulated games advance on purpose at a strikeout."** Decisive evidence: the step comes from PlaceRunnerOnBase, and the same path sends a runner from second to home at a walk without a run.
Not ruled out: that the developers knew and accepted it. Outcome: original slip.

## Open, with reason
- 4:$ACF3 for the computer manager; 6:$8983 unit; 6:$96FB, 6:$AE04, 6:$8288, 6:$A3FF, 6:$A5D3, 6:$AB83, 6:$8091, 6:$B1EB: read only. No class or name depends on them.
- Runner on third at a simulated strikeout, a computer substitution in a simulated game, a pinch hitter for the pitcher: static only, same instructions as the observed cases.
- Meaning of unread bytes, state 28, the replayed extra innings: no reader or text in the ROM answers these.

## Next round
Disassembly: not justified, no unknown byte and no counterevidence. Commentary: a short pass to apply L-006 and L-007, together with the pending editorial audit. Redirect: no concrete question left that would
change a class, name or statement.
