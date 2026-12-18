# Round 4 · disassembly handoff · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes the user's explicit round 4 exception. The evidence-backed subtotal remains 131,084 bytes (32,721 code and 98,363 non-code). Four additional bytes are Manual generic Data of unknown meaning, bringing non-code in the map to 98,367. Their code-versus-data status remains unresolved. No new gameplay, research, entry or execution claim. Observed code remains 3,694 bytes (2,968 natural and 726 additional artificial).

Before editing, the internal state and current export matched [pass-003](../maps/pass-003.json) exactly. Subtracting its classified physical spans from the whole file, including the header, yielded exactly the authorized offset/length list `[[4818,2],[23888,1],[120192,1]]`, four bytes within the ten-byte limit. The user explicitly authorized overriding normal structural proof only here. [Previous review](redirect/r3-boundaries/review.md) and [decodes](redirect/r3-boundaries/results.txt) still apply.

| New ID | Inclusive file offsets | CPU and effective 8 KiB slots | Prior ambiguity |
|---|---|---|---|
| 700 | $012D2–$012D3 (4818–4819) | $92C2–$92C3 [0,1,14,15] | Patrol copies fix the endpoints. A redundant branch remains possible without a matching flag path or confirmed data field. |
| 701 | $05D50 (23888) | $9D40 [2,3,14,15] | Returning the mask would reverse the callers' test and skip the ownership update. A retained return and isolated data remain possible. |
| 702 | $1D580 (120192) | $D570 [?, ?,14,15] | Decimal output is complete and equipment phase zero bypasses dispatch. Neither an unrelated return nor a scalar is established. |

Used map.load, map.annotate (unlabeled Data, Manual, confidence 0, no execution views), map.validate, map.save and map.export. All 699 inherited regions compare unchanged. The 702 regions cover every file byte exactly once. Header 16/16 and each physical 8 KiB PRG bank 0–15 classified 8192/8192, zero unknown throughout. Banks 0, 2 and 14 include 2, 1 and 1 Manual bytes respectively. All [leads](leads.json) retain verified Static status (R1-audio, R1-recovery, R2-patrol, R2-pause). No new or retried leads.

[State](state.json), [current export](../maps/current.json) and [pass-004](../maps/pass-004.json) match SHA-256 43ccaed336667cff04419a0aef683ead1c55044df0edc47c5ab13034fd0169d4. Internal and portable validation passed. [Generated source](../generated/pass-004/game.asm) [rebuilt byte-identically](pass-004-verification.json) against unchanged ROM SHA-256 b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free and scratch 404 KiB before and after. Commentary refresh pending on pass-004.
