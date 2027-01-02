# Pass 003 — disassembly complete under the batch exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

**Authorization.** Before editing, I checked the ROM identity and confirmed that state and current export matched pass-002 byte for byte. The physical complement was exactly `[[54716,1]]`, one byte within the ten-byte limit. The user's batch exception applies only to [54716,54717) = [0xD5BC,0xD5BD), PRG 6 CPU $95AC in [6,7,14,15]. I used map.annotate to assign unlabeled generic Data, Manual provenance, confidence 0.0, meaning unknown. All 1,842 previous regions remain unchanged.

**Evidence.** The [pass-002 review](../terminal.md) found that $9581 branches to $95AD and the retirement path returns at $95AB. The intervening $60 could be a second RTS or residue. Structural proof still covers 393,231 bytes. Only the exception accounts for the last byte. No reachability claim or new investigation. [R1-hit-zero](../leads.json) remains verified with no pending leads. The prior execution sample remains 7,365 starts, 3,592 natural.

**Verification.** All 1,843 regions cover 62,209 code and 331,023 data bytes without gaps or overlaps. Internal validation passed before and after annotation. The [saved state](../state.json), [validated export](../../maps/current.json) and [pass-003 map](../../maps/pass-003.json) match SHA256 e8c32ef367edc976f039e690ec3d830198c83f17bf85df7ee4bf5bc0721cfe9e. [Generated assembly](../../generated/pass-003/game.asm) [rebuilt byte-identically](../pass-003-verification.json). [NES-01](../toolkit-issues.md) remains nonblocking. No new toolkit findings.

[Bank counts](../progress.md). Free space 19 GiB and scratch 1.1 MiB before and after. Editorial review remains separate.
