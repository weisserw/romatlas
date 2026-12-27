# Archive repair

The archive recipe could not reference the four quoted MissionText rows in the generated baseline. Only game.asm lines 12690–12693 changed. Each row now uses hexadecimal byte operands and a short description. The label, paired tile row explanation, line positions, padding and original spelling remain intact. Local backups are in analysis/archive-repair-backups/.

I checked each 20-byte row against both the prior source and the input ROM at physical offsets 107946–108025 inclusive. The following staff pointer is unchanged. The strict commentary audit accepted 791 regions and 1,269 units and rebuilt the entire ROM byte for byte. The audited source SHA-256 is e913fb5052ea2815fd71b50811ff7337bb2a964e2faf6ac753dc49384be724f5.

Both R1 documents remain selected. The existing game profile agrees with [NesCartDB](https://nescartdb.com/profile/view/412/pow-prisoners-of-war) on the US release and [GameFAQs](https://gamefaqs.gamespot.com/nes/587502-pow-prisoners-of-war) on combat with dropped weapons. Local gameplay observations did not establish weapon pickups. No classification or review credit changed. The limits in [uncertainties.md](uncertainties.md) still apply.

The disposable archive probe restored the exact annotated source tree and rebuilt a byte-identical ROM. It reported editorial completion with no pending regions or units. The real atlas destination was untouched.
