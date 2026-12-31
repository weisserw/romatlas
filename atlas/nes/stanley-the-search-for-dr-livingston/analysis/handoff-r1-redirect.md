# Handoff: round 1 redirect

- Attempt: r1-a1, input checkpoint pass-001. Files: `analysis/redirect/r1-a1/`.
- Classification is unchanged: 262156 of 262160 bytes, 4 unknown. Map, commentary, ROM and toolkit were not edited.
- Byte proposals ready for disassembly: none.
- Ready for commentary: 10 comment corrections (exact old and new text in `analysis/leads.json`, field `comment_corrections`).

## Behavior questions
Nearly all experiments patch RAM. They show what the code does in that state, not that normal play reaches it.

| Lead | Outcome |
|---|---|
| L-006 | Resolved. The bad lastVisitedCell is used. After the checkpoint 0 password the start cell is entered without A. Checkpoints 1-6 showed no difference while idle. A continue does not use this code. |
| L-007 | Resolved. A platform overwrites an enemy in slot 0 and is then created twice. Needs eight live enemies; not seen in a platform room. |
| L-008 | Resolved. The stray byte is rewritten before use; no visible effect. |
| L-009 | Resolved. The write hits `pickupItem` + enemy slot, which is a pickup only for slots 0-3. |
| L-010 | Resolved for crocodile and plant: in slot 0 they cannot keep the player. Python, spider and a holding moth not tested. |
| L-011 | Resolved. No value in the known code selects CHR pages 70-77 or 56/57. |
| L-012 | Resolved. Only the boot RAM clear writes mapRevealed; the same clear is the only source of gameMode 0. |
| L-013 | Resolved. Item $23 is collected silently, and no known code opens dialog $2A. The item's name stays an inference. |
| L-005 | Deferred, not investigated again. |

L-011 and L-012 are static results. They hold for the code found by the traversal.

## Comment corrections
| Location | Lead |
|---|---|
| 3:B18D ApplyCheckpoint (two comments) | L-006 |
| B SpawnPlatforms | L-007 |
| B:ADE7 UpdateGateScroll | L-008 |
| D:A001 UpdateKelkaKeeper_Continue (current text is wrong for slots 4-7) | L-009 |
| ram.inc captorEnemy | L-010 |
| ram.inc mapRevealed, E:CAB5 Mode0EnterArea0 | L-012 |
| D:9CAD UpdateSummitRift, D:BA0E pickup_message_items | L-013 |

Also update the matching entries in `commentary/uncertainties.md`.

## Progression
- Defeated with real attacks after lowering enemy health: Alnuk, Mortuk, the Gut, skull mound. The skull mound's drop gave the Cranis power and dialog $27.
- All seven checkpoint passwords work. The Cranis power opens the gate, and the passage behind it was entered.
- The hooded thief was not hit in 24 attempts; not investigated.

## Rejection review of the unknown bytes
Primary artifacts: `idiom.txt` (every jump or return followed by $60), `refs.txt` (raw words and branches), `notes.txt` (sound values).

### B:B3EA and E:DAD0, one byte each
- Claim tested: Code, an RTS left after a tail JMP.
- For: both sit exactly between a JMP and a proven entry, and $60 is a complete instruction. No one-byte data object is known in such a place.
- Census: 31 JMPs are followed by $60. 28 are proven RTS, 1 is data (C:8064), 2 are these bytes. All 28 have a branch or a dispatch table leading to them, so none is a proven example of an unreferenced RTS.
- References: no branch encoding reaches either byte. For B:B3EA no raw word matches. For E:DAD0 the bytes D0 DA occur once, at B:ADD9, where they are a BNE instruction in proven code (CheckGateScroll).
- Strongest alternative: a leftover or filler byte. Other unreferenced leftovers in code banks include both data (F:E669, 8 bytes) and code (A:8CEC, 6 bytes).
- Why it is not enough: position and opcode value are the whole case, and evidence-policy.md names an unreferenced return opcode as insufficient. RTS is the more likely reading, not an established one.

### A:8B29-8B2A, two bytes
- Claims tested: end of the sound data; two RTS.
- Against sound data: the stream before it already ended with A0. Read as a note, 60 60 is outside everything the decoded streams use (highest note $4A, noise 2-$0F, duration $60 never used) and past the 75-entry tone table. Surplus bytes after five other effect streams are $FF.
- For two RTS: the next byte is a proven routine entry. The only RTS directly after an RTS elsewhere (B:AB5B) is a dispatch-table target, so it does not show unreferenced ones.
- Strongest alternative: filler between the sound data and the code. The two bytes could also differ in role; nothing separates them.
- Why it is not enough: weakening the sound reading does not prove code, and $60 is not visibly non-code either.

No useful step inside this ROM was found for these bytes. Running them by force would prove nothing. New evidence would have to be a new structural constraint, such as another build of the program.

## Not tested or uncertain
- Natural occurrence of L-007 and of a captor in slot 0. Room $05 filled all eight slots, with the camera and player Y set by RAM. The room $3B attempt was inconclusive.
- The planned watch over all scenarios was too slow with tracing. Instead 18 of 47 areas were sampled every 5 frames; doors, slides and ending were not resampled.
- Full-health fights and a normal playthrough.
- Early failed runs are kept in `boss.json`; `l009.json` and `slots3b.json` hold the corrected reruns only.
