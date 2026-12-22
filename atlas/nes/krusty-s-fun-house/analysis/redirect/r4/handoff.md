# Round 4 redirect closure

[Pass-004](../../../maps/pass-004.json) and saved state share SHA256 12f218f3d6a450039eeecc51d4bf434d9cd0682bc9f754ccf9a0f78d8ea9bb8e. [Commentary complete](../../p4/commentary.md). All 1,373 prior regions match pass-003. Only IDs 1374–1377 add coverage, each one $60 byte of generic Manual Data at confidence zero under the user exception. Of 393,232 mapped bytes, 393,228 have independent structural support.

The [round 3 review](../r3/handoff.md) and [comparison results](../r3/results) still apply. [Source](../../../commentary/source/game.asm) lines 6464, 10354, 14367 and 22472 preserve the same constraints in MMC3 windows [30,R7,R6,31]. At 3:A54B the patrol exits share the previous return. At 12:ADEE the analogous timer branch is absent. At 30:8153 the door branch lands one byte later. At 31:FADC the mask update tail jumps. These paths bypass the bytes and neither the comparisons nor the changed comments distinguish spare RTS instructions from separators. No new reachability claim or experiment.

[Leads](../../leads.json) r1-flow, r1-tables and r2-singleton remain verified. None added, updated or ready. Redirect closed under the exception. Editorial audit pending.
