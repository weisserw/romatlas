# Redirect r01-a gameplay experiments (artificial RAM-patch scenarios)

Driver: tools/emu.py (spawns `python3 run.py serve`; frames stepped in <=300-frame calls,
max_operations 50,000,000), tools/exp_final.py, tools/exp2.py (args: snapshot, tag,
JSON patch list [[hexaddr,[bytes]]], JSON segments [[frames,[buttons]]], optional export).
All patches are emulator.memory.write to CPU RAM (ROM untouched). Inputs use the NES
`buttons` array form (TK-001). Screenshots/snapshots in scratch/ (disposable; selected
ones kept, see below).

## E1 final stage (StageNumber 7, "stage 8") — VISITED (artificial)
Base traces/snap_base_title_start.bin (frame 896, stage-1 town), +2 frames, then writes
(mirroring EndStageToSelect 28:$9C9A final branch):
$0682=$FF $06B3=$15 $81=$04 $E5=$80 $E9=$E1 $EE=$00 $0190=$00 $04EB=$08 $04EC=$19 $04E2=$00
$84=$07 $0157=$80 $86=$A5 $06F4=$3F.
Frames 120: GameState 1, ScreenSeqState $15 sequence (garbled graphics: the $15 screen was
entered without its normal fade/CHR setup). +200 frames: area $63, Seq 0 — stage-8 town
with enemies, HUD TIME 60:00 (scratch/final_1.png). Movement/attack inputs 1600 frames
ran normally (context banks 28/29 + fixed). Snapshot scratch/final_end.bin.

## E2 ending attempt via BossFightCleared outputs — FAILED (black screen)
From final_end.bin: $06F4=$3F $06B3=$40 $E5=$01 $81=$05 $E7=$40 $E9=$FE -> GameState 1,
area $41, black screen for 1100+ frames, START no effect. Conclusion: the ending is not
the plain stage-7 clear transition; FinalBossDamage (22:$9B01) also sets BossPhase=$F0,
$0159=1, $015C=1 in the final room (entry $A8), consumed by Stage8EntryEvents 28:$9805
and the Var82=$14 room logic. Missing fact: final-room entry/area mapping.

## E3 direct entry $A8 warp — FAILED (crash)
From final_end.bin: $E9=$A8 $E5=0 $E6=$FA $81=4 -> RAM filled with $0D, banks 26/27 mapped,
game hung. Entry ids are not freely warpable with E5=0.

## E4 stage-2 boss — VISITED (artificial)
S14-style stage-2 start: base + $84=1 $06B3=$30 $86=$44 $E6=$FA $E5=0 $81=4, 60 frames,
START 5 frames, 200 frames -> stage-2 town (area $00). Snapshot scratch/st2_town.bin.
Then $06AC (BossPhase)=1: Boss2Update ran (BossPhase 1->2), large boss sprite with
helpers appeared and moved (scratch/boss2_2.png). Not the real boss room (graphics
of the town), so this exercises boss AI only.

## Coverage run (E1 + E4 replay with trace aggregates) — see covrun.out

## E5 final room (entry $A8) — REACHED; final boss not seen
Entry records: FarCall $18/$19 (17:$BC30/$BC48) read 4-byte records at pair-8 $84FE +
entry*4 (bank 16): entry $A8 -> Var82 8, ExitSearchMode 0, AreaId $83; $A5 -> 5/0/$82;
$E1 -> 0/0/$40; $FE -> 1/0/$41 (explains E2's area $41); $BD -> $0F/2/$9B; $BE -> $14/1/$9B.
From final_end.bin: $E9=$A8 $86=$83 $82=8 $E5=$80 $81=4 -> area $83 (desert, rocks),
GameState 1, PauseFlag $017C=1 (snapshot froom_end.bin). BossPhase=1 alone: unchanged
(boss pair not called while PauseFlag set — RunFrameUpdates $CheckPauseFlag). BossPhase=1 +
PauseFlag=0: BossPhase -> 5, screen scrolled right to a building (fb2_2.png); boss not yet
placed. Frontier: FinalRoomScroll needs ScrollPageX=5 and ScrollX>=$80 before
FinalBossPlace; the natural PauseFlag=1 suggests an event script (Stage8EntryEvents /
SpawnEventActor $19) must run first. Next: let the room's event run naturally from
froom_end.bin with no patches for ~600 frames (or press A/B to advance text), then walk
right; then set BossVars+1 ($0700) = 1 and attack to trigger FinalBossDamage -> ending.
E6 (no patch, 1820 frames from froom_end.bin, A presses + walking right): BossPhase stays 0, nothing triggers; the room's boss start condition is not natural from this artificial entry. Deferred.

## Coverage run (tools/covrun.py; trace aggregates, capacity 0)
Replayed E1 stage-8 play (400 frames, movement/attack) from final_end.bin and E4 boss
fight (BossPhase=1, 400 frames) from st2_town.bin: 5540 distinct ROM instruction offsets
(artificial context). All lie inside pass-001 Code regions (outside-code 0) and none
falls in an unknown range — no new reachability evidence for the code proposals; no
counterexample to any data proposal. Output scratch/covrun.out, offsets cov_offs.json.
