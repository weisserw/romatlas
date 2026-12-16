# Round 2 - disassembly handoff

- Scope: one disassembly pass resuming analysis/state.json (pass-001 content). Independently
  verified every r01-redirect-a proposal (analysis/redirect/r01-redirect-a/proposals.json) and the
  two corrections against ROM bytes and the pass-001 map, then annotated via map.annotate
  (serve JSON-RPC). No gameplay replay (no unknown bytes depended on it). Toolkit, ROM untouched.
- Checkpoint: `pass-002` (maps/pass-002.json, generated/pass-002); maps/current.json == state.json.
- Verification: analysis/pass-002-verification.json - ok=true, byte_identical=true
  (map_sha256 3adc5623...c623). map.validate ok.
- Result: ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  Code 44,882 (Observed 17,495, Static 27,387), Data 86,126, Padding 80, CHR Image 131,072.
- Verification log/tools: analysis/evidence/round-02/verify-log.txt, analysis/evidence/round-02/tools/.

## Verification method (per lead)

Code: linear decode from the entry in the stated bank context; official opcodes only, branch/JMP
targets land on instruction starts (in-run or classified code), run ends at RTS/JMP or joins an
existing instruction start; caller/bank-select checked. Data: no branch/JMP/JSR target or observed
fetch inside, neighbour kinds, longest plausible instruction chain inspected (long chains were
uniform $81/$FD/$DD/$F0 fills or monotonic hi-byte tables), consumers located (indexed abs operands).

## Lead outcomes (analysis/leads.json, round-2 attempts)

- L-011 verified: 6 fixed-bank continuations ($D86C,$D8F2,$D972,$D9DE,$CAD4,$C267) -> Static code.
- L-012 verified: $9280 EndingScene, $9A00 StageClearSceneSetup, $9B00 StageClearBonusTally,
  $A900 EndingSceneSetup (bank 4/5 ctx [4,5,14,15]) Static code; 3 palettes data; 5 x16 B fills Padding.
- L-004 verified + corrected: proposal start $9808 was mid-instruction; real entry $9800.
  Code 0x11810-0x119f8 ($9800-$99E8, ctx [8,9,14,15]); data region 713 trimmed to end 0x1180f;
  8 B data 0x119f9-0x11a00. $988B sub-piece kept in the code run (no caller).
- L-005 verified: handlers $821E-$8251, $8515 code; inline tables $8329/$84A7/$86C7 data.
- L-013, L-014, L-016, L-017 verified (data). L-015 verified (spawn arrays high; record-run
  $8B27-$8B5A/$8B6B-$8BA0 medium 0.75).
- L-018 verified (medium, 0.7): all 9 unreferenced routines accepted as Static code; reachability unknown.
- L-020 verified: region 177 0x124fe-0x1250f Observed code -> Static data (runaway fetch through
  sprite-offset records $A4DB/$A4F1).
- Beyond proposals: $F68F-$F694 (0x1f69f-0x1f6a4, 6 B) classified Static code, confidence 0.5,
  label DeadFragment_F68F (STA $11 consumed by SBC $11 at BCC target $F679; CMP #$10 mirrors $F665;
  falls into shared exit $F695). Weakest claim of this pass - commentary/redirect may challenge.
- L-001/L-019 (bosses, ending completion): not attempted; Observed-evidence value only.

## Unresolved questions

- $F68F fragment: code (dead) vs data - accepted on data-flow consistency, no caller.
- Natural reachability of L-018 routines and $988B/$808B helpers (no callers found).
- Ending scene $9280 object-wait loop: what advances it (credits not reached in redirect E2b).
- Q2 sound SndReadByte $8000/$8001 writes (semantic only).

## Deferred work

- Commentary for all newly classified ranges (below): labels exist only for main routines/palettes/
  sound tables; in-body comments, branch labels and data format notes needed.
- Gameplay: boss fights (L-019 section warp $5B/$9C/$66), ending/credits completion (untraced
  stepping ~3000 frames then trace), natural game over. Adds Observed/reachability evidence only.

## Newly classified / changed ranges (physical, inclusive)

| physical | len | kind | lead | label | CPU (8K bank) |
|---|---|---|---|---|---|
| 0x00103-0x0012c | 42 | Data | L-014 |  | $80F3-$811C (b0) |
| 0x0024a-0x00278 | 47 | Data | L-014 |  | $823A-$8268 (b0) |
| 0x00d24-0x00da3 | 128 | Data | L-014 |  | $8D14-$8D93 (b0) |
| 0x01aad-0x01b07 | 91 | Data | L-014 |  | $9A9D-$9AF7 (b0) |
| 0x01cd3-0x0200f | 829 | Data | L-014 |  | $9CC3-$9FFF (b0) |
| 0x02600-0x02629 | 42 | Data | L-014 |  | $A5F0-$A619 (b1) |
| 0x02680-0x026b0 | 49 | Data | L-014 |  | $A670-$A6A0 (b1) |
| 0x042b8-0x0480f | 1368 | Data | L-014 |  | $82A8-$87FF (b2) |
| 0x05430-0x0544f | 32 | Data | L-016 |  | $9420-$943F (b2) |
| 0x054e6-0x054f1 | 12 | Data | L-016 |  | $94D6-$94E1 (b2) |
| 0x05a2f-0x05a4e | 32 | Data | L-016 |  | $9A1F-$9A3E (b2) |
| 0x05cbc-0x05cfb | 64 | Data | L-016 |  | $9CAC-$9CEB (b2) |
| 0x06062-0x06069 | 8 | Data | L-016 |  | $A052-$A059 (b3) |
| 0x0610a-0x06111 | 8 | Data | L-016 |  | $A0FA-$A101 (b3) |
| 0x064b4-0x064c2 | 15 | Data | L-016 |  | $A4A4-$A4B2 (b3) |
| 0x0684f-0x06855 | 7 | Data | L-016 |  | $A83F-$A845 (b3) |
| 0x06c2c-0x06c2f | 4 | Data | L-016 |  | $AC1C-$AC1F (b3) |
| 0x06d2f-0x06d32 | 4 | Code | L-018 |  | $AD1F-$AD22 (b3) |
| 0x0730e-0x07324 | 23 | Data | L-016 |  | $B2FE-$B314 (b3) |
| 0x077f2-0x07824 | 51 | Data | L-014 |  | $B7E2-$B814 (b3) |
| 0x07848-0x0787a | 51 | Data | L-014 |  | $B838-$B86A (b3) |
| 0x07f04-0x07f39 | 54 | Data | L-014 |  | $BEF4-$BF29 (b3) |
| 0x08124-0x08169 | 70 | Data | L-013 |  | $8114-$8159 (b4) |
| 0x0876a-0x08797 | 46 | Data | L-013 |  | $875A-$8787 (b4) |
| 0x089bf-0x08a0b | 77 | Data | L-013 |  | $89AF-$89FB (b4) |
| 0x09280-0x0928f | 16 | Padding | L-012 |  | $9270-$927F (b4) |
| 0x09290-0x093c7 | 312 | Code | L-012 | EndingScene | $9280-$93B7 (b4) |
| 0x093c8-0x093d7 | 16 | Data | L-012 | EndingScenePalette | $93B8-$93C7 (b4) |
| 0x09a00-0x09a0f | 16 | Padding | L-012 |  | $99F0-$99FF (b4) |
| 0x09a10-0x09aab | 156 | Code | L-012 | StageClearSceneSetup | $9A00-$9A9B (b4) |
| 0x09aac-0x09abb | 16 | Data | L-012 | StageClearScenePalette | $9A9C-$9AAB (b4) |
| 0x09b00-0x09b0f | 16 | Padding | L-012 |  | $9AF0-$9AFF (b4) |
| 0x09b10-0x09d93 | 644 | Code | L-012 | StageClearBonusTally | $9B00-$9D83 (b4) |
| 0x09d94-0x09da3 | 16 | Padding | L-012 |  | $9D84-$9D93 (b4) |
| 0x0a900-0x0a90f | 16 | Padding | L-012 |  | $A8F0-$A8FF (b5) |
| 0x0a910-0x0a95b | 76 | Code | L-012 | EndingSceneSetup | $A900-$A94B (b5) |
| 0x0a95c-0x0a96b | 16 | Data | L-012 | EndingSetupPalette | $A94C-$A95B (b5) |
| 0x0bef0-0x0bf1e | 47 | Data | L-014 |  | $BEE0-$BF0E (b5) |
| 0x0c22e-0x0c261 | 52 | Code | L-005 | SndCmdHandlers3to7 | $821E-$8251 (b6) |
| 0x0c339-0x0c342 | 10 | Data | L-005 | SndInlineTbl_8329 | $8329-$8332 (b6) |
| 0x0c4b7-0x0c4e8 | 50 | Data | L-005 | SndInlineTbl_84A7 | $84A7-$84D8 (b6) |
| 0x0c525-0x0c52a | 6 | Code | L-005 |  | $8515-$851A (b6) |
| 0x0c6d7-0x0c6e0 | 10 | Data | L-005 | SndInlineTbl_86C7 | $86C7-$86D0 (b6) |
| 0x0e515-0x0e548 | 52 | Data | L-017 |  | $A505-$A538 (b7) |
| 0x10382-0x103ba | 57 | Data | L-015 |  | $8372-$83AA (b8) |
| 0x104a8-0x1050a | 99 | Data | L-015 |  | $8498-$84FA (b8) |
| 0x1065a-0x10784 | 299 | Data | L-015 |  | $864A-$8774 (b8) |
| 0x107b6-0x10824 | 111 | Data | L-015 |  | $87A6-$8814 (b8) |
| 0x1092a-0x10955 | 44 | Data | L-015 |  | $891A-$8945 (b8) |
| 0x109cb-0x10a19 | 79 | Data | L-015 |  | $89BB-$8A09 (b8) |
| 0x10b37-0x10b6a | 52 | Data | L-015 |  | $8B27-$8B5A (b8) |
| 0x10b7b-0x10bb0 | 54 | Data | L-015 |  | $8B6B-$8BA0 (b8) |
| 0x11810-0x119f8 | 489 | Code | L-004 | AltObjectSpriteDrawer | $9800-$99E8 (b8) |
| 0x119f9-0x11a00 | 8 | Data | L-004 |  | $99E9-$99F0 (b8) |
| 0x12431-0x12466 | 54 | Data | L-017 |  | $A421-$A456 (b9) |
| 0x12cf4-0x12d41 | 78 | Data | L-017 |  | $ACE4-$AD31 (b9) |
| 0x12fe1-0x13027 | 71 | Data | L-017 |  | $AFD1-$B017 (b9) |
| 0x13aac-0x13ad5 | 42 | Data | L-017 |  | $BA9C-$BAC5 (b9) |
| 0x13ee1-0x13f21 | 65 | Data | L-014 |  | $BED1-$BF11 (b9) |
| 0x1409b-0x140a5 | 11 | Code | L-018 |  | $808B-$8095 (b10) |
| 0x15c9e-0x15ce9 | 76 | Data | L-017 |  | $9C8E-$9CD9 (b10) |
| 0x1608b-0x160b7 | 45 | Data | L-017 |  | $A07B-$A0A7 (b11) |
| 0x162ac-0x162d6 | 43 | Data | L-017 |  | $A29C-$A2C6 (b11) |
| 0x16545-0x165eb | 167 | Data | L-017 |  | $A535-$A5DB (b11) |
| 0x16b2f-0x16b9f | 113 | Data | L-017 |  | $AB1F-$AB8F (b11) |
| 0x16bcc-0x16bfd | 50 | Data | L-017 |  | $ABBC-$ABED (b11) |
| 0x16f97-0x16fec | 86 | Data | L-017 |  | $AF87-$AFDC (b11) |
| 0x1728e-0x1735b | 206 | Data | L-017 |  | $B27E-$B34B (b11) |
| 0x1774f-0x177f1 | 163 | Data | L-017 |  | $B73F-$B7E1 (b11) |
| 0x178ac-0x178dc | 49 | Data | L-017 |  | $B89C-$B8CC (b11) |
| 0x179a5-0x179d4 | 48 | Data | L-017 |  | $B995-$B9C4 (b11) |
| 0x17b86-0x17bb3 | 46 | Data | L-014 |  | $BB76-$BBA3 (b11) |
| 0x1842a-0x1842b | 2 | Data | L-016 |  | $841A-$841B (b12) |
| 0x186ac-0x186b1 | 6 | Data | L-016 |  | $869C-$86A1 (b12) |
| 0x18b8d-0x18b8f | 3 | Data | L-016 |  | $8B7D-$8B7F (b12) |
| 0x18d47-0x18d4e | 8 | Data | L-016 |  | $8D37-$8D3E (b12) |
| 0x192f4-0x192f5 | 2 | Data | L-016 |  | $92E4-$92E5 (b12) |
| 0x19430-0x19433 | 4 | Data | L-016 |  | $9420-$9423 (b12) |
| 0x19517-0x1951a | 4 | Data | L-016 |  | $9507-$950A (b12) |
| 0x1adf6-0x1ae01 | 12 | Data | L-016 |  | $ADE6-$ADF1 (b13) |
| 0x1b308-0x1b30b | 4 | Data | L-016 |  | $B2F8-$B2FB (b13) |
| 0x1be2e-0x1be5c | 47 | Data | L-014 |  | $BE1E-$BE4C (b13) |
| 0x1c14a-0x1c15d | 20 | Code | L-018 | PpuCtrlNmiOffOn | $C13A-$C14D (b14) |
| 0x1c216-0x1c22d | 24 | Code | L-018 | FillRamPages | $C206-$C21D (b14) |
| 0x1c277-0x1c279 | 3 | Code | L-011 |  | $C267-$C269 (b14) |
| 0x1c27a-0x1c27f | 6 | Code | L-018 |  | $C26A-$C26F (b14) |
| 0x1c2d0-0x1c2ed | 30 | Code | L-018 | JsrInlineJumpDispatch | $C2C0-$C2DD (b14) |
| 0x1cae4-0x1cae7 | 4 | Code | L-011 |  | $CAD4-$CAD7 (b14) |
| 0x1d599-0x1d59f | 7 | Data | L-016 |  | $D589-$D58F (b14) |
| 0x1d87c-0x1d8e0 | 101 | Code | L-011 | FinalStageEndingCont | $D86C-$D8D0 (b14) |
| 0x1d902-0x1d96c | 107 | Code | L-011 | StageClearSceneCont | $D8F2-$D95C (b14) |
| 0x1d982-0x1d9a3 | 34 | Code | L-011 | ReturnToStageSelectCont | $D972-$D993 (b14) |
| 0x1d9ee-0x1da13 | 38 | Code | L-011 | DoorTransitionTextCont | $D9DE-$DA03 (b14) |
| 0x1dd44-0x1dd45 | 2 | Data | L-016 |  | $DD34-$DD35 (b14) |
| 0x1f2d3-0x1f2e6 | 20 | Code | L-018 |  | $F2C3-$F2D6 (b15) |
| 0x1f69f-0x1f6a4 | 6 | Code | L-018/$F68F | DeadFragment_F68F | $F68F-$F694 (b15) |
| 0x1f8a3-0x1f8a9 | 7 | Data | L-016 |  | $F893-$F899 (b15) |
| 0x1f8c5-0x1f91b | 87 | Code | L-018 | BankSaveWrappers_F8B5 | $F8B5-$F90B (b15) |
| 0x1fef7-0x1ff08 | 18 | Code | L-018 |  | $FEE7-$FEF8 (b15) |
| 0x124fe-0x1250f | 18 | Code->Data | L-020 | (region 177) | $A4EE-$A4FF (b9) |
| 0x111bf-0x1180f | 1617 | Data (trimmed) | L-004 | (region 713) | $91AF-$97FF (b8) |

## Toolkit

analysis/toolkit-issues.md unchanged (TK-001..TK-004); no new toolkit issues found this pass.
Serve process stopped; scratch (/tmp/r2) removed.
