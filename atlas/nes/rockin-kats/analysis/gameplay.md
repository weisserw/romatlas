# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Rockin' Kats

English title, ©1991 Atlus, iNES MMC3, tested with NTSC adapter. Exact regional release and revision unconfirmed. [RetroMaggedon](https://retromaggedon.com/index.php/rockin-kats-nes-cheats/) identifies Channel 5 as the final stage and lists password 67GDZ [note] JGK [triangle]. It suggests three A presses during pause return to the selector. [GameFAQs](https://gamefaqs.gamespot.com/nes/587581-rockin-kats/cheats) also lists that shortcut, Down+A+B on unpause for recovery and Select for items. These codes remain untested. No external game files used.

Locally confirmed Start then A twice from TV tunes Downtown Street. D-pad changes channel and moves Willy, A with Right makes a jump. B was included in combat input windows. The selection screen offers 1–5, S and B, and title offers Password. One Down pulse changed RAM $0108 from 0 to 1 and moved the cursor. The selector at bank 5 $8B99 compares completion $0102 with FF for Channel 5. Set both selection and completion, then use normal confirmations. Bank 4 $840D uses $0103 bits C0 for late checkpoints. The $8522 transition reader, $8784 boss special case and bank 3 $BB32 defeat states allow shortcuts to the boss and space sequence. See [scenarios](scenarios.json), [replay](r1/play.py) and [ledger](investigation.md). These shortcuts establish edited execution only.

## Cartridge identification update

Both 128 KiB components match the US NES-7A-USA cartridge listed by [NesCartDB](https://nescartdb.com/profile/view/1230/rockin-kats). CRC32 of PRG is 319CCFCC, CHR 487AA440 and concatenated payload without the iNES header 8927FD4C. [GameFAQs](https://gamefaqs.gamespot.com/nes/587581-rockin-kats/boxes/46975) corroborates the 1991 US release. [MobyGames](https://www.mobygames.com/game/23634/rockin-kats/) describes the TV selector and Willy’s spring-loaded punch gun.

Round 1 redirect local findings. Edited selector reached basketball and verified $25 debit. Closing call shortcut reached staff and individual credits. Session F0 completion 6 initializes a playable extra stage. [Recipes and limits](redirect/r1a/report.md). No new external research.

R2. Down then Start from title opens password entry. A selects, Right advances across the alphabet. [Natural route](r2/play.py) entered [BC](r2/choose.png). No complete password tested.

R2 redirect. [Artificial visits](redirect/r2a/report.md) confirmed shop exit slot five, item zero purchase question and outdoor Channel 3 play from the selector. No new external research.
