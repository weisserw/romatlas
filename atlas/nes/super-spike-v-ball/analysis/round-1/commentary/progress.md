# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Completed current-source commentary for all 995 scaffold entries, physical [0,262160). This includes 18,634 decoded instructions across 40,035 code bytes, the remaining 222,125 bytes of tables, graphics and other storage, and no unknown intervals. The [review](review.json) holds 1,603 linked unit fragments split at scaffold boundaries. No deferred reading ranges. Final editorial acceptance remains pending.

The [assembly](source/game.asm) now names the paired windows, stable services, branches, RAM fields, shared work aliases and important flags. Indexed dispatch tables refer directly to the corresponding handlers, retaining null and self-reference entries. Data with no reliable interpretation retains the local binary and a boundary note. See [uncertainties](uncertainties.md) for two structural questions for redirect in pair four, the unusual alternate rectangle code in pair six and limits on interpretation. The local editorial work files in ../analysis/c1 describe this frozen checkpoint only. Preserve subsequent manual changes and avoid replaying them over a later source.

### Reading checks

Line numbers refer to game.asm. The [reading copy](reading-after.asm) has two extra header lines.

- 1013 and 2592 trace slot and pointer triples and the screen command grammar. Corrected the zero-token chain and nonzero-mode count wrap at 2656.
- 4637, 9105 and 9549 show delayed pair choices, the partner and side index bits, triple strides and the tied middle depth case. Reviewed other long positioning, control and animation paths for similar gaps.
- 9996 and 10213 show how a profile, mode and random nibble select weighted alternatives. Candidate static routines at 9189 and 10165 remain data in this baseline.
- 14459, 16294, 17129 and 17662 trace animation timing, gravity simulation, first descending thresholds, signed velocity and endpoint correction, and contact bounds. The alternate path at 17800 preserves three numeric calls with unresolved linkage.
- 23452 shows reversed sprite-piece traversal, reflection, clipping and OAM wrap. 25120 covers trial subtraction. 25494 handles BCD points. 26255 and 27461 connect paired bank verification to interrupt-time mapper preservation. 27026 follows the text cursor, rotating PPU rows and scroll.

The [fresh verification](verification.json) passed byte-identically against ROM SHA-256 48f3ebb95f2436b9ba9f50ab4fe9d3509409f38727a56e6e4f376ce2f03849f9. Source SHA-256 111b3d394d9734151280b7ed743cbe2206283cf9582fa97e77f36791c04b2b3b. The current map, state and both frozen JSON inputs still match exactly. No new emulator trials. No toolkit issues found.
