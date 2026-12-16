# Interpretation limits for pass-002

The [redirect review](../analysis/redirect/r1-fixed/handoff.md) and [structural review](../analysis/investigation.md) resolve the two earlier classification questions. Neither transfer has a known caller. RejoinContactDamage assumes an active sweep and a pending return. JumpThroughIrqVector uses the IRQ word to reach reset. A hardware IRQ would use that word directly.

* File $00E53 has no known entry after complementary carry branches. Its crush check parallels the side test at $00F68, but it sets the mask even on an initially clear contact. The nearby two groups of constants at $010A1 still lack a confirmed reader.
* File $14022 contains the address of SeedInitialLayers. Ordinary dispatch through $02018 would supply a return PC where the routine needs a saved column and pair. Only fallthrough from PopulateInitialColumn explains those values. Pair 3 service words $0D and $11 name reset without establishing use.
* The demo index can reach 255. The last four possible pair 3 reads cross into fixed sprite storage. Whether those ticks occur or the overlap was intentional remains open. The other readers cannot address the suffix beyond the first 256 samples.
* The fixed sprite definitions have known bases. Pose dimensions govern cell counts, so a stride of 32 need not mean 32 cells. The [pair 6 selector check](../analysis/redirect/r2-check/handoff.md) identifies blank cells shared at $A427 and $A4B4. It does not show which poses occur in play or whether the overlap was intentional. Shared effect and actor fields describe behavior without identifying characters.
* The two sums match local PRG and CHR storage. The last six metadata bytes have no confirmed interpretation here. Audio commands beyond the fourteen documented vectors have no supported handler. These observations establish neither a universal cartridge convention nor all possible stream values.

The quartet and particle array bases are accounted for by Y = 4–7 and X = $20–$FF, respectively. No new structural redirect question emerged.
