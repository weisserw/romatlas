## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The total includes 524,303 evidence-backed bytes and one user-authorized exception. The saved state and current map matched pass-002. A full physical interval check confirmed the exact unknown list `[[90232,1]]`, below the ten-byte cap. The batch authorization applies only to [90232,90233) = [0x16078,0x16079), PRG 11, CPU $A068 with banks [10,11,30,31]. map.annotate added unlabeled generic Data region 1954 with Manual provenance, zero structural confidence and meaning unknown. All 1,949 prior regions remain identical.

[Prior review](../redirect/r02/findings.md) found that $A067 returns and $A069 begins dispatch. The intervening $60 could be an independent return or residual data. No structural proof or new reachability evidence resolves that ambiguity. No gameplay, new research, redirect or lead changes.

Header 16/16, PRG 0–31 and CHR 0–31 each 8192/8192 with zero gaps. PRG 11 includes the manual byte. Code 92,115 (78,153 Static and 13,962 Observed), Data 169,520 (169,519 Static and one Manual), Text 525 and Image 262,144.

map.load and map.validate passed before editing. map.validate passed again before map.save and map.export. [State](../state.json), [current export](../../maps/current.json) and [checkpoint](../../maps/pass-003.json) share SHA-256 `7c71562a3248640013754525e03fb077e2a089ac8b84278e69485c895724e5d7`. [Checkpoint validation and byte-identical rebuild](../pass-003-verification.json) passed with unchanged input. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Carry the explicit uncertainty into commentary.
