# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 structural evidence

No prior leads. Verified vector, task, state and indirect dispatch hypotheses. [Structural traversal](pass1/structural.py) uses fixed CNROM slots [0,1,2,3], max_instructions 16000 and 1000-row pages. Static traversal from hardware vectors alone stopped at 861 candidates. $805A is copied by reset into scheduler slot one, entered through $814C as $81EF. $92EB initializes slot two to $A89A. The two routines respectively initialize screen/game and obstacle state. No mapper write changes PRG. [Map builder](pass1/build.py) records boundaries, roles and code preconditions, intended for initial empty map only. Do not rerun on saved map. [Audit](pass1/audit.py) decoded candidates, inspected references, checked gaps and trace alignment. Exact physical ranges are in the checkpoint.

- $9353 pushes biased return to $9384. $9178 dereferences words through $00 twice at $9376/$937C, first by sport then actor state. $A4AE has sixteen skate words and $C61F has surf words through $C643 with zero holes. Targets test controller, modify matching actor fields and join common updates or RTS. Neither zero nor adjacent small motion parameters treated as targets.
- $9DEE preserves contact on stack then subtracts ten and dispatches via $9E07 to three handlers consuming the stack. $AAD5 indexes $AADB to eight slot setup routines. $F975 chooses four matching ROM load/write helpers for CHR. $E935 masks command to four bits and stacks $EC1A words, RTS adds one. Skipped $FFFF sentinels. All five indirect diagnostics resolved structurally. No overlap, illegal opcodes or trace mismatches.
- Static islands and alternate entries are justified by local paired routines, fields, stack and joins, independent of reachability. $8082/$80CD share task stride and scheduler exit. $844E is counted OAM rendering. $8CEB mirrors decimal addition. $B0CE copies parallel actor arrays and $B74D calculates a point like neighboring helpers. $BFBE joins surf clamp, $C10A joins two paths inside state one, $C3D0 mirrors the preceding status setter, $C561 restores two animations and $F89C joins timing logic. No natural use asserted.
- Reviewed direct references and indexed consumers plus repeated layouts, especially $A740 actor animation directory through $A886, $9192 course reader using $9209 family, $E80A sound directory, $861E palette loader, $FA95 and $FF21 display records. $C82D-$E784 and $EC1A-$F35D contain consecutive regular sprite tuples, pointer arrays, tile patterns or sound streams appropriate to those consumers. Labels describe broad groups without asserting original exact subtable boundaries. $FFCE-$FFF9 is uniform data, no stronger padding claim. Header geometry plus CNROM switching and planar slots support four CHR banks. [Gameplay](gameplay.md) and [scenarios](scenarios.json) separate static and sampled evidence. No inventory, boss or ending shortcut indicated. Next phase should explain task return stack, player state, score and sound control and review every source region.
## Pass 001 disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

All 110 regions carry structural evidence, 92 labels, no editorial pass yet. All static provenance. Header 16 data. PRG fixed slots [0,1,2,3], physical = CPU - $7FF0. Counts by physical 8 KiB bank (code / non-code / unknown)

- PRG0 $0010 7664 / 528 / 0
- PRG1 $2010 7513 / 679 / 0
- PRG2 $4010 1989 / 6203 / 0
- PRG3 $6010 3436 / 4756 / 0
- CHR0 $8010, CHR1 $A010, CHR2 $C010, CHR3 $E010 each 0 / 8192 Image / 0

Total 20602 code (9178 instructions), 12182 Data, 32768 Image. Natural sampled 1992 starts/4178 bytes, union including artificial 2859 starts/6006 bytes. [Scenarios](scenarios.json) link CPU start lists and trace summaries. Zero aggregate drops, all detailed events discarded by design (capacity 0), each window cleared before sampling. No natural claim for edited RAM. Initial long trace timed out, replaced with small windows. No incoming leads. No unknown intervals or open structural proposals.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical after inspect, map.validate, save/export, checkpoint. Map SHA256 0f68a7006f97c7825afc76581b5cd778d91fa5b88fdd2edfeea522b903ffaf59. [Checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [state](state.json). Structural classification complete, overall work pending full commentary and editorial audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Redirect 1 · pass-001

[Independent flow, screen endpoint, audio lists and gameplay review](redirect/r1-fixed-prg/handoff.md). No unknown intervals or actionable conflicts. Four direct spawn callers clarify $B0CE. Round copies end before the uniform tail, and none of the 35 inspected audio lists select voice eight. No leads added or updated.
