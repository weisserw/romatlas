
### Pass 002 • structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Independent decode and comparison](r2/review.log) in MMC3 [4,5,14,15] plus [redirect conflicts and references](redirect/r01-tails/review.md) support both [leads](leads.json). JSR $CDFD leaves the return to $CDB6 across indirect dispatch. An RTS here requires no additional register setup. The jumps to $8016 bypass both bytes. Neither has known entry. Their exact positions between independently bounded blocks, longer matched handler structures and 42 analogous branch-targeted exits favor redundant code over isolated literals. No reader or alignment pattern supports data. An indirect reader remains theoretically possible.

- Verified R1-D2FE at physical $1D30E in PRG 14, Static RTS (.83). Unlike $D453, no conditional exit here. $D43C demonstrates that the jump alone predicts no particular suffix. Stronger evidence spans both sides of the gap. Like $D975, this follows aim, face, state and animation setup. The separately dispatched next state $2A consumes the timer. Its first 21 bytes agree with $D976 through JMP $8DF7 except the displacement to the local return.
- Verified R1-E3BB at physical $1E3CB in PRG 15, Static RTS (.89). $E39F matches $E2F6 through its conditional return across 29 bytes with four changed immediates and a branch displacement. The branch now goes to $E3D3. $E34A and $E380 establish the next block at $E3BC. Revisit either only on conflicting structural evidence.

[Validation and export](r2/validation.log), [state](state.json), [current map](../maps/current.json), [pass-002](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Map SHA256 e0f4df40f5d1f49abb452f2618019727e09b71e9f99116adc4fc84f8eb66b82c. All prior regions preserved. Interval union covers full input, 762/762 regions with evidence, 35 labels. Code 25,332 and data including header and Image 236,828. Each listed bank has 8,192 classified and 0 unknown. Header has 16 data, 0 code and 0 unknown.

|Bank|Code|Data|
|---|---:|---:|
|PRG 0–3, 6, 8–10, 12–13 and CHR 0–15 each|0|8192|
|PRG 4|7669|523|
|PRG 5|2989|5203|
|PRG 7|4170|4022|
|PRG 11|1737|6455|
|PRG 14|7340|852|
|PRG 15|1427|6765|

Reused [scenarios](scenarios.json) through boss and ending entry with RAM shortcuts. No new execution. Forcing entry cannot resolve these bypassed returns. 4,843 instruction starts, 10,317 traced bytes, 10,315 mapped Observed. [NES-01](toolkit-issues.md) remains one confirmed documentation mismatch with buttons workaround, no blocker or new findings. 22 GiB free, scratch 284 KiB. Commentary unchanged. Migrate the two raw singleton intervals and refresh full review before editorial completion.
