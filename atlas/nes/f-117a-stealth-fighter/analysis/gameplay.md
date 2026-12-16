# Gameplay research

Game identified locally (pass-001) from on-screen text: "F-117A Stealth Fighter",
MicroProse 1992, "Licensed by Nintendo" (NTSC, MMC3). No online sources were consulted
in this pass; everything below is locally tested on this ROM unless marked hypothesis.

## Controls (tested with emulator.input {"buttons":[...],"port":1})
- Joypad read routine $DEF2 (bank 30): $77 = newly pressed, $79 = held (pad 1), $78/$7A pad 2.
  Game bit for "down" = $04.
- Intro/title: start skips; A on title advances to options menu.
- Options: up/down move cursor; select on THEATER opens world map; B shows theater text;
  start begins (briefing).
- Briefing: start -> prompt "PRESS SELECT TO REVIEW BRIEFING / B FOR MENU / START TO BEGIN".
- Runway: hold A = throttle (accelerate); down = pull up (takeoff).
- Flight: A = fire guns (AMMO counter drops; LOCK shown), up = dive, down = climb,
  select = INS map "SELECT PRIMARY TARGET", start = (pause/menu, not confirmed).
- Diving near the base led to an automatic landing and "STEALTH FIGHTER ARMED AND READY TO GO!".

## Progression notes
- Only theater LIBYA is selectable at start; world-map cursor does not move (locked).
  Hypothesis: theaters unlock after completing missions/promotion. RAM contract unknown (lead L-007).
- HUD shows AGM 12, AAM 12, CHAFF 12, FLARE 12, AMMO 940, SCORE.

## Uncertainty
- Pause, weapon switching (B?), missile launch, debrief, promotions and ending untested.

## Redirect r1-a additions (2026-12-09; artificial RAM-patched scenarios, see scenarios.json)
- Mission complete contract: landing on the home airfield ($35&$1E=4) with BriefingTargets $04A2-$04A9 all zero
  returns $0512=$80 -> FlightResult $80 -> post-sortie chain bank 13 (film "RECORD" screen) -> bank 9 debrief
  scoring (map, "SECONDARY TARGET DESTROYED", mission score) -> bank 11 campaign ending check -> bank 9
  promotion ("PROMOTED TO FIRST LIEUTENANT", medal screens) -> bank 1 save code -> bank 9 best pilot -> menu.
- Progress fields: ActivePilot+10 ($0170) stage 0-8, +11 ($0171) progress (8 = all unlocked, as set by the special
  password routine B01_UnlockAllStages), +12 ($0172) theatre id (= bank-10 table $9E65[stage]: 0,5,9,12,0,15,0,0,20).
- Campaign ending (bank 11) needs stage 8, stage not failed and SortieScore $010E/$010F >= $0145; observed as a
  parade screen with a "MAJ. BILL" portrait, then a Medal of Honor screen.
- Stage 3 / theatre 12: island map briefing; flight with CHAFF 16 / FLARE 20.
- $017B is a cheat flag set by the special password (disables B02_RaiseAlert).
