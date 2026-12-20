# Pass-001b redirect

[Exact half-open gaps](../../d1/unknown.json) plus file $7C28..7C2C. [Decode](check.py) from workspace root for CPU, offsets and flanks. [Scan](edges.py) uses all mapped instructions with physical offsets. Its peer bank assumption screens transfers only. The apparent misses from $91AC, $9A87, HUD code and $BD06 need their actual mapper wrappers, and $BBFD, $FAAF, $FA6B overlap BIT. The double slot guard in d1/expand.py rejects cross-slot destinations even in the actor pair. No map edits. All proposals Static. No general claim of entry or natural selection.

## C1-actor-pair

$C6A3 and $C6AA install [2,3,14,15] through SetMapperRegister. $C6B1 calls UpdateActors, reading $803C and $808A via type, dispatch $8C81 JMP ($8C). No direct PRG writes in actor banks. The movement, range, queue and free-slot paths below retain that pair. Verify with cited source sites in [commentary questions](../../c1/leads.md). These helper contracts also stand independently of the selectors.

* $BC18..1C incoming N from FireDelay at $9023 and ActorState at $9093, both callers branch on returned carry and complement on obstruction. BMI goes east $BC2A, BPL west $BC20, bypassing BIT. Replace just four data bytes. 
* $A830 countdown, $BAC6 aimed allocation gate, then three attempts via $E44C with BNE exhaustion skip, temporary player Y minus 24 then steps of 16, $B961 initializer and $06A3,Y override. Restores two Y bytes and X at exit. $B94B saves parameter and gates $B961 via delay and $BACC carry. Earlier $B906 masks shot flags and tails into opposite X steps $BA75/$BA65. $B913 is a separate timed shot with $BAC6, fields spaced by 14 and tail to $B9A3 origin routine, failure returns.
* $BADF saves A/Y/X, calls $E44C then stores trajectory, flags and coordinates in parallel shot arrays. **No failure branch** here. Exhaustion returns Y=$FF, so do not assume safe allocation. V inherited across intervening instructions depends on helper behavior, both X paths join at $BB3F to add the saved vertical offset. $BB54 separate dual 16-bit +4 from actor position to $41..44.
* $BDB8 uses $E3B2/$E3DA and $E427, compares Y intervals shifted by 8 with carry result consumed at $979A/$97AE. $BDD7 uses $E33F/$E371 for X, same carry convention at $9407/$9C64/$9C95. $BDF0 variant adjusts edges by 10, same two carry exits.

## R1-actors

Same pair. $8E30 tests distance $30 via $BD4B, carry gates increment of ActorState with branch to own RTS. Five split entries at $8DEF start at $8E3B, so actual selection unsupported. $A903 checks shot interval and creation success through $AC4C and $B829, saves mask result by PHP across $B9A3, BIT skips LDA #$FF, PLP gates 16-bit +24 X adjustment. $BBD1 four combinations of $BBB1/$BBC1 with $BBA1/$BB91 by JSR then tail JMP. $BEA7 two read/modify/write returns with complementary $5F/$A0 masks on actor flags. Compare adjacent flag setters.

## R1-contact

$F4C3 with upper 13 invokes ProbeVerticalTiles. ClimbContact minus eight indexes $FE86 and $FE8C (file $1FE96) giving BC80, BC9F, F4D3 twice, BCA5, BCB6. First clears motion pair then selects low nibble random byte by $493, second sets $742, last two share $BCC7 toggle then paired movement checks $F49E/$F483 and motion $EB44/$EB97 before $F907 resampling. Branch returns align exactly. Fixed targets do not need lower slot. 

## R1-puzzle and R1-sound

$A8AA standalone JMP $A8F9 uses selected dial and cursor OAM write in the same safe input loop. $AA9E calls tile quad and row helpers $DC70/$DC85 then writes two pairs to PPU at +32 with carry correction and Y=4 termination. Upper 1. Bank 4 lower $9867 masks indexed effect descriptor, $986C shared STA $E6 entry. Three iterations shift high bits gating $9888 register clears, mask $FB and reset $FD,X. $98AA checks active bits, calls exactly $986C with A then resets $7C4 and $FC and joins both paths on mapped RTS $98B9. No need for fallthrough from preceding returns.

## R1-fixed

* $CB59 writes X/Y to $2006, pushes A and calls its own low digit entry $CB6A on shifted high nibble, restores then emits other digit with $CD offset to $2007. $CD4C uses just-read axes $64/$65 with sign selecting even/odd A in pairs 0 and 2. $CDA6 sets mirroring, $2000 address and 30 rows, calls $CD8C then falls into second nametable partial clear.
* $E315 mirror ClearCollectedBit with ORA set mask, same saved X, bit split, Y index and restore. $E6AF invokes CompareHighScore then falls into ChooseRandomScene, like score handling before other scene changes. $E904 loads Breaking, compares 2 before HandleVerticalInput rechecks Breaking. Both BCS alternatives converge immediately on $E90B. Weakest multi-byte fragment, repeated field access and exact next boundary support redundant test, no behavior change claimed.
* $F92E actor coordinate pairs and offsets to $2F..32, four paired shifts per axis (Y shifts with high result in A, avoid assuming correct projection). $22 chooses $FE3E/$FE5E indexed base, $03 page, X parity via BIT skip LDY #$40. $F991/$F99D inverse 16-bit pointer steps and $F9A9 uses ($29),Y then $2C for nibble choice. $FBE3 mirror speed decrement using same $FBD4 read, +1 falls through $FBE9 write.

## R1-tails

[Scan](edges.py) counts 88 RTS immediately after 722 absolute jumps, 79 already mapped, versus 14 after 1936 JSR. Nine remaining appear singly after tail calls or loop JMP before coherent routine starts in unrelated banks. Compare mapped file $5719 JMP destination $BBC1, $5F5C and $69CB target $E4D0, $5FA8 targets $BBB1 against identical targets before gaps $547D, $65E8, $6A06. Also $3D46 HUD, $73BE shot, $853E audio, $11BCA HUD, $13DBF actor loop and $1E8E7 player. Variable boundary parity and complete one-byte return pattern across subsystems favor redundant code tails over alignment or individual literals. No branch or execution implied. $BF5F SEC RTS after two CLC RTS mirrors ApproachPlayerX's two SEC RTS and CLC RTS with carry roles reversed. $B5F9 CLC RTS mirrors CheckLeftColumn after exact same third CheckSpecialTile tail. Existing branches skip the flag op in both gaps. Preserve actual targets.

## Runtime

[Recipe](probe.py), [run](run.log), [checklist](../../scenarios.json). First server interrupted at startup [log](probe.log), restarted cleanly. Three artificial 13-frame aggregate windows with zero aggregate drops, detail capacity zero. Only roots outside ordinary instruction starts were BIT aliases at files $239A, $1CD3D and $1FD32. Mode 5 partly drawn puzzle, mode 6 safe including $A8AD with $A8AA skipped, second quest encounter $BD09 and $BE36 in bank 11 then scene 11 island. No normal boss defeat established. Further precise room routing or puzzle solutions would revisit mapped behavior with no identified link to gaps. Existing ending, credits, all four missions and menu evidence retained. No further promising structural continuations identified after reviewing source, directories, call misses and all gap boundaries. Avoid deriving reachability from raw pointer coincidences.
