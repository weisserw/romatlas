# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Q*bert, NES, round 1

The $FFEA tag and US Ultra/Nintendo title indicate the American version. Exact revision uncertain. [Elkovsky's NES guide](https://gamefaqs.gamespot.com/nes/587540-qbert/faqs/64992) describes nine levels of four rounds, more complex boards starting on level five and an ending returning to the beginning. Local tests confirmed the HUD and $24-round terminal transition. No password was needed. No distinct boss gate identified.

Start on the one-player title, confirm each mapping with A and accept. B cycles choices ($E62B), Select switches player count ($806F), Start pauses. Hop to recolor squares, avoid plummets and hostile objects, and use edge disks per attract instructions. Controls are remappable. See scenarios.json for default inputs, late-round shortcuts, game over and the ending. A and B continue/end choices seen, selection outcomes untested.

Natural disk route on 1-1 from normal snapshot uses four Right hops then Up with 44 frames between presses. Select then Start confirmed two-player mode.

## Cartridge and release verification

[NesCartDB](https://nescartdb.com/profile/view/110/qbert) lists Q*bert for the US NES in 1989. The local PRG CRC32 F18EEF69 and headerless PRG plus CHR CRC32 C0B23520 both match that entry. [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/q-bert) also lists 1989 and describes the snake and flying disc tactic. The disk ride itself was observed locally. No claim of a tested snake lure.
