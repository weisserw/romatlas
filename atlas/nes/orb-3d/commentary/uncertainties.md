# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* D1-RTS remains open at physical [19934,19935) in bank 2. In source/game.asm, ClearWord loops unconditionally after DeleteLetter, whose own RTS already returns to the loop. Its empty case branches to Stage19EndContact past WordComplete. Neither path consumes the isolated byte. Compare compiler-like trailing returns in the neighboring letter setup and the fixed queue and transfer loops, then check whether any independent call or conditional path reaches the byte.
* The PPU stride helpers StepAcross and StepDown and the music gate ResumeMusic have clear local effects but no confirmed callers. Most chamber names describe the grid operations. The exact on-screen identity of every kind, the purpose of all scratch values when reused by a different scene, and every sound stream boundary remain open.
* Confirmed panel sizes against PaintContents, the word rows against the letter comparison, and the two song bases against StartSong and the relative offsets in the song headers. Retained mixed lookup payloads and CHR as local image slices. Pattern identity depends on the selected CHR pair. Uniform runs have no established alignment purpose.

## Editorial acceptance after redirect

The [rejection review](../analysis/redirect/r1/review.md) resolved the comparison test proposed above. All eight controls have independent incoming branches to their returns. The setup return also appeared in the stage 19 trace. The singleton has neither a comparable branch nor an established data consumer. ClearWord uses the existing shared exit. The unexplained byte remains separate pending independent evidence.

## Round 2 · pass-002

The Manual Data designation records the user’s exception for [19934,19935). The byte remains unlabeled at game.asm line 7152. Its purpose and reachability remain unknown. The prior comparison and consumer checks still apply.
