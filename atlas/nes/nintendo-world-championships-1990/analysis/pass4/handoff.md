# Round 4 · pass-004 · disassembly complete under explicit user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, the restored pass-003 state, export and checkpoint matched the verified SHA-256. Counting each physical byte including the header across all Code, Data and Image regions yielded 262157 single hits, no overlaps and exactly three gaps, below the ten-byte limit. The user explicitly authorized generic Data only for these physical ranges. Each received one map.annotate entry with Manual provenance, confidence 0.0, unknown meaning and no execution view.

Physical half-open range | Decimal offset, length | 8 KiB PRG bank | CPU alias | Region
---|---|---|---|---
[$081B6, $081B7) | 33206, 1 | 4 in PRG window 4–7 | $81A6 | 905
[$3C250, $3C251) | 246352, 1 | 30 in fixed pair 30–31 | $C240 | 906
[$3C30A, $3C30B) | 246538, 1 | 30 in fixed pair 30–31 | $C2FA | 907

The [R2-T](../leads.json) structural question remains blocked. As the [prior review](../redirect/r3/handoff.md) explains, each $60 follows an existing return in countdown, page setup or drift logic. An independent RTS and residual storage both remain plausible. User authorization settles how to map those bytes without providing structural proof. The 899 unchanged Static regions still account for 262157 evidence-backed bytes. No new execution or reachability claims. [Scenarios](../scenarios.json) remain analogue only.

The new internal map covers every byte exactly once with 62726 Code, 158474 Data including the 16-byte header, and 40960 Image bytes. Each physical PRG bank 0 through 31 has 8192 classified and 0 unknown. Bank 4 gained one Manual byte and bank 30 gained two. Header coverage is 16 classified and 0 unknown.

map.validate passed before and after annotation. map.save to analysis/state.json and map.export to maps/current.json match [pass-004](../pass-004-verification.json) at SHA-256 3a1c71e041db5f093f09e795b540be68425b1212d66d753f6a531591d62045be. The checkpoint validated and rebuilt byte-identically. Input SHA-256 remains 83f66b806a69c41e341ee4d86d88808d0a22bc35c00fc9e63e291ee31bc50e1a. [Toolkit issues](../toolkit-issues.md) unchanged. NES-01 prevents original emulator startup and NES-02 has a controller-array workaround. Free space 22 GiB, scratch 20 MiB before and after. Hand off the three exceptions for commentary review.
