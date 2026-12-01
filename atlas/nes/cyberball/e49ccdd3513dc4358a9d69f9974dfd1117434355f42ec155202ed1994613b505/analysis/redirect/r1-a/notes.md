# Redirect round 1, attempt r1-a (input checkpoint pass-001)

Research record for the round-1 redirect. Tools: analysis/redirect/r1-a/tools/
(rmap.py region lookup; codedata.py code-region data-reference scan; cov.py
observed-roots vs map classifier; exp.py patched-RAM gameplay runner; lib.py/rpc.py/
daemon.py RPC helpers; scratch was /root/r1a_scratch, removed at handoff).
Reuse: mkdir /root/r1a_scratch; (cd tools; nohup python3 daemon.py &); then run exp.py / cont.py / e*.py from tools/ (scripts write to /root/r1a_scratch; e6.py needs the e5 end snapshot, regenerate with exp.py e5).
Physical offsets include the 16-byte iNES header. Bank b base = 16 + 8192*b.

## S1. Code-region self-reads (commentary question 1)

Method: codedata.py linearly decodes every Code region of maps/current.json and lists
absolute/indexed data operands (reads, RMW, stores, jmp-indirect) whose target maps,
in the region's own bank context, into a Code region.
Result (8 hits): MMC3 register stores at $E585/$E588/$E58B (writes to $E000/$C000/$C001,
hardware, not data); BinToDecimal16 `cmp/sbc $D47F,x` (X is always odd 1..9, so the read
starts at $D480 PowersOfTen; the rts at $D47F is never read: no conflict); a false hit
from decoding the table itself; and the real conflict:
- bank 12 `lda $9040,x` (@$90A0) and `lda $903C,x` (@$90AA) in ExplosionAnimation read
  $903C-$9044 (phys 102476..102484), which lies inside Static code region
  101547..102639 ($8C9B-$90DF, the 1093-byte orphan whole-gap acceptance).
  Bytes: $903C A9 AD B1 FF / $9040 A9 AD BD C1 FF = two $FF-terminated sprite-tile
  lists (tiles step +4, the second sprite uses tile+2). Preceded by `rts` at $903B,
  followed by ExplosionAnimation at $9045 (jsr target from ExplodeBall). No branch or
  jump targets inside $903C-$9044. -> lead R1-1.
No other code region is read as data by any code. The rest of the $8C9B gap decodes as
coherent routines (RemoveLosingRobots/Crane*/ExplodeBall, called from fixed-bank code)
and e1 experiment observed none of its bytes misaligned.

## S2. Bank 11 $BD00-$BFFF logo nametable (question 2)

ShowLogoScroll (bank 15 $EBAA, Observed) maps pair 5 (banks 10/11), sets Ptr07=$BD00,
PPUADDR=$2100 and calls CopyToPpu with CopyLen=$0300. So $BD00-$BFFF (phys 97552..98319,
768 B) is copied to PPU $2100-$23FF: nametable rows 8-29 (704 B, $BD00-$BFBF) plus the
64-byte attribute table ($BFC0-$BFFF). Content: zero rows with logo tile runs
(32 nonzero bytes, tiles $01-$16, at $BD8A-$BDDB = nametable rows 12-14); zeros elsewhere, attribute table all $00. The 548-byte region
classified Padding (97772..98319) is therefore consumed nametable/attribute data
(blank tiles/attribute 0), not padding. $BCED-$BCFF (phys 97533..97551, 19 x $00) lies
between the rts at $BCEC and $BD00 and has no reader: generic zero fill. -> lead R1-2.

## S3. Bank 13 music song blocks (question 3)

StartSong: header = SongTable[$B399 + 2*(song-1)]; header holds three self-relative
words (square-2, triangle, noise stream starts); copies them to $86-$8B (pointers) and
$80-$85 (so $82/$83 = triangle start = square-2 end pointer). MusicTick consumes
(note, length) byte pairs per channel; note $80 = rest; song ends (loop flag $B3A7+n
or stop) when the square-2 pointer reaches its end.
SongTable: song1 $BC00, 2 $BB00, 3 $BA00, 4 $B900, 5 $B800, 6 $B700, 7 $B500; loop
flags 01 00 01 01 01 01 01. All headers = 06 00 ... (first stream right after header).
Song blocks (header..last byte before the next $FF run) and $FF runs (phys):
- $B4CB-$B4FF FF x53 (111835..111887)
- song7 $B500-$B59D (111888..112045) streams sq2 $B506 / tri $B566 / noise $B568
- $B59E-$B6FF FF x354 (112046..112399)
- song6 $B700-$B72B (112400..112443); $B72C-$B7FF FF x212 (112444..112655)
- song5 $B800-$B84F (112656..112735); $B850-$B8FF FF x176 (112736..112911)
- song4 $B900-$B94F (112912..112991); $B950-$B9FF FF x176 (112992..113167)
- song3 $BA00-$BA4F (113168..113247); $BA50-$BAFF FF x176 (113248..113423)
- song2 $BB00-$BB43 (113424..113491); $BB44-$BBFF FF x188 (113492..113679)
- song1 $BC00-$BF65 (113680..114549); $BF66-$BFFF FF x154 (already Padding)
Checks: every block's noise part has even length; square-2 total duration equals
the triangle total for songs 2-5 and 7 (song1 1472 vs 1536, song6 256 vs 192); notes
are <= $80. Caveat: the stream ends of triangle/noise are not encoded; in songs 3-6
the noise (and in song6 the triangle) stream is shorter than square 2, so the driver
continues into the following $FF bytes (note $FF, length 255) before the song
loops. The $FF runs are therefore page-alignment fill that may be read as stream
continuation: classify as data fill, not "never read". -> lead R1-3.

## S4. Bank 10/11 pair-5 tables (question 4)

- DefenseFormations ($9EC9, bank 10) is consumed as $9EC9 + 35*DefensePlay
  (LoadFormations). 311 B in bank 10 + the 144 B at bank 11 $A000-$A08F (phys
  90128..90271) = 455 = 13 x 35; every record ends with the common suffix
  `..0202a0880702 0202808807 0202608807 02`-style robot entries; the
  table ends exactly where BehaviorScriptPtrs ($A090) begins. Pair 5 maps banks
  10/11 contiguously at $8000-$BFFF, so the table straddles the bank boundary.
- BehaviorScriptPtrs $A090-$A28F (phys 90272..90783): UpdateRobots forms
  $A090 + 2*behavior and loads a word. 256 monotonic non-decreasing pointers; the
  lowest is $A290 = table end; the highest $A95E. -> 256 words exactly.
- BehaviorScripts $A290-$A960 (phys 90784..92528): byte-coded scripts read by
  RunRobotScript (opcode bytes $EF-$FF, direction bytes otherwise); the last script
  at $A95E is F2 08 F7 ending exactly at $A960 before UpdateRobots ($A961).
  Entries for ids ~$9A-$EB step by one byte ($A893-$A8EC, a run of $F2 bytes): many
  ids share one $F2 ("mark done") run; meaning of those ids unresolved.
-> lead R1-4.

## S5. Other table extents found by cross-bank continuation and grid alignment

- PlayReceiverSlots (bank 12 $9D9E, 6 bytes/offense play via BuildReceiverSlotsUp/Down
  `$9D9E + 6*OffensePlay`): 610 B in bank 12 + bank 13 $A000-$A013 (phys
  106512..106531, 20 B) = 630 = 105 x 6. Independent: OffenseFormations is 3675 =
  105 x 35 and PlaySlotRobots (bank 12 $808D) is 315 = 105 x 3; all three are indexed by
  OffensePlay. -> lead R1-5.
- Bank 15 $F745-$F998: $F745-$F764 = 16 words $8000,$8400..$BC00 (1 KiB screen
  bases in a PRG pair); $F765-$F784 = 16 words $83C0..$BFC0 (their attribute-table
  addresses); no reader found (no abs/indexed or immediate-pair reference). BgChrPairTable
  $F785-$F788 is only 4 bytes (SetBgChrFromTableA/B read +0..+3 with index*2).
  Palettes: 16 x 33 bytes $F789-$F998 (every directly loaded PalettePtr value
  $F7CB..$F978 lies on this 33-byte grid; all 16 records have colour bytes <= $3F and a
  33rd byte $0F; Nmi_UploadPalette copies $21 bytes). -> lead R1-6.
- SfxScripts bank 12 $9121-$9182 (phys 102705..102802, 98 B): the 14 SfxScriptPtrs
  ($9183) targets parse as (handler word, duration) records ending in $FF/$FE or $FD+next
  effect byte, tiling 98/98 bytes exactly; all 17 handler targets are Code
  ($91B6,$91CB,$91E0,$9273,$92FB Static; others Observed) -> handler entries gain a
  data-driven caller (jmp (SfxHandlerLo)). Resolves L2. -> lead R1-7.
- Bank 5 $A749-$A7FF (phys 42841..43023): tail of a 1 KiB nametable-format page at
  $A400 whose first $349 bytes are occupied by the options code ($A400-$A748):
  rows 26-29 tile bytes ($D9/$D7 fill + a few tiles) and an attribute table at
  $A7C0-$A7FF. No consumer found (screen pointers reference $A800+). Generic data;
  split from the $A800 screens for readability only. -> lead R1-8 (low).

## S6. Static routines without callers (question 5)

Checked $E5BB/$E5D3 (SetBgChrFromTableA/B), $ED2F (UploadChunkedWithVblanks),
$F5DC (Subtract16FromPtr07), $D174/$D180/$D1CA (DrawTextViaNmi/NmiTextWriter),
bank 11 $BC6D (LoadCtrlFromRecords), bank 10 $8158 (SetupPlay_SelectNametableAlt),
$E424 (Wait1FrameSub), $E50A (WaitTwoVblanksAlt).
ROM-wide search: no word/word-1 pointer, immediate lo/hi pair or jsr/jmp to them
(only $D1E1's own jsr $D174 inside the region, and coincidental byte pairs for
$D1C9/$E509 inside code operands). Each starts right after an rts/jmp of
neighbouring code, ends in rts/jmp, uses known variables/routines coherently
(e.g. BgChrPairTable, CopyLen/Ptr07 conventions) and contains no data-read target
(S1). Structural code claim retained (Static); reachability unresolved (no caller).
No inline-data barrier found. No proposal.

## R. Runtime experiments (patched RAM; artificial scenarios)

See section "Experiments" appended below and analysis/scenarios.json.

### Experiments (all artificial: RAM patched with emulator.memory.write; ROM unchanged)

Base: emulator.start + emulator.snapshot.import analysis/snapshots/duel_start.snap
(2-DUEL ADVANCED kickoff dialog, frame 2827, banks [12,13,14,15]); random inputs on both
ports from lib.auto(seed 3) (choices [], a, b, up, down, left+a, right, right+up, a+b;
steps of 4/8/16/30 frames; buttons arrays per port, TK-001). Trace: trace.configure
enabled capacity 0 (aggregates only) from TRACE_FROM; analysis.contexts dumped.
Command: tools/exp.py NAME PATCHES SEED TOTAL TRACE_FROM.

| id | patches | frames (trace from) | outcome | static B newly observed |
|---|---|---|---|---|
| e1 | $0669=00 $0670=05 | 1600 (860) | clock 0:00 at ~924, END OF PERIOD scoreboard ~1216, Period 0->1 | 643 |
| e2 | + $0673=02 | 1700 (990) | Period 2->3, ShowFinalScoreScreen path executed | 721 |
| e2c | as e2, untraced, no input after 1170 | 1170+1200 | screen = "HALFTIME / PREPARE FOR SECOND HALF" (e2c_halftime_screen.png) | - |
| e3 | $0669=00 $0670=05 $0673=05 $06CA=06 | 2100 (990) | RemoveLosingRobots: crane carries off side-B robots (slow) | 1056 |
| e3b | continue e3 end snapshot (tools/cont.py) | 270 untraced + 600 traced | Period 6, MatchOver=1, MainLoop_GameOver $E0E0, ReturnToTitleIfOver $F9CC, title menu, new team select | 97 |
| e4 | $069C=00,02 $00DC=02 $00DD=02 | 700 (0) | play select not reached in window (superseded by e4b) | - |
| e4b | same | 1500 (700) | OfferRobotUpgrade body (static $D7FB region, 111 B) executed after offense play select; funds unchanged (random answer) | 584 |
| e5 | $00DC=00 $00DD=00 $06B4=05 | 1300 (0) | AdvanceDown: BallHeat 6 -> ExplodeBall/ExplosionAnimation -> CraneClearsBall | 1218 |
| e7 | boot, no input; $009E=EC after 450 traced demo frames | ~1860+450+600 | attract demo = 1P coach select; CheckDemoTimeout body executed after patch | 260 |
| e8 | natural: boot, menu right x2 (after frame 1400), start; random seed 11/12 | 1500 untraced + 450 traced | 2-TEAM (PlayerMode 2) kickoff and live play | 338 |
| e6 | continue e5 end snap, $00DC=00 $00DD=00, seed 7 /10 frames | 1000 (450) | ReplaceRobotSequence: RESERVE QUARTERBACK screen, $00DD 0->4 | 768 |

Union over e1,e2,e3,e3b,e4b,e5,e6,e7,e8: 3814 B of Static code observed executing (124 regions;
evidence/coverage-summary.txt); 0 roots in Data/Padding, 0 roots off the map's
instruction grid. In e3 none of the roots fall in $903C-$9044 (R1-1).
Trace speed with aggregates ~1 frame/s on this host (TK-002 confirmed).
