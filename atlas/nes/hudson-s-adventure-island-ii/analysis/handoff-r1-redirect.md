# Handoff: round 1 redirect

ROM classification: unchanged, 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Proposed byte changes: none.

Input: generated/pass-001 and commentary/source. Evidence: analysis/redirect/r1-semantics/ (start with notes.md).

## Apply next

| Lead | Work | File |
|---|---|---|
| L7 | 29 corrections: two wrong bank symbols, wrong names (milk, star, lift, number round, title cast), two map evidence texts | corrections.json |
| L6 | 168 object names: 133 high, 26 medium, 9 low confidence | objects.json |
| L8 | 27 sound names by place of use | sounds.json |

Disassembly: the two evidence texts and any labels. Commentary: the rest, then build, byte comparison and audit.

## Settled

- Debug menu: no natural route in the code. All writers of the state bytes were listed.
- Boss 8: the second form takes 64 axe hits; then the princess scene and the ending follow.
- Title cast, third death pose and island 8 sprite were viewed.
- Spot check: 42 random routines without error. Code ends, branch targets, uncalled routines and tables without reader do not contradict the map.

## Open, and why

| Question | Reason to defer |
|---|---|
| PRG checksum 43E7 | Negative evidence: 240 variants fail. Needs another game revision or a new convention |
| Ids 28, 2E, 38 (stage 3B) | Pictures are clear but ambiguous; no enemy list was found online |
| Ids 00, A3-A7, land form of 55 | No located use; nothing more to observe |
| Data blocks without a reader | Address search found no reader; static prospects are used up |
| Song titles | No source; names follow the place of use |
| Natural play of late stages, warps and keys | Slow by input; no open question depends on it |

No further redirect round is needed unless applying the leads raises a new question. No toolkit issues found.
