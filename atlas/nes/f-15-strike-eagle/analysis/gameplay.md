# Gameplay research

Game identified locally from the boot screens: **F-15 Strike Eagle** (MicroProse, (c)1991, licensed by
Nintendo of America), NES, mapper 4 (MMC3), 256 KiB PRG + 256 KiB CHR, NTSC. ROM sha256 in workspace.json.

## External sources (round 1)

- One web search (2026-12-09) found no NES-specific manual or FAQ. MobyGames NES page
  (https://www.mobygames.com/game/nes/f-15-strike-eagle__) and trivia page
  (https://www.mobygames.com/game/nes/f-15-strike-eagle/trivia) say carrier takeoff/landing exist and
  handheld versions lack the two-player mode and bonus missions. Unconfirmed hypotheses only.
- Limitation recorded: controls below come from local experiments, not a manual.

## Locally confirmed (debugger input, `emulator.input {"buttons":[...]}`)

| State | How reached | Observation |
|---|---|---|
| Boot | power-on, ~240 frames | "MICROPROSE PRESENTS" logo, then F-15 night-flight intro animation |
| Title | ~1420 frames from power-on | F-15 STRIKE EAGLE logo, palette cycling |
| Game options | Start on title | ONE PLAYER / MUSIC ON rows (up/down select, A toggles) |
| Name entry | A on options | "PLAYER ONE ENTER NAME" letter grid; Start accepts |
| Rank screen | Start on name entry | US-flag backdrop, pilot portrait, rank "AIRMAN" |
| Mission select | Start on rank screen | 7 theaters: LIBYA '86, H2/H3 ZONE, IRAQ-KUWAIT BDR., KARBALA, BASRA, SOUTHERN KUWAIT, BAGHDAD; all selectable at start; RAM $0111 = selected index (Right advances 0..6) |
| Briefing map | A on mission select | rank/player, map with targets, "TAKE OFF FROM BASE" |
| Takeoff | Start on briefing | cockpit/canopy scene, then runway HUD (HDG, SPD, ALT, AMMO, radar) |
| Flight | hold A ~120 frames then Up | side-view F-15 cutscene, then 3D-ish cockpit view with MiGs and ground targets |
| Combat | A = gun/fire (AMMO decreases), B = missile; enemy MiG explosion gives 20000 points | |
| WSO screen | Select in flight | "WSO SCREEN NAVIGATION / TARGET" map; Select returns |
| Crash | hold Up (nose down) ~1200 frames from flight2 snapshot until ALT 0 | crash -> "SORTIE SCORE" map screen |
| Awards | after sortie score | AWARDS: medals, rank, score |
| Game over | Start on awards | "GAME OVER  R I P  2ND LT PLAYER 1" |

RAM notes (bounded observations, not full contracts): $11 = controller-1 bits (read by $E1B3 in NMI),
$0111 = mission index on the mission-select screen, $0104/$0105 = screen-state index/sub-step
(dispatched by ScreenStateJumpTable at $FB15).

Unvisited: successful target strike + landing (mission success), carrier landing, promotion screen,
bonus missions, two-player alternation, ending. See analysis/scenarios.json.

## Round 1 redirect additions (local experiments, analysis/redirect/r1-a)

- Start in flight = decoy (hold >= ~8 frames, effect on release); A = gun; B = guided missile.
- Options screen: left/right cycles GameMode (1 one player, 2 two-player team play, 4 saved pilot, 6 saved
  pilot competition, ...); saved-pilot modes ask "ENTER SAVE CODE" (16 hex chars) after name entry.
- After a sortie: sortie score -> awards/medal ceremony -> "YOUR PILOT CODE" -> high score of the day with
  staff credits -> rank screen -> mission select. Missions above PilotRank are refused; missions 6-11 are
  bonus theaters (e.g. ALLEY, MOBILE). No ending sequence after mission 11 was found.
