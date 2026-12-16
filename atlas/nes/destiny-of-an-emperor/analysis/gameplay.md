# Gameplay research

## Identification (local confirmation)
- Title screen (frame 180, no input): "Destiny of an Emperor", (c) Hiroshi Motomiya 1989,
  M and M Co. 1989, Shueisha 1989, produced by Capcom Co., Ltd. / Capcom U.S.A., licensed
  by Nintendo of America. => NES (NTSC, US release) of Capcom's Romance-of-the-Three-Kingdoms
  RPG (JP: Tenchi wo Kurau). ROM sha256 c341bfb5...; iNES mapper 1, 256 KiB PRG, CHR-RAM, battery.
- Online research (2026-12-03): a web search for a Data Crystal RAM/ROM map for this title
  found none (datacrystal "Destiny_of_an_Emperor/RAM_map" returns 404). No external source used;
  everything below is locally observed in this ROM unless marked otherwise.

## Controls / menus (locally tested)
- Title: Start -> "REGISTER HISTORY BOOK" (save-slot screen) -> A -> slot list 1/2/3 -> A ->
  name entry grid (A enters letter, Start accepts name) -> main menu
  GAME START / REGISTER / ERASE / COPY HISTORY BOOK -> A -> slot -> text speed FAST/MEDIUM/SLOW.
- Intro: Liu Bei / Guan Yu / Zhang Fei oath cut-scene then castle dialogue; A advances text.
- Field: A opens Command menu TALK / CHECK / FORMATION (ORDER, STRAT.) / GENERAL (status
  screen STR/INT/A.P/A.C/T.P/SOLDIER, EQUIP, TACTIC) / ITEM.
- Battle menu (2 columns): BATTLE, ALL-OUT, TACTIC, RETREAT, DEFEND, REPORT, ITEM.
  Initial cursor is RETREAT. BATTLE asks one target per general.
- Random encounters on the overworld (first encounter: Han Zhong + Rebel Force).

## RAM observations (local, provisional)
- $1C / $1E: party tile row / column on the current map (step tests, town map).
- $42: varies (0x0A/0x04/0x03/0x06) in both field and battle; NOT a reliable battle flag (battle start was
  detected by an all-black frame instead). Map id / story flags still unknown (lead L007).
- $43-$44 / $ED / $EB: current 16K PRG bank shadow (bank-select routine $C4AA/$C4B7 in bank 31).
- $0600-$06FF: RAM code buffer filled by $C4E4 from inline bytes following its JSR, run at $0601.
- SRAM $6000-$7FFF: history books (battery). Not yet mapped.

## Routes (see analysis/scenarios.json for exact replay)
- New game -> castle (Zhuo commandery) -> walk out the bottom of the castle -> town;
  random walk (seed 1, 136 steps of 16 frames) left the town to the overworld; random walk
  (seed 2) on the overworld produced the first battle.
