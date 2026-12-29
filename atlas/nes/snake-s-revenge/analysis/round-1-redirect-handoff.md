# Round 1 redirect handoff

Status: complete. Input: pass-001 (100% classified, 0 unknown) plus finished commentary. Map, state, source, overlay, toolkit and ROM unchanged.

## For the next disassembly pass
analysis/leads.json holds 22 ready leads (`r1-*`): 21 with exact current and proposed regions, bytes, kinds and labels, one (`r1-commentary-fixes`) for commentary text. They can be applied as one batch. No byte becomes unknown and no code/data decision changes; four small ranges (6 bytes) change from Data to Padding. Overlay entries keyed to changed offsets must be refreshed afterwards. Do not rerun classify.py over the current map; it replaces all regions.

## Findings
analysis/redirect/r1/findings.json answers each question of commentary/uncertainties.md. In short: 1-5, 7 and 8 become leads; 6 is a placeholder entry; 9 is a real but harmless over-read; 10-13 need no change. The extent audit (54,286 bytes) found trailing unread records but no hidden code.

Unreferenced data now delimited: two room layouts, six metasprites, two shaft strips, an older elevator table, an older text tail.

## Gameplay (scenarios.json)
- Password: accepted through the real screen, pad only. The password was computed, not earned.
- Big Boss and his cyborg form, Metal Gear, oxygen: done from artificial starts; hits and steering were real input.
- Repeat: `password.py 8 0 5` first (writes the snapshot the others need), then `play.py metalgear`, `play.py oxygen`, or bigboss/1 to 6 in order.

## Still open
- 18 code fragments without caller and the unreferenced records: no reference exists in the ROM by word or branch search; that does not prove they are unused.
- 1:B4C0 (4 bytes) and 1:B9AB (2 bytes): no reader; stay generic.
- Later areas and bosses by ordinary play only: not attempted. The train-roof and $18 fights were not won.
- Map labels of the 414 reader-only tables are still Table_*; the names exist in the commentary.
