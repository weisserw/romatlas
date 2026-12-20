# Hydlide archive repair

The archive recipe could not represent the quoted monster names because the generated baseline references the table directly from the ROM. The original annotated source and pre-repair reports are preserved locally in `analysis/archive-repair-backups/`. Earlier handoff hashes describe that source.

Only lines 12296–12317 of game.asm changed. Each row now reads seven bytes from the existing image with .incbin. I checked all 22 original strings against their respective slices, including padding, and verified that the slices cover physical offsets [21068, 21222) in order. The display routine uses a seven-tile strip and multiplies the actor index by seven. The MonsterNames label, individual comments, review locations and Text classification remain unchanged.

The [strict audit](audit.json) passed for 151 regions and 473 units. The [rebuild](verification.json) matched all 40,976 input bytes. The repaired assembly SHA-256 is 30bb20e8912490cad1a70a0efeea803f47ccb4b555fb77016d1c1d06d2b9a444.

The [redirect findings](../analysis/redirect/r01-7816845fff92/findings.md) and [interpretation limits](uncertainties.md) still apply. Natural completion, some sprite variants and callers for three sound wrappers remain unverified. Restoration requires the original ROM.

The disposable archive probe restored the exact source tree and rebuilt a byte-identical ROM. It reported editorial completion with no pending items. The document selection retains the redirect findings and adds this report without omissions. The existing US game profile agrees with the [release record](https://gamefaqs.gamespot.com/nes/563423-hydlide/data) and [FCI manual](https://www.digitpress.com/library/manuals/nes/Hylide.pdf).
