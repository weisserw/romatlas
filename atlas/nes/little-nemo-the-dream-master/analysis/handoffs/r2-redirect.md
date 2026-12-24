# Round 2 redirect handoff

## Result
- No classification error was found. No byte changes kind and there is no ready lead.
- 49 of the 51 code regions that had never run have now been seen running. The other two are the start code of object types that no stage contains.
- Comment check: of 93 sampled comments, 1 was wrong and 1 imprecise. Following up the wrong one exposed a small systematic error in how enemy intervals are described. Seven comments need new text, listed below.
- The unused sounds can now be described. The names of characters B-F and the origin of the kana tiles stay open.

## Checkpoint
Input and output are the same; map, state, source, commentary and ROM were not edited.
- maps/pass-003.json = analysis/state.json: sha256 63ef7c860d64e64c32ecf7e8d1786295d8072e3659328a34aea84a52114dc785
- commentary/source/game.asm: sha256 318347fd23c19d0836f74affaa0f83265c33c238b1056b806e9e28b1b1d6f318
- input/game.nes: sha256 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3
- Unknown bytes: 0. Bytes proposed for a kind change: 0.

Scripts and logs are in analysis/redirect/r2/. "Edited" means RAM was changed: the player moved, a value set, or an object slot filled by hand.

## 1. Code that had never run
Most of these regions were missed because round 1 traced only some of the frames. This time the frames around the event were all traced (t1.py, t3.py, t4.py, t6.py, t7.py).

| Trigger | Regions first seen | State |
|---|---|---|
| Power-on, no input: captions, bedroom, city flight | 446, 595, 596, 599, 753, 754 | natural |
| Start pressed on the title, then the stage begins | 345, 462, 463, 605, 611, 618, 788, 789, 791 | natural, from the title snapshot |
| Pause, then falling out of the view | 445, 660 | pause natural, fall edited |
| Beam charged and fired, animal left with Select | 321, 337, 707, 708 | edited: sceptre and form set |
| Toy train from screen 10 to 30 | 16, 17, 31, 744, 745 | edited |
| Split mode 3 in stage 8, area 1 | 746, 747, 758 | edited: the split mode was poked, so the ceiling is not drawn as in play |
| Penguin boss killed; stage 8 area exit | 638; 613 | edited |
| First briefing scene after stage 6 | 592 | edited |
| Fireball, eyeball, balloon bomb, penguin chick | 101, 279, 302, 135 | edited warp, the enemy fired by itself |
| Puffer spines | 225 | edited: the fish was placed by hand |
| Crab, lizard, egg, eyeball and rabbit on slopes | 68, 69, 260, 261, 282, 283, 376, 711 | edited: placed on slopes |
| Mole digging down | 664 | edited |
| Candy in a slanted ceiling | 643, 644 | edited: placed by hand |
| Sound command $F7 | 447 | edited: poked into the queue; no code sends it |

- **Still not seen:** 142 (PlatformSinking_Spawn) and 143 (PlatformSpare_Spawn), 14 bytes. The spawn table points to both (types $4E and $4F, bank 3) and each ends in a jump to Platform_Create. No stage list or code gives these types.
- **Opcodes:** 15,186 of 18,938 seen (13,046 before). None lies outside the code regions. 220 of 384 code regions are fully seen. The other 3,752 opcodes are unseen branches; 1,065 of them are in bank 14, mostly cutscenes that were only sampled (coverage.txt).

## 2. Comment check
**Method.** Two random samples from the 1,143 code comments of nine words or more: 39 (three per code bank) and 54 (weighted by bank, only comments with numbers or limits). Each was compared with the instructions around it. Then two wider screens:
- All 1,038 numbers in code comments were compared by script with the constants of the same region. 58 did not match; most of these were settled from their text or nearby code, and none was found wrong.
- All comments that state an interval ("every N frames") were read against the code.

| Set | Checked | Wrong | Imprecise |
|---|---|---|---|
| Random samples | 93 | 1 (1.1%) | 1 (1.1%) |
| Interval comments, outside the sample | about 17 | 3 | 1 |
| Comments of the 51 regions above | all | 1 | 0 |

**The systematic part.** Where an enemy stops to act, the comment gives the timer value and leaves out the pause. All such comments were checked; the list below is complete for this pattern. The screens do not prove the remaining comments correct.

**Measured in the game (edited warps):** rabbit 80 frames between eggs (4 of 4), vulture 56 (3 of 4, once 57), eye dropper 93 (2 of 2), puffer fish 160 (1 of 1). Logs: t2.log, t6.log.

### Corrections
| Line in game.asm | Old | New |
|---|---|---|
| 14482 EggRabbit_Update | "Send an egg to the left every 64 frames while the player is far away; when he comes within 64 pixels, leave the cart and run at him." | "Send an egg to the left every 80 frames (64 of waiting, 16 for the push) while the player is far away; when he comes within 64 pixels, leave the cart and run at him." |
| 15424 EyeDropper_Update | "Fly left and drop an eyeball every 48 frames." | "Fly left and drop an eyeball every 93 frames: 48 of flight, then 45 standing still." |
| 13744 Vulture_Update | "Fly left at one pixel per frame; every 48 frames stop briefly and drop an egg." | "Fly left at one pixel per frame. After every 48 frames of flight drop an egg and stop for 8 frames." |
| 13224 PufferFish_Update | "Follow the player slowly; every 128 frames stop, puff up and shoot eight spines." | "Follow the player slowly. After every 128 frames of swimming stop for 32, puff up and shoot eight spines." |
| 40276 Split_NewYorkTiles | "95 more lines until line 160." | "96 more lines until line 160." A latch value N gives N + 1 lines, as in Split_TrainScenery. |
| 7023 WaterBeast_Update (imprecise) | "every 180 frames leap out with an open mouth." | "after every 180 frames of swimming leap out with an open mouth." The timer stops during the leap. |
| 11052 Flame_Init (imprecise) | "The flame starts 4 pixels inside its block." | "The home position is 4 pixels inside the object's cell for up and left, and 4 pixels before the cell for down and right." |

## 3. Unused sounds
Their data was decoded with a model of the driver (snd.py, snd.txt) and played through the sound queue on the title screen (t2.log, t5.log). Playback agrees with the decoding for square 1 of the song and for the length of all three effects.

| Sound | Content | Proposed comment (old text: "No code queues sound $xx.") |
|---|---|---|
| $0B | Looping tune: 64 beats of 16 frames, about 17 seconds. Two squares and triangle, no noise. The bass moves mainly between G, A and D. It is the shortest of the looping songs. | "No code queues sound $0B: a looping tune of 1024 frames for two squares and triangle." |
| $13 | 18 frames, square 2 and noise, both rising a little. It lies between the hurt sound and the frog jump. | "No code queues sound $13: a short rising chirp with noise, 18 frames." |
| $1D | 51 frames, square 2 falling from a very high note, noise falling with it | "No code queues sound $1D: a long falling whistle with noise, 51 frames." |
| $1E | 53 frames, square 2 falling slowly by about half an octave over steady noise | "No code queues sound $1E: a slowly falling tone over steady noise, 53 frames." |

What they were made for is still unknown. In uncertainties.md, add these descriptions to the sound entry.

## 4. Names and kana
- **Characters B-F:** neither source names them. The US manual shows only the animals and some enemies. Hardcore Gaming 101 says Flip is the only stage character who gets a name.
- The Flower Garden message mentions a friend, Oompi, who lives under the water. Character D stands in Night Sea, so he may be Oompi, but nothing confirms it. Keep the letters.
- **Kana tiles:** no new method. The check needs the Japanese version, which must not be downloaded.
- Sources: [US manual](https://archive.org/download/NESManuals/Little%20Nemo%20-%20The%20Dream%20Master%20%28USA%29_text.pdf), [Hardcore Gaming 101](https://www.hardcoregaming101.net/little-nemo-dream-master/)

## Ready leads
None. The new traces could be added to the evidence text of the map records, but that changes no byte or boundary and does not justify a new map.

## Deferred
- Running types $4E and $4F: they would have to be forced, and their code is one constant and a jump.
- Unseen branches in regions that did run: no doubt about their role or bounds depends on them.
- A natural run of the edited cases: long scripted play that would not change a classification or a comment.

## Recommendation
Apply the seven corrections and the four sound descriptions as a text-only commentary edit on the current map, then run the final editorial audit. No further disassembly or redirect round is needed.
