# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Shadow of the Ninja

English title, ©1990 Natsume and Nintendo of America license on the [menu](d1/pick2.ppm), KAGE cartridge identifier. Likely USA, revision unconfirmed.

[GameFAQs NES cheats](https://gamefaqs.gamespot.com/nes/587607-shadow-of-the-ninja/cheats) and [GameMite](https://www.gamemite.com/games/shadow-of-the-ninja/cheats/) suggest AAAABBBBABABABAB on player count selection, then holding combinations on both controllers and Start for stage selection, Down on pad 2 for invulnerability, A+B on both pads for sound test. Held B lightning also suggested. Not directly tested. $F480 compares the 16 masks against $F4A5 and sets $42 on success. $F92E decodes pad bits to $40 and writes $04 to $C0 with P2 Down. The shortcut tested edits those destination bytes directly at character selection. No invulnerability guarantee.

See [scenarios](scenarios.json) for verified inputs and windows. First title suppresses pad input while $0E is zero. Story Start in a polling state leads to interactive title. Start chose single player then confirmed Hayate. $04 holds newly pressed bits and $06 held state. Right, A jumps, B attacks, Start toggles pause. Stage codes 0, 8 and 14 produced 1-1 deck, 3-2 industrial platforms and 5-2 palace. Camera shortcuts changed rooms but did not establish final boss spawn. Bank 8 $A95F clears $40 and $A9 before setting $02=$6B, a tested ending shortcut. State $83 reached credits logic with a blank sample, visual roll unconfirmed. No proof of ordinary completion or other modes.

## Pass 002 — reused progression evidence

[Redirect 1](redirect/r1/findings.md#artificial-progression) extended the stage 14 edited route through actor dispatch, a forced held-frame completion and ending modes. A separate display shadow edit exposed the STAFF line. These supersede the earlier blank display and unconfirmed actor results only for those patched scenarios. No natural victory, faithful arena or full roll established. No new input route suggested by the isolated gaps.
