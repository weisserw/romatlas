# r3-b: second accuracy sample and raster measurement (2026-12-15)

Nothing in commentary/, the map or state.json was changed. All corrections below are proposals.

## 1. Accuracy
- **Draw:** seed 20261216, quotas and rules written to plan.md before the draw. Same population rule and bank quotas as r3-a, without its 64 routines; plus 4 of the 24 overlays. The sample was not changed.
- **Method:** show.py prints the instructions first and the notes after them. Claims about other code were looked up there. Judgements were stored in results.json before reading-pass.md was opened.
- **Definitions:** r3-a gives them only through its two tables. Used here: *wrong* = the code contradicts it; *imprecise* = not false, but too much, too little or in the wrong place.

| Bank | Routines (of, without r3-a) | Notes | Wrong | Imprecise |
|---|---|---|---|---|
| 6 | 5 of 21 | 36 | 0 | 1 |
| 7 | 5 of 45 | 35 | 0 | 0 |
| 8 | 5 of 59 | 8 | 0 | 0 |
| 9 | 5 of 48 | 31 | 0 | 1 |
| 10 | 9 of 58 | 37 | 0 | 1 |
| 11 | 2 of 4 | 3 | 0 | 0 |
| 12 | 9 of 42 | 57 | 1 | 0 |
| 13 | 6 of 59 | 19 | 0 | 0 |
| 14 | 9 of 98 | 27 | 1 | 0 |
| 15 | 9 of 92 | 23 | 0 | 0 |
| Total | 64 of 526 | 276 | 2 | 3 |
| Overlays | 4 of 24 | 28 | 0 | 0 |

- **Result:** 2 of 64 routines have a wrong statement (3%; 95% interval 1% to 11%, treating the sample as simple random). r3-a had 7 of 64 (11%; 5% to 21%). The intervals overlap, so these two samples do not prove a fall.
- **Estimate:** about 16 of the 526 routines, weighted by bank. With two findings this is only an order of magnitude.
- **Names:** no wrong routine or branch name found.

### Wrong
| Address | Present text | What the code does | Proposed text |
|---|---|---|---|
| 14:$C143, header | slots 3-5 form a waiting list that CompactChrSlots moves up when a visible slot becomes free | CompactChrSlots (12:$8398) rotates every frame, also when no visible slot is free. With four banks in use the fourth is visible in the next frame (static reading; its own header says so) | Slots 3-5 form a waiting list. CompactChrSlots rotates the slots by one every frame, so waiting graphics take turns with the visible ones. |
| 12:$92D9, header | the tempo sum $FF even causes a music step in the next frame | The only call follows Reset, so SndTempo is 0 and $FF + 0 does not overflow. SndWait is 0 too: no stream runs. Seen in a natural power-on (r_silence.py) | Cuts all envelopes, so every channel is silent until its next note. It does not stop the streams. Called only at the start of the program, when no stream runs and SndTempo is 0, so the tempo sum $FF has no effect. |

**Origin:** the sentence at 12:$92D9 was added by the rereading (reading-pass.md lists it as tightened). The one at 14:$C143 is older and was missed.

### Imprecise
| Address | Present text | What the code does | Proposed text |
|---|---|---|---|
| 6:$9EB3 | Floor: the missile disappears; ... | The horizontal missile jumps here too, after a wall | Wall or floor hit: the missile disappears; the facing byte + 1 tells Fragments_Create where it hit. |
| 9:$BA7B | Free end: opposite direction. | Stands behind the EOR #$80 it describes, at code that all segments run | Move it before the EOR: Segments 6-8 (free end): opposite direction. |
| 10:$99F5 | A jump to the left in the first frame, then 60 frames running left. | 60 frames in all | 60 frames: A + left in the first one, left in the other 59. |

Origin not settled: a search for the routine addresses in reading-pass.md gave no hit, and the kept copy of the older notes was made after banks 6-11 had been reread.

## 2. Raster lines
- **Method:** raster.py traces one frame from a frame boundary and turns the cycle of each register write into line and dot (lines 0-239). In 11 modes one scroll value was also changed and the frames compared; mode 4 was checked with a CHR bank.
- **Exactness:** about 3 dots for a write. An interrupt with latch N is taken at the end of line N - 1, and the handler writes in line N. A new X scroll moves the right part of line N by its fine bits and is complete from line N + 1.
- **Runs:** natural = modes 4, 5, 6, 19. RAM-patched = all others. Modes 1 (stage 1-1), 2 (pause there) and 22 (stage 10): only the stage start was patched. The rest: IrqMode and its parameters were also written into the running stage 1-1. The value 9 for mode 6 is from such a run too.

| Mode | Stated | Measured (line.dot) | Agrees |
|---|---|---|---|
| 1 | split at line 191 | status bar address 191.212-230, so the bar shows from line 192 | yes |
| 3 | 32; contents 10 lines later; CutParam7 + 1 lines; $89 - CutParam7 lines | 31.328; 42.309; 80 lines for 79; 58 lines for 79 | yes |
| 4 | from 112 | bank written 112.40 | yes |
| 5 | rendering off at 214 | 213.336 | yes |
| 6 | text window about 52 lines | 170.155 to 222.0 | yes |
| 6 | background off for CutParam8 lines | CutParam8 = 1: 168.33 to 170.155; 9: 10 lines | **no, CutParam8 + 1** |
| 7 | band at 49 + BossBodyVar | 25: 74.152; 80: 129.153 | yes |
| 8 | from 96 | 95.74, complete from 96 | yes |
| 9, 15 | 2 blank lines, moving part, 5 lines, floor 33 lines (mode 9) | 40, 42, 154, 159, 192 | yes |
| 10 | 33-159 | complete 33-159 | yes |
| 11 | from 128, 48 lines | complete 128-175 | yes |
| 12 | 16 lines at StageVar; then SplitVar17 + 1 | StageVar = 100: complete 101-116; then 75 lines for 74 | yes; the band starts one line below StageVar |
| 13 | from 159, 33 lines | complete 159-191 | yes |
| 14 | from 160, 32 lines | complete 160-191 | yes |
| 17 | from 176 | 176.38 | yes |
| 18 | 48 and 97 | complete from 48 and 97 | yes |
| 19 | line 77, at its end | 77.260 | yes |
| 20 | 48, then 112 lines later | complete from 48 and 160 | yes |
| 21 (23 has the same handler) | below 140 | 140.254-290 | yes |
| 22 | band at $90, 21 lines | address 143.221, off 164.215 | yes |
| 24 | SplitVar0D | 108: 108.24 | yes |
| 26 | bank after 32 lines, 95 later, every 17, five times | 32.251; 127; 144, 161, 178, 195 | yes |
| 27 | sprites 32-127 | 32.41 to 128.41 | yes |
| 28 | 79 lines later, 17 lines, six strips | 32.242; 111; 128 to 213 every 17 | yes |

- **One correction:** 15:$F7B8, "the background stays off for CutParam8 lines" should read "for CutParam8 + 1 lines". This routine is not in the sample and not in the counts.
- **Worth a note:** the mode 19 handler leaves the interrupt on, so it runs again at lines 155 and 233 and writes the same bank. This has no visible effect.
- Modes 2 and 25 were traced, but their notes state no line numbers.

## 3. Limits
- One reader; routines of fewer than 8 instructions are not in the frame.
- The emulator (jgenesis core) is one model of MMC3 timing. Real chips differ in when the counter is clocked, so dots and the partly changed line may differ on hardware.
- Patched modes show line timing, not that the game picture looks right.
- Four sampled notes contain claims accepted without a check, such as the emulator remark on stale attribute addresses in the routine at 12:$8789 and "probably" statements about pictures. No sprite pictures were viewed.
- Outside the 11 modes with a frame comparison, the lines rest on write times, not on pixels. Mode 23 was not run.

## Files
plan.md, sample.py, sample.json, show.py, mkresults.py, results.json; run.py, raster.py, r_title.py, r_forced.py, r_forced2.py, r_story.py, r_silence.py, raster.json. source.sha256 lists the source files as read. raster.json is a trimmed copy; r_forced.py, r_forced2.py and r_story.py write the full forced.json, forced2.json and story.json again.
