# Round 2 redirect handoff (attempt r2-a)

**Status:** complete (not interrupted, not terminal). Ready lead: **L009**.
**Input checkpoint:** pass-002 (maps/pass-002.json = maps/current.json, sha256 dc2c3f54...4557,
983 regions, byte-identical) plus the round-2 commentary source (commentary/source/game.asm sha256 c89b13e5...bbc).
ROM classification is unchanged: 100.00% (524304/524304 bytes classified, 0 unknown). Code Observed is 24550 bytes;
Code Static is 11933 bytes.
Redirect changed only research and lead records: analysis/leads.json, analysis/scenarios.json (two milestones
appended) and analysis/redirect/r2-a/. The ROM, map, state, source and binary were not touched. No server is left running.

## Unknown complement ledger
The ledger is empty (0 bytes). The residual risk is soundness of classified bytes, audited below.

## Questions, methods and results

### 1. Soundness audit of static-only code and generic data
These checks were static, over maps/current.json. Scripts and outputs are in scratch/r2-redirect/.
- **Control transfers into non-code.** I decoded every Code region with its effective bank: banks 1/3/5/7/17
  at $A000, banks 16/18 at $8000, and fixed banks 30/31. That gave 3142 JSR/JMP-absolute/branch operands that
  resolve in the same bank or the fixed bank. **None lands in a Data/Image region.** Every Code region decodes
  with legal opcodes.
- **Absolute ROM reads/writes from code that land in Code regions.** There are 62 such operands, all explained:
  - 56 are MMC3 register stores to $8000/$8001/$E000/$E001.
  - 31:$E4EB `lda $EFAB,x` and 31:$FCDA/$FCE8/$FCEE `$FD00,y` are indexed bases that the commentary
    already explains.
  - **None targets a static-only Code region.**
- **Opcode fetches inside Data regions in the r2-a run:** 0. The r1-a newcov audit also had none.
- **Confidence-0.75 roots (8 regions).** Each was rechecked against independent evidence:
  - **1:$B373, $B3A0, $B3B9, $B3D2** (ids 119/121/122/123). These are targets of the PanelEventHandlers RTS
    table at 1:$B3D5, whose words are $B372/$B39F/$B3B8/$B3D1 (target − 1). Their map evidence still says only
    "gap-start root", so the evidence and confidence (0.9) need correcting. This goes into L009.
  - **3:$A292.** 21 of 91 instructions are fetched in the interior; the decision is unchanged.
  - **17:$B462, 17:$BE6B, 30:$CB25:** see §2.
- **Conclusion.** No counterexample to any code/data decision was found. There is no proposed byte-kind change.

### 2. The three callerless routines
I scanned all of PRG for the address words $B462/$B461, $BE6B/$BE6A and $CB25/$CB24, and for LDA/LDX/LDY
immediate lo/hi pairs that would build those addresses. **No reference was found.** Each routine still has
independent, consumer-anchored structural support:
- **17:$B462** (named PromotionPaletteStep).
  - It has exactly the same `ldx/ldy → ScrPtr2; ScreenState = 7` ladder on AnimFrame as the fade steps of
    IntroLogo1, IntroLogo2 and TitleScreen.
  - ScreenState 7 is LoadBgPaletteFrom25 (31:$FE26). It reads ($B4) **with bank 25 mapped at $A000**.
  - The routine's six pointers $B510..$B560 land exactly on six 16-byte palettes in bank 25
    (phys 210208..210303). The other entries are identical, and the backdrop byte ramps monotonically:
    $0F → $02 → $03 → $13 → $22 → $31.
  - Correction: the commentary's "$B510-$B560" lacks the bank. In bank 17 those addresses are BuildPassword
    code. The "Promotion" role is unsupported.
  - Code status: sound. Reachability: unknown.
- **30:$CB25.**
  - It starts stream $D335 (phys 250693..250702). The stream is preceded by a $FF terminator and ends with $FF
    at $D33E.
  - I inventoried every stream start built by the handlers at $C800-$CD44. $D335 is referenced **only** by
    CB25.
  - SoundCmdJumpTable has 51 distinct entries, and none of them is CB25.
  - So this is a vestigial (unlisted) sound command, together with its own orphan stream. Code status: sound.
- **17:$BE6B** (Debrief_ShowNumber).
  - It has the same shape as Debrief_SkillBonus: load JumpPtr, then `jmp Debrief_EventLine_join2`.
  - It is absent from the debrief step table at 17:$A104. That table includes $BE78, which is the next routine.
  - DebriefNumber ($016E) has no direct store anywhere. The indexed LogBuf stores end at $015F, because
    LogMissionEvent caps at 32 nibbles.
  - So this is a vestigial feature. Code status: sound.

No further caller search is useful; the only remaining avenue would be an arbitrary state sweep, which policy
excludes. The evidence text updates go into L009.

### 3. Commentary runtime questions
All three questions were answered with bounded runs (analysis/redirect/r2-a/).
- **Score "0000" (Q4).**
  - Debrief_EventLine_join3 appends "000"+"0" (or blanks+"0") after the four digits.
  - The r1-a screenshots show "LANDING SCORE 180000" (land_over_01100.png) and the cockpit score "180000"
    (land_continue_*.png).
  - So the displayed score is the stored value × 10000.
- **FixedText column (Q3).**
  - The r1-a route held A, and that **skips** the take-off animation: TakeoffScreen substep 3 jumps to the end
    when Joy1Held & $F0 is set.
  - Natural run with no RAM patches: script frames $10-$14 run ScreenStates 8-$0C, which draw the FixedText
    columns. Each column is the **boarding ladder under the cockpit retracting** (9/7/5/3-byte records).
  - Frame $15 runs ScreenState 6, which closes the canopy. Frame $17 ends the animation.
  - Screenshots: shots/takeoff_fixedtext_montage.png and shots/takeoff_ladder_zoom.png.
  - This natural run fetched 7 fully static regions plus 2 partially static regions (see L009). Coverage:
    takeoff_nat_cov.json and takeoff_newcov.txt.
  - prg_banks were [18,17,30,31].
- **DMC extents (Q1).**
  - In the same natural run, sound $1A at frame $10 produced **721 consecutive dmc_dma reads at $C000-$C2D0**
    with prg_banks [18,17,30,31] (takeoff_nat_dma.json).
  - This confirms DmcSampleA.
  - DmcSampleB (command $0C) was not exercised. Its extent remains computed from immediates (X/A = $50/$C1,
    Y = $20) and does not depend on the carry.
- **Horizon bank 4 (Q2).**
  - Setup was artificial: $0115=11 and $0111=0 at mission select.
  - I flew, then held Left and then Right, with a Read trace on bank 4 (phys 32784..40975).
  - Result: 1792 retained reads, for example CPU $9880 (the record-22 pointer) with prg_banks [4,3,30,31] at
    HorizonView $A0-$B0. Files: readtrace_horizon_bank4_c.json and takeoff_horizon4.log.
  - The HorizonViewTable byte-3 values show that records **9, 10, 14-16 and 20-22** select bank 4. The
    commentary says "14-22", which is a minor correction.

## Proposed corrections (L009; no byte-kind changes)
- **Static → Observed (natural):**
  - id 446 17:$B857 (phys 145511+19)
  - id 448 17:$B873 (145539+19)
  - id 450 17:$B88D (145565+19)
  - id 452 17:$B8A5 (145589+19)
  - id 454 17:$B8BB (145611+29)
  - id 455 17:$B8D8 (145640+11)
  - id 608 18:$9B1E (154414+46)
  - Total: 118 bytes.
- **Partially fetched; keep Static and record the counts:**
  - id 445 17:$B6DB (145131+380): 139/140 instructions; $B6E3 unfetched.
  - id 456 17:$B8E3 (145651+45): 21/23 instructions; $B90A and $B90C unfetched.
- **Evidence and confidence 0.9** for ids 119/121/122/123: these are PanelEventHandlers RTS targets.
- **Evidence text for ids 430, 490 and 704:** the consumer anchoring described in §2. They stay Static with no
  caller.
- **Commentary:**
  - The B462 header: bank-25 palettes, the backdrop ramp, and a neutral name.
  - FixedText = ladder retraction, and the button skip.
  - Score × 10000.
  - The HorizonArtBank4 record list and the traced reads.
  - The DmcSampleA runtime confirmation.
  - Debrief_ShowNumber and CB25 are vestigial.
- **Recipe:** in analysis/leads.json L009.

## Ready leads
- **L009** (medium priority): the map-evidence and provenance updates above, plus the commentary corrections.
  - Replay with analysis/redirect/r2-a/takeoff_trace_nat.py (about 3 minutes, natural, no patches), or reuse
    takeoff_nat_cov.json.
  - Then write checkpoint pass-003 and verify it is byte-identical.

## Deferred avenues (actual reasons)
- **Callers for B462/BE6B/CB25.**
  - Every static reference form was searched: absolute words, immediate pairs, RTS tables, the sound command
    table and the debrief step table.
  - The consumer evidence shows these are vestigial features: an orphan stream, an unwritten variable, and a
    fade step that no screen uses.
  - Finding a dynamic selector would need an arbitrary state sweep; there is no concrete prospect.
- **DmcSampleB at runtime.** Command $0C has no known natural trigger in the routes visited so far. Its extent
  is deterministic from immediates, so a runtime check would not discriminate anything.
- **L003, the remaining generic banks 6, 14, 15, 19-24, and the bank-16 map tables.**
  - They are classified Data, have consumer-level bank notes, and no code evidence conflicts with them.
  - Splitting the bank-25 fade-palette subtable ($B3C0-$B56F) is optional semantic refinement.
  - There is no classification impact, so it was not pursued further.
- **L004 (bank 14 / PCM tails):** no new evidence. Unchanged from r1-a.
- **Gameplay.** The milestones are unchanged from r1-a: landing, refit, promotion, credits, bonus missions and
  the final mission. The natural take-off animation was added. The remaining unvisited items (natural
  two-player game, true pause screen) have low structural value.

## Rejection review
Not required: this handoff is not terminal (L009 is ready).

## Toolkit
No new issues. TK-001 to TK-004 are unchanged. Observed: `trace.query` returns `events`, not `items`. That is a
script expectation, not a toolkit bug.
