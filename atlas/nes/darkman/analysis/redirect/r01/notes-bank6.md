# r01 bank 6 (sound driver) findings  (checkpoint pass-001; tools: analysis/redirect/r01/rd.py, music.py)

Dispatchers are `tax; lda TABLE_LO,x; lda TABLE_HI,x; jmp ($000C)` with X = the raw command byte,
so the effective table bases are TABLE+$80 / TABLE+$F0 (that is why the labels looked odd):
- Pattern commands $80-$8B ($8365): lo $879F+$80 = $881F-$882A, hi $87AB+$80 = $882B-$8836 (12 entries).
  $80 $8376, $81 $84DF, $82 $857D, $83 $85A1, $84 **$85F8 (unknown 6 B)**, $85 $85DC, $86 $85ED, $87 $86D6,
  $88 $86F1, $89 $86FF, $8A **$8714 (classified Data, 9 B: iny/lda ($04),y/sta $076E,x/jmp $82C2)**, $8B $852E.
- Order-list commands $F0-$F5 ($83A2): lo $8747+$F0 = $8837-$883C, hi $874D+$F0 = $883D-$8842.
  F0 $83D7 jump, F1 $83E0 repeat, F2 $83EF stop, F3 $8421, F4 $8412, **F5 $8430 (unknown 29 B)**:
  iny; lda ($06),y; sta $06C3,x; pha; iny; lda ($06),y; sta $06C7,x; sta $07; pla; sta $06; lda #0;
  sta $06CF,x; sta $0736,x; jmp $839D  => "switch order list to new pointer" (ends at $844C; $844D rts is known code).
- DMC list commands $F0-$F3 ($88C9): lo $8753+$F0 = $8843-$8846, hi $8757+$F0 = $8847-$884A.
  F0 $88CC, F1 $88D5, F2 $88E4, **F3 $88EA (classified Data, 19 B $88EA-$88FC)**: iny; lda ($10),y; tax; iny;
  lda ($10),y; sta $11; stx $10; lda #0; sta $06FB; jmp $889B => "switch DMC list pointer". $88FD = DMC sample tables.
- Entry $F6 / $8C would read the next table's bytes ($8483 mid-code, etc.): command sets are F0-F5 / $80-$8B / F0-F3.

Music data (music.py parses songs -> order lists -> patterns with handler-derived lengths):
- Song table $91CC, 10 records x 10 B (4 channel order-list ptrs + DMC list ptr) = $91CC-$922F; records 6(tail)-9
  lie in unknown gap $920D-$922F. Song 0 ch0 order list starts $9232. $9230-$9231 = "00 F2" (unreferenced).
- Pattern pointer table $8D3F/$8DA4 (101 entries). 97 patterns reached from songs; every parse ends exactly at
  the next pattern/order-list start; 0 conflicts with classified code. Pattern 9 ($9468-$947C) unreferenced but
  parses to $80. Pattern idx 25/37 point at order lists (unused indices).
- Parsed coverage of unknown gaps: $920D-$922F, $9376-$93B8, $940A-$9468(+pattern 9), $9527-$954A, $96E0-$9715,
  $989E-$9911, $9913-$99E5, $9A89-$9AAF, $9AB3-$9AFF, $9B02-$9B20, $9E17-$9E56, $9EBD-$9F22, $9F50-$9F9F,
  $A0A4-$A0BA, $A0ED-$A125, $A14E-$A186, $A37F-$A3A6, $A3AA-$A4A7, $A56C-$A588, $A64C-$A6FA  (1641 B + 1).
  Per-byte labels in analysis/redirect/r01/music-cover.json.
- Pitch-slide table $8E09 (28 word ptrs, consumer cmd $82 at $857D/$8585) -> records (count,delta)* + `4C lo hi`
  loop (consumer $8612-$8626 cmp #$4C); all 28 parse; loop targets are record starts; data $8E41-$8F7C contiguous
  (covers unknown $8F14-$8F47 and $8F4F-$8F7C).
- Arpeggio/vibrato table $8F7D: 41 word ptrs ($8F7D-$8FCE; cmd $83 operands observed 0..40 in songs; ends where
  first target $8FCF begins); targets $8FCF..$90CB (2 header bytes + data). Covers unknown $8F7D-$8FD3.
- SFX pointer table $8901 (48 words, ends at $8961 = channel/priority table); unknown $8932-$8954 = entries 24-42
  (all point to $8Cxx SFX data).
- Note period table $871D (word entries, smooth descending $06AE,$064E,...); unknown $874A = hi byte ($01) of $01FC.

Unreferenced sound-effect stop routine:
- bank 6 $8077-$809E (40 B): A=effect id; asl/asl/ora #3/tay; for X=3..0 reads $8961,y channel map; if the effect
  uses the channel clear SfxChannelActive($06D7,x), $0782,x and APU regs ($884B,x offset). Ends `rts` at $809E,
  exactly between StartSoundEffect (rts $8076) and StartMusic ($809F). Mirrors StartSoundEffect's loop.
- fixed $ED96-$EDA9 (20 B): tax; lda $03FB; pha; txa; pha; lda #6; jsr $FFE2; pla; jsr $8077; pla; jmp $FFE2 —
  the only ROM occurrence of `20 77 80`; far-call wrapper of the same template as the neighbouring sound
  trampolines; sits between rts $ED95 and observed code $EDAA. No static caller of $ED96 found (byte search 96 ED).
- $84CC: single $60 after `rts` $84CB, before routine $84CD; no branch to it found -> leave/generic (1 B).

Runtime confirmation (artificial scenario; r01): from analysis/snapshots/story.json: write $0499=$0D (stage 13,
Chinatown, SectionIndex 9 -> SectionMusic $AF41[9] = song 9), tap A 4 frames, then 30-frame steps writing
PlayerHealth $0496=$37 (and StageTimer $0498=$30 near the end) until ch0 order pos $06CF = 28 (frame 5317,
snapshot s13pre). emulator.run_until main.pc==$8430 && prg_banks[0]==12 matched at frame 5395; a 1-frame
Instruction trace over 0x18440-0x1845C then recorded all 14 instruction starts of $8430-$844A (x3 channels,
cpu_context [12,13,14,15]). Music data itself is unpatched: song 9's four order lists end with F5 (loop to start).
DMC F3 runtime confirmation (same scenario continued with health/timer writes): DMC list pos $06FB stepped
11 -> 12 -> 1 by frame 8662; from snapshot at frame ~8652 run_until pc==$88EA && prg_banks[0]==12 matched at
frame 8661; 1-frame Instruction trace over 0x188FA-0x1890C recorded all 10 instruction starts of $88EA-$88FA
(cpu_context [12,13,14,15]). Song 9's DMC list ($A61B) ends `F3 1B A6` (loop to its start).
Pattern commands $84 ($85F8) and $8A ($8714) are not used by any of the 10 songs (parse counts: $80 97, $81 458,
$82 233, $83 230, $85 34, $86 29, $88 5, $8B 5) -> static-only (jump-table) evidence; 12-entry extent bounded by the
lo/hi base spacing ($881F vs $882B) and the order-command table at $8837.
