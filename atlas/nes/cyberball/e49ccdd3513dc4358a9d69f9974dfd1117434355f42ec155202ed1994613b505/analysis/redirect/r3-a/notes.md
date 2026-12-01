# Redirect round 3, attempt r3-a

Input checkpoint: pass-003 (maps/current.json == maps/pass-003.json, sha256 5d50f0ad...; verified,
byte_identical). Commentary: round-3 (commentary/source/game.asm sha256 a1054152...).
Classification 100.00% (262160/262160), unknown complement empty (re-summed from maps/current.json:
Code Observed 25413 + Static 8839, Data 95506, Padding 1330, Image 131072).
r1-a and r2-a are reused by reference, not repeated. No map/state/source/ROM/toolkit edits.
Tools: tools/ (rpc.py, daemon.py copied from r2-a with scratch /root/r3a_scratch and a scratch copy
of state.json as --store; sfx2.py, sfx2b.py). Evidence: evidence/sfx2.log, evidence/sfx2b.log.

## Q1. Is sound effect 2's third step (SfxSweepDown $92FB, phys 103179..103199) reached in play?

Question (commentary optional check 1): $92FB is Static code, structurally a handler target of
SfxScripts (word at $9131). Is effect 2 ever started and does it reach that step?

Static facts (source + ROM):
- Effect 2 script ($912B): [$92D0, 60] [$92E6, 120] [$92FB, $FF stop]. SfxTick runs once per NMI
  (Nmi -> SoundFrameUpdate -> SfxTick, independent of MusicEnabled); after PlaySfxNow the first
  handler runs immediately, the timer counts 60 then 120 ticks, so step 3 needs ~182 uninterrupted
  frames after the start.
- Starters of effect 2: every PlaySfx call site loads an immediate A; the only `lda #$02 / jsr PlaySfx`
  is in ShowYardMarkerSprites (bank 13, jsr at $AAC6, return $AAC9). PlaySfxNow's other entry is Sfx_Chain,
  whose only chain targets are effect 3 (effects 11 and 12 `$FD 3`). So ShowYardMarkerSprites is the
  sole starter.
- ShowYardMarkerSprites duration is fixed by its loop: Tmp4C=$C8 and PointX=$28; per iteration
  (paced by NmiCountdown=2) Tmp4C+1 (60-frame WaitFrames only while Tmp4C<$CA, i.e. first
  iteration) and PointX-1, exit at PointX=$F7 after 49 iterations (Tmp4C would wrap only after 56),
  i.e. about 2+60+48*2 ~ 158 frames; A/B on either pad exits earlier. YardMarkers_Done then calls
  PlaySfx 0, which replaces effect 2.

Runtime (natural, no RAM patch, no input; duel_start.snap, same build): run_until PC=$AA77 reached
without any button. sfx2.py: effect 2 started at entry (pos 3, timer 60), step 2 at frame 61
(pos 6, timer 120), script replaced at frame 154 (by effect 10) with pos 6: step 3 never ran.
sfx2b.py (PlaySfx $C270 entries with return addresses): A=$02 from $AAC9 at frame 0; A=$00 from
$AB7E (YardMarkers_Done) at frame 154, then A=$00/$0A from $C2C6/$C2CB in the same frame; next
PlaySfx at frame 710 (A=$05 from $DB63). SfxEnabled=1 in this run.

Finding: in ordinary play effect 2 is started (pre-kickoff yard-marker sweep) but is always cut off
at ~154 frames, before its ~182-frame third step; SfxSweepDown is therefore not reached by the only
starter, and skipping with A/B only shortens the sweep. Structure unchanged (it remains a supported
SfxScripts handler; Static code is correct). Limits: lag frames or a different frame pacing cannot
add the 28 missing ticks because the loop is NmiCountdown-paced and SfxTick is NMI-driven; RAM
corruption excluded. -> lead R3-1 (commentary text only).

## Q2. Are behavior ids $8D-$96 reached by fall-through from id $8C's script?

Question (commentary optional check 2): ids $8D-$96 have real-looking scripts but no writer (r2-a Q2
writer domain); the uncertainty says "possibly reached only by fall-through from $8C".

Static method (new: interpreter PC-advance contract instead of a field +3 watch):
- Script position is field +4 relative to BehaviorScriptPtrs[id]; only AdvanceScriptPc (+1),
  Script_RestoreBehavior (restore saved pc) and Script_Restart change it.
- Per-opcode advance: literal direction/$00 +1 (Tmp60=1 -> Script_EndStep), $F4 +3 on arrival,
  $F3 +2 on arrival (RunRobotScript_Join1), $F2 +1 (none while OffensePlay and OpeningPlay),
  $F1 Script_RotateFacing: both exits `jmp Script_MoveLiteral_Skip25`, past the AdvanceScriptPc
  -> never advances.
- Id $8C script $A814: F2 | F4 40 EE | F3 00 | F1: positions 0,1,4,6 exactly; it parks on $F1
  (rotate facing every 4 calls) forever, so a robot with id $8C never runs into $8D's bytes at $A81B.
  Same terminal pattern as id $86 ($A77D ... F3 00 F1). No other script precedes $A81B.
Finding: the fall-through hypothesis is falsified statically; ids $8D-$96 have no writer and no
fall-through entry (excluding RAM corruption). Reachability stays unresolved-negative in the same
sense as before; classification unchanged (Data). Also: RunRobotScript's header "each command is
3 bytes" is inexact - it always fetches 3 bytes but commands are 1 byte (literal, $00, $F2), 2 bytes
($F3) or 3 bytes ($F4), and $F1 is terminal. -> lead R3-2 (commentary text only).
A runtime watch of field +3 was not run: it could only add a negative observation to a writer domain
that is already complete, so it would not change any record.

## Q3. Residual structure review (no unknown bytes)

- Static code 8839 B: r2-a Q1 closure (8199 B statically connected + 22 islands/743 B with no
  reference; pass-003 correction for $92FB/$F5AE). Q1 above settles the only sfx-handler island
  question. Nothing new to trace.
- 55 unlabeled Data regions in the map. 40 carry the pass-001 generic evidence text "role/format not
  further resolved" although each has a commentary block note at its start (e.g. 86142
  OffenseFormations, 106759 MessageTexts, 109455 YardMarkerChars; checked programmatically:
  every one of the 40 has a dnote). The rest are PCM banks, $FF song fill, bank 11 $BCED zero fill and
  bank 5 $A749 tail with specific evidence. This is a map-evidence/label lag versus the readable
  source, not a classification question -> editorial item R3-3 (final editorial audit).
- ScreenBaseAddrs/ScreenAttrAddrs, bank 5 $A749-$A7FF, bank 11 $BCED-$BCFF: already generic data with
  format explanations; no reader (r2-a Q3 datarefs). No new method: a computed reference would only
  add semantics.

## Rejection review (terminal assessment)

1. Claim "some Static island (22 regions, 743 B) is data, not code".
   Decisive evidence: r2-a evidence/static-islands.txt + control-edge-conflicts.txt (empty): idiomatic
   decodings that jsr Observed routines, end in rts/jmp, contain no jumps into Data and no data read
   targets them. Rules out: any consumer reading them as data (no abs/indexed/immediate/word ref).
   Independent constraints together: grid alignment with neighbours, calling conventions matching
   observed helpers (e.g. WaitFrames, Divide8 families), absence of any table/run pattern.
   Strongest competing interpretation: leftover data that happens to decode - unsupported (no reader,
   no repeated record structure). Outcome: Static code stands; reachability unresolved, not "dead".
2. Claim "$92FB is reached in ordinary play". Decisive: Q1 static timing + evidence/sfx2.log and
   sfx2b.log. Rules out the only starter; scope limited to unpatched RAM and the fixed loop. Structure
   (handler) unaffected.
3. Claim "ids $8D-$96 scripts are reachable". Decisive: r2-a Q2 writer domain + Q2 PC-advance
   contract ($F1 never advances). Rules out writers and fall-through; RAM corruption excluded.
   Classification (Data) unaffected.
4. Claim "screen address tables / bank 5 tail / bank 11 zero fill have a consumer". Decisive: r2-a
   datarefs.py (no direct/immediate reference). Rules out direct references only; a computed one is
   untested but cannot change the generic-data role. No supported revised test.
5. Claim "more gameplay would classify or reclassify bytes". All milestones visited or unavailable
   (scenarios.json); ending unavailable is a static fact (MainLoop_GameOver mode-independent, r2-a Q5).
   Further play changes provenance only (TK-002 trace speed).
No inherited rejection depended on an unsupported prerequisite: each rests on a complete static
reference/writer domain or a fixed-duration contract, and none of them is needed for classification,
which is already complete with evidence. Conclusion: no actionable structural avenue remains.
