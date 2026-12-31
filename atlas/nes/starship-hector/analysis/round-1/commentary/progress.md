# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary on pass-001a

Current-source review complete for 827 classified regions and six explained unknown intervals. All 10,360 instructions and the mapped data were reviewed. The [inventory](review.json) has 833 reviewed entries and 1,255 reviewed unit records including physical fragments of spanning routines. The source includes register, RAM, object, reused scratch, biased lookup and bank symbols. Direct control targets and the seven groups of synthetic RTS dispatch targets were checked against the listing. No classified ranges deferred. Final editorial audit remains pending.

Verified the audio, ship, object, fixed handler, system, world and menu batches during editing. The [last rebuild](verification.json) after checking the reading copy is byte-identical to ROM SHA256 0baca9bef3ce3c1a73876741934ed88e751a88e02be43963449a6fba07e97a92. Source SHA256 6c21814aeb578615544f2683a4ba3f457975c25f065b1b53dbf20d6990c2d0c2. Refreshed [reading copy](reading-after.asm). Keep [game.asm](source/game.asm) as the working source. Local analysis scripts and notes describe this baseline only and should not be replayed over a later pass.

### Reading checks

Line numbers below refer to reading-after.asm. The corresponding game.asm lines are two earlier.

- 1557 and 2204 show song pointer setup, first-tick timers and the stream interpreter's saved loop positions.
- 3558–3694 track signed deltas through dominant-axis selection, tie correction and the carried error that selects minor steps.
- 11913–12057 walk packed sprite dimensions and variable-width cells, clipping and alternate-half OAM allocation. Grid storage now has pixel names distinct from the same bytes used for map rectangles.
- 12953–13030 explain the pair-five spawn offsets, paired solidity lookup, per-history resources and four relative map pointers. Reading exposed two operand names from the wrong lower bank. All four spawn fields now name the pair-five directory.
- 15147 stacks the update target before contact and shot checks. 16874–17006 cover the literal/run boundary, inclusive run length, palette pair alignment, page durations and bit refill across calls.
- 17819 and 18021–18049 trace a credit character from the banked input through the eight moving slots to a committed background cell. Credits now use distinct aliases for the reused air arrays.

See [uncertainties](uncertainties.md) for the timer data question, unknown intervals and interpretation limits. Whole-ROM classification remains separate. No toolkit issues found.
