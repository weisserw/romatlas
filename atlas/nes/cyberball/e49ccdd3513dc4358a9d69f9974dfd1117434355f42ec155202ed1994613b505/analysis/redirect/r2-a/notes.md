# Redirect round 2, attempt r2-a (input checkpoint pass-002)

Research record only: no map, state, source, ROM or toolkit changes. r1-a (analysis/redirect/
r1-a/) is reused, not repeated. Tools: analysis/redirect/r2-a/tools/ (graph.py control-edge
graph + per-Static-region support; closure.py transitive static reachability from Observed
code; datarefs.py data-region reference check; dis.py map-aligned disassembly; screens.py
screen-upload source resolver; e9.py purchase experiment; cov.py roots-vs-map; lib/rpc/
daemon/shot RPC helpers, scratch /root/r2a_scratch, removed at handoff).
Physical offsets include the 16-byte header; bank b base = 16 + 8192*b.

## Q1. Is any Static code actually data, or any generic Data actually code? (commentary Q)

Prior: r1-a S1 (data operands hitting Code: one real conflict, fixed by R1-1) and S6
(no-caller routines checked for references). New, materially different checks on pass-002:

1. Control edges (graph.py conflicts): every jsr/jmp abs/branch decoded from every Code region,
   in its bank context, landing in Data/Padding or mid-instruction -> **0 hits**
   (evidence/control-edge-conflicts.txt is empty). 90 banked targets from fixed-bank code
   (unknown $8000-$BFFF bank) all hit an instruction start in at least one candidate bank.
2. Transitive support (closure.py): following jsr/jmp/branch/fall-through edges from all
   Observed instructions reaches **8199 of the 8964 Static code bytes**. Only **765 B in 24
   islands** lack a control path from Observed code (evidence/static-islands.txt).
   Per-region first-hop breakdown (graph.py static): fall-through from Observed 3842 B,
   edge from Observed 2382, edge from Static 1640, pointer-only 248, no reference 852.
3. Islands inspected individually (dis.py): all coherent, idiomatic code, none data-like:
   - dead tails after jmp/rts using the local idiom: bank 11 $AE41 (lda $64; jmp $AE4D like
     its siblings), $C620 (lda #$FF; sta $06A6 before rts $C625), $D4CE (pla; jmp $D4DE,
     the loop exit actually branches straight to $D4DE), $E40A (ldx #1 alt entry of the
     wait loop at $E40C), bank 10 $8158;
   - an unused helper library in bank 15: wait-for-button/release variants $EDE8, $EE1A..$EE56,
     $EEB3..$EEFD (same pattern as Observed $EE01/$EE57..$EEB2), signed divide $EF37 (calls
     Observed $EF1A/$F6D9/$F6E0), $EF74, 16-bit add/sub/inc helpers $F5BD, $F5D0, $F5DC, $F715
     (sign test after jsr $F6F3), SetBgChrFromTableA/B $E5BB/$E5D3, wait helpers $E424/$E50A,
     UploadChunkedWithVblanks $ED2F (+ its only callees $ECE6/$ED17), DrawTextViaNmi/
     NmiTextWriter $D174 (+ only callees $D0C8/$D108), bank 11 LoadCtrlFromRecords $BC6D;
   - pointer-only: $92FB (SfxScripts handler word), $F5AE (IRQ vector target: a lone rti).
   Word hits for $EDE8/$EF37/$F5BD in banks 0-4/8 Data are coincidental screen/PCM bytes.
   Reachability unresolved (no caller); structural code claim stands (library idiom,
   calls into Observed routines, rts/jmp ends, no data reads into them, no edge into data).
4. Hidden code inside Data (any bank): scan for `20/4C lo hi` whose target is any known
   jsr target (fixed bank, or banked with matching pair) -> **0 occurrences** in any Data region.
5. Data regions in banks 5,10-15 without any code reference (datarefs.py; abs/indexed operand
   in a compatible bank context or immediate pair): only the r1-a-known ones (bank 5 $A749,
   bank 11 $BCED zero fill, LogoAttributes, SfxScripts/Song blocks (reached via data pointers),
   $FF song fills, ScreenBaseAddrs) -> evidence/unreferenced-data-code-banks.txt.
Result: no code/data contradiction anywhere; no classification proposal. Useful for
commentary/provenance: the 765 B island list and the "unused helper library" description.

## Q2. Shared $F2 behaviour-script run ($A893-$A8EC)

Writers of the behaviour field (TeamA+3,x) found in source: LoadFormations/PlaceFormation*
(byte 2 of each 5-byte robot entry of OffenseFormations $906E x105 and DefenseFormations
$9EC9 x13), Script_SetBehavior (CmdArg1 of script opcode $F6), PickBehaviorByRole ($F9/$FA),
StartPassReaction ($0B/$FA), SetDefendersPursue ($F9), Script_FindReceiver path ($FF),
Script_MoveLiteral (random $FD/$FE), StartStumble ($F0 + RandomBelow(8) = $F0-$F7),
Script_RestoreBehavior (saved copy), RobotEntranceAnimation ($FF, robot 0).
Domain: formation byte 2 = {$01-$89, $8C, $FA, $FF}; $F6 operands in BehaviorScripts =
{$8A, $8B, $FA, $FF}; constants {$0B, $F0-$F7, $F9, $FA, $FD, $FE, $FF}.
BehaviorScriptPtrs: ids $97-$F0 point one byte apart into the $F2 run $A893-$A8EC.
=> No static writer produces ids $8D-$EF; within the run only id $F0 (stumble roll 0) is
produced, landing on the last $F2 at $A8EC (followed by 08 08 08 08 08 08 EF = six steps then
restore). The run is therefore one-byte "mark done" placeholder entries for unused ids
$97-$EF plus the stumble-0 entry. (Ids $8D-$96 have non-trivial scripts but are also not
produced by any writer; they may be reached only by script fall-through from $8C.)
Limits: excludes RAM corruption; dynamic $F6 operands are literal script bytes so the
domain is complete for the listed writers. Commentary-only (lead R2-3).

## Q3. ScreenBaseAddrs/ScreenAttrAddrs ($F745/$F765) consumer

Only abs,x reads in $F600-$F9FF are BgChrPairTable $F785-$F788 by SetBgChrFromTableA/B
($E5BB/$E5D3), which are themselves no-caller island code (Q1). Immediate #$F7 uses are
palette pointers ($F7CB/$F7EC). So the two address tables + BgChrPairTable + its two readers
form an unreferenced screen-helper group. Generic-data classification unaffected (R2-4 note).

## Q4. Upgrade purchase branch (deferred in r1-a) -- experiment e9 (artificial)

Changed method vs r1-a e4b: instead of random inputs at the offer, emulator.run_until stops
at PC=$D84B (OfferRobotUpgrade_Skip9) and the purchase choice is driven from the code
contract (SelectOfTwo1P: left -> SelDirection 2, A confirms; OfferRobotUpgrade buys on 2).
Recipe: tools/e9.py 3 (duel_start.snap; patches $069C=00,02 $00DC=02,02; lib.auto seed 3
stepped with run_until max step*12000 ops; offer reached ~frame 1082; 150 idle frames;
trace aggregates on; port 1 left 8f/8f release, A 8f/8f release; 150 frames).
Result: screen "BLUE TEAM / SPEND $30,000 TO UPGRADE SMOKING PLAYER? YES/NO", TEAM FUNDS
$51200 (evidence/e9_upgrade_offer_left_selected.png); after A: FundsA $0200 -> $00D4 (-300),
QbCondition $DC 2 -> 5. So funds are displayed x100 dollars, and QbCondition < 3 is the
"smoking" state. 1458 roots, 0 outside Code, 0 misaligned; **125 B Static code newly observed**
in 5 regions incl. the purchase body $D8A2 (28 B) and SelectOfTwo1P choice paths
(evidence/e9-coverage.txt, e9.ctx.json.gz; contexts carry the toolkit's artificial tag).

## Q5. Later-game / ending milestones

MainLoop_GameOver ($E0E0) calls ReturnToTitleIfOver unconditionally (no PlayerMode test);
TitleScreen follows. No mode-specific ending/championship path exists in code; 1P differs
only in the opposing-coach selection (visited in the attract demo). Scenario recorded as
reviewed (no separate ending), consistent with r1-a e3b.

## Q6. Banks 0-5 screen pages (per-screen split, deferred in r1-a as readability only)

screens.py resolves every jsr UploadNametable1K ($E8C3: copies exactly $0400 bytes from Ptr07
to the visible nametable) with its preceding immediate Ptr07/Ptr08 and PRG-pair selection
(evidence/screen-uploads.txt). Direct pages: pair 1 (banks 2/3) $B400 (reserve QB), $B800
(options), $BC00 (halftime); pair 2 (banks 4/5) $8000, $8800, $8C00, $9000, $9400, $9800
(upgrade offer), $9C00, $A000, $A800, $B400, plus $AC00/$B000/$B800/$BC00 with the pair set
by the caller. Computed pages: PlayBookPagePtrs $C685 (20 words, all $400-aligned $8000-$BC00)
with pair 0 ($CC10: index = 5, or jsr $F701 with A=9, chosen by a $0662 range test) and pair 1
($CCC1: index = 1, or jsr $F701 with A=$0A) and CHR tables
$C6AD/$C6BE. Every pointer is $400-aligned and the copy length is a fixed $400: the consumer
contract fixes a 1 KiB page grid. -> lead R2-5 (readability split with consumer labels).

## Unknown complement
0 bytes (pass-002 is 100.00% classified: 262160/262160). No ledger groups; nothing to refresh.
