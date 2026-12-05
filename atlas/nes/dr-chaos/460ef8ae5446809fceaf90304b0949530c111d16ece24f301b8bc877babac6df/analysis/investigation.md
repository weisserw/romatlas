# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — disassembly pass, checkpoint round01-final

Initial ledger had no prior leads; baseline established once and verified. ROM title identified visually as Dr. Chaos. Consulted NES manual/guide only for control/progression hypotheses (`gameplay.md`); classifications derive from local bytes, static semantics and accepted instruction fetches.

Structural batches and scope:
- Reset vector physical `$1C825` -> CPU `$C815`, NMI physical `$1C010` -> `$C000`, fixed effective banks14/15. IRQ vector `$0700` is RAM, and does not justify any ROM upload origin. Static fixed-bank closure respects supported instruction boundaries; calls can change lower bank without changing fixed physical identity. `round01-code-review.json` records the final connected candidate set; actual observed roots live in per-run context files.
- `$C440` pops return address, reads two following inline parameters and returns after them. `$C584` consumes bank+pointer triple, saves/restores selected bank. `$C53A` pops indexed inline pointer target and jumps indirectly, so generic continuation is a barrier. Explicit inline slices are Data, never code by accidental decoding. `$C566` writes the bank selector and verifies it against `$BFFF`; every physical 16KiB bank's final byte matches its selector. Effective 8KiB slots are twice selector / twice selector+1 plus fixed14/15.
- Complete sprite/font/environment tile-sheet inspection supports the specific Image blocks in banks0/1; neighboring mixed sprite/index records stay generic Data. Banks2/3 show finite low-valued metatile and repeated level-column layouts. `$CF1E` selects descriptor tuple; `$CF6E` reads columns in descriptor-selected bank and expands metatile definitions from bank2. Whole inspected non-code portions are generic Data without invented table extents. `round01-data-review.json` records complete 256-byte chunk summaries, `round01-data-consumers.txt` the concrete consumer mechanics. This establishes code-versus-data independently of natural selection of every layout.
- Conservative banked call/branch pass follows supported direct entries and locally inspected preserving helpers; unresolved call effects stop propagation. 621 new instructions / 1354 bytes were added in this batch. `round01-banked-static-review.json` retains 140 specific diagnostics as redirect inputs, rather than assuming all call returns preserve banks. No unofficial opcodes appeared in these accepted static slices.
- Twenty-five additional uniform unknown slices (1410 bytes) were inspected at exact physical endpoints with neighboring bytes and absence of conflicting classified instructions. Generic Data claims only; no original generator/fill-purpose claim. `round01-uniform-review.json`.

Progression outcomes and failed-method scopes:
- Natural title/New Game, corridor attack/jump and first-person room observed. Initial left movement hit the entrance step; jump+left solved the obstacle. Later holding up at the aligned door entered room7. Start then A from a clean hallway snapshot naturally displayed password menu. These routes are independently reproducible through run01–09 and run19 scripts.
- Simple RAM stage/room command-state patch remained in the room interaction loop (run10). This falsifies that shortcut's sufficiency, not stage selector validity or non-code layouts. Supported post-room continuation `$CCC0` with RTS to `$C86B` (run11) successfully initialized selector3. Selectors0/6/10 were then visited from restored clean room with the same documented initialization contract (run14). Observed after edits is artificial scenario execution, not proof of natural progression.
- Partial redraw entry `$CE0E` omitted `$C06F/$C1F1` rendering-disable precondition (run12); corruption rejects that recipe. Supported full redraw `$CE77` (run13 onward) restores valid graphics. Do not retry the incomplete entry unchanged.
- Bank4 `$9248` checks moving player X exactly `$0B00`; it sets arena flag63 and camera bounds and initializes boss transition. Artificial X=$0AFF then right crossed that supported boundary for selector3; worm boss visibly active (run15a/run16). Selector10 at the same Y was obstructed (run15b), so understood arena flags/camera and `$CE77` redraw were used instead. Final orange boss visibly active with two object records (run17).
- Final laser phase/one-hit counters and positioning were patched in run18. Laser/boss projectiles and combat occurred, but HP counters09 remained one and completion075D stayed zero. This rejects a claim of accepted lethal collision/ending, not the final boss identity, structural handler or code/data classification. Next research should inspect collision request flags74/7D, E341 stack/counter contract and exact final death transfer. Do not repeat unchanged projectile input. Ending was attempted but not visited; later stage variants1/2/4/5/7/8/9 remain explicitly deferred in the progression checklist.
- Two long experiments lost their live process with exit143 before final capture; raw completed RPC results remained. Shorter replay and durable unique snapshot/contexts checkpoints completed the relevant work. No evidence establishes a toolkit bug or hardware compatibility issue.

Ready redirect investigations: R01-L07 C53A table domains/targets (start bank6 `$804D` state table and `$8C65` event table), R01-L08 grouped call-preservation/inline contracts, R01-L09 mixed audio/animation/room data gaps, R01-L10 ordinary room Go warp route, and R01-L06 final hit/death/ending contract. Reuse exact unknown complement `round01-unknown.json` and historical artifacts rather than scanning all ROM or replaying early gameplay again. This is a nonterminal phase handoff; no claim that every structural inference or method is exhausted.

Final accounting: **75.83%**, **99399 / 131088 bytes classified**, **31689 unknown**. 664 evidence-bearing regions. Accepted captured ROM execution: 7153 unique physical instruction starts / 14071 instruction bytes; 5453 starts occur in natural-only scenario files, and artificial observations overlap this set. Physical per-bank code/data/unknown values are in `round01-counts.json` and progress.md. Trace detail drops were intentional bounded retention; aggregate summaries reported no aggregate drops. All classification, execution, natural reachability and editorial measures remain separate.

Validation: internal map and portable current map saved and validated; `maps/round01-final.json` generated into `generated/round01-final` and rebuilt byte-identically (`round01-final-verification.json`). SHA-256 matches unchanged input. Baseline and intermediate pass-001 preserved. Full current-source commentary is next; final all-byte/editorial completion is not claimed. Toolkit: **no toolkit issues found**, see `toolkit-issues.md`.

## Round1 redirect — coherent dispatch/consumer/helper batch
Inputmaps/round01-final.json, analysis/state.json andmaps/current.json SHA256da3bf368d70f606c9dea30785994e54ffa312648896390631abb763a22a31cca unchanged. Current-source readability gate met beforethisphase; sourcehash760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32 unchanged.
Attempt analysis/redirect/r01-dispatch-contracts/ investigated all identified actionable dispatcher/helper andindependentdata opportunities, plusroomGo andending progression. Proposalunion31688bytes:12809Staticcode,18560Data/Text,319inline/table bytes. Acceptedclassification remains99399/131088,31689unknown. Proposalzerooverlap, exactremainingunknowncomplement/neighbor dispositions inunknown-ledger.json; detailedper8KiB counts inproposal-counts.json. No map/state/source mutation.
Finiteconsumer domains/independentprefixendpoints resolve sixremovalwords (notmask-derivedeight), elevenarea handlers, fiveroomcommands, seveneventpointerprefix (recordselectors0/2/3), sixitemprefixincludingreservednullslot0 (realrecords1..5), two16entryaudio nibbletables,16animationentries andtenarea rewardpaths. Allsupported handlers/continuations inspected ascoherentbatch. ExplicitRAMwrite/precondition, savedbank andconstant-selection contracts plusno-nestedC584callee closure retain physicalcontexts. NMIusesstackedbank/directaudio. Fullformats notrequired forpattern-backedgenericData; completeconsumer inspection led toRLEnametable, attribute-template, OAM/text/property/descriptor roles where supported.
Residualhelper review applies evidencepolicywithoutcaller prerequisite: statusclassifierEB38..EB47 iscompleteBMI/BEQ/BPL→0/1/2, correcting apparent pointerprefix; compactPPUmask+shadow/header-parser/framewait helpers haveclosed meaningfulcontracts. Exactoffsets anduncertainties incontracts.md/proposals.json, R01-L11. OnlyDAF1physical121601byte60 excluded: isolatedRTS/literal competinginterpretations, nopointer/caller/graphbranch andadjacentclosedroutines donotdecide role. No speculative lastbyte claim orterminalexhaustion assessment.
OrdinaryOpen/Go commands afterartificialroom4 setup changedwindow63→E3and initializedwarp3; naturalcorridorroute remainsunverified. Supportedcompletionflag075D+palette gate reachedinterlude/credits, finalnormalwriterafter955Cclear renderedTheend andacceptedidle9229/922C/922Ffetches. Naturallethal hit remainsunobserved; priorfailedcombat andwrong0Eslide-distancepatch retainedwithspecificfailure scopes. Currentresults/scenarios saved, productiveexperimentalfrontier closed. Next: independentdisassembly review ofcombinedpacket, fullcurrent-sourcecommentary thenredirect; finaleditorialaudit remainspending. No toolkitissuesfound.


## Round 2 — independent disassembly complete, ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

This rounds to100.00% while one byte remains Unknown; whole-ROM classification and final editorial completion are not achieved. Accepted31688 new Static bytes (12809 Code,17993 Data,886 Text), in277 new annotations. All664 old annotations are preserved exactly; cumulative33084 Code,74701 Data,22416 Image,886 Text. Read analysis/disassembly-round02/review.md for the independent structural/competing-interpretation assessment, exact fresh6057-context/6016-instruction checks and inline/dispatch/preservation contracts. No new Observed or natural-reachability claims.

| Physical bank | Classified | Unknown |
| --- | ---: | ---: |
| Header | 16 | 0 |
| PRG8K-00 | 8192 | 0 |
| PRG8K-01 | 8192 | 0 |
| PRG8K-02 | 8192 | 0 |
| PRG8K-03 | 8192 | 0 |
| PRG8K-04 | 8192 | 0 |
| PRG8K-05 | 8192 | 0 |
| PRG8K-06 | 8192 | 0 |
| PRG8K-07 | 8192 | 0 |
| PRG8K-08 | 8192 | 0 |
| PRG8K-09 | 8192 | 0 |
| PRG8K-10 | 8192 | 0 |
| PRG8K-11 | 8192 | 0 |
| PRG8K-12 | 8192 | 0 |
| PRG8K-13 | 8192 | 0 |
| PRG8K-14 | 8191 | 1 |
| PRG8K-15 | 8192 | 0 |

R01-L06/L07/L08/L09/L10/L11 verified within their structural/mechanism scope; prior attempt histories remain. Artificial ending and room Open/Go evidence were reused without replay. Natural lethal combat/corridor travel remain unverified, separate from accepted structure. R02-L01 retains physical[121601,121602), fixedDAF1 byte60: isolatedRTS stub versus literal60 is materially ambiguous; no caller/pointer/branch or composed contract discriminates. Rejecting that isolated classification does not reject adjacent supported code.

map.annotate→map.validate→map.save/export completed; maps/current.json, analysis/state.json and maps/round02-final.json SHA25678dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428. Fresh generated/round02-final rebuild verifies ok=true,byte_identical=true; analysis/round02-final-verification.json. ROM unchanged. Prior commentary/source/game.asm remains SHA256760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32 and all prior commentary/history retained. New classified-source commentary is pending and must carry prior work forward; final editorial audit remains pending.

Compact handoff analysis/disassembly-round02-handoff.md; round/phase/frontier analysis/disassembly-round02/phase.json. This is a productive-batch phase handoff, not terminal exhaustion. No toolkit issues found; analysis/toolkit-issues.md. No toolkit changes, downloads, archive/publication or deletion. All evidence/source/assets remain local;28GiB free.

## Round02 redirect — DAF1 combined role review

Current-source readability complete before pass. Attempt analysis/redirect/r02-daf1-role-review reexamined primary bytes/contracts rather than inheriting rejection. Preceding DAF0 independently returns after velocity write; DAF2 independently prepares geometry and tail-calls comparison. DAF1 remains isolated60 with no contextual multi-instruction contract or non-code pattern. Combined boundary, stack and encoded-reference facts distinguish neither independent RTS stub nor inert literal. Narrow negative scope, competing models, source opportunity triage and terminal-incomplete reasoning: rejection-review.md in that directory. R02-L01 updated, no ready lead or proposal;131087classified/1unknown physical[121601,121602), fixedDAF1. No productive experiment interrupted. Coordinator inspection required; final editorial acceptance pending. Compact handoff analysis/redirect-round02-handoff.md. No toolkit issues found or mutations to map/source/state.


## Explicit user-authorized one-byte manual fallback

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Verified complement [121601,121602), CPU $DAF1=$60, classified generic Data with Manual provenance solely under explicit user batch exception; prior RTS/literal ambiguity remains unresolved. No new structural proof or reachability claim. All 941 prior annotations preserved. See disassembly-fallback-handoff.md and disassembly-fallback/counts.json for per-bank counts, RPC evidence and byte-identical fresh checkpoint disassembly-manual-fallback-20261205-complete. No toolkit issues found.
