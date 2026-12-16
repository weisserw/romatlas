# Gameplay familiarization — round 001

Confirmed against local framebuffers: Dick Tracy, Disney/Bandai 1990 title screen;
mapper 2, 128 KiB PRG, CHR RAM. Exact regional/revision match not independently known.

Manual transcription consulted: https://www.world-of-nintendo.com/manuals/nes/dick_tracy.shtml
NES manual says A advances conversation/office menus; directional controls select
Start/Continue and A confirms. Gameplay systems include city driving, walking,
side-view interiors, police-office information, interrogation and jail/case transition.
Select exits a stopped car; A brakes, B shoots in city. A jumps and B punches/uses
weapon indoors; Select changes weapon, B+Select uses first aid. Up exits interior.
The manual describes five cases and a Continue safe combination of three bytes,
selected with Up/Down and confirmed with A; later-case routes are an actionable
shortcut hypothesis. These mechanics remain unconfirmed until scenario captures.
Manual-specific claims above are under 200 words; source supplies no ROM identity.

Search result for https://gamefaqs.gamespot.com/nes/587227-dick-tracy/faqs/14605
reports case 2 combination 207-119-060; direct access failed. Treat as untested.

Nintendo Player's Guide password page found via search:
https://db.hfsplay.fr/files/2020/07/03/Nintendo_Players_Guide_-_Top_Secret_Passwords_1992-compress%C3%A9_HHyRub4.pdf
Reported case 2=207/119/060, 3=164/003/201, 4=036/224/136,
5=007/215/047. These four triplets exactly match physical ROM 0x1FACB..0x1FAD6.
Local static comparator at CPU $F591 reads RAM $030E-$0310, table CPU $FAB8,
and increments index $1B per triple. Caller stores result at $064E.
The six table entries include an initial triplet and special sixth triplet;
case progression via the safe is being tested. The guide also points to final
Big Boy arrest at Club Ritz. No extracted assets downloaded.

## Round002 corrected controller contract and interior mechanics

T001: For this configured NES binary, `emulator.input` takes `buttons:[...]` and optional `port:1`, release with `buttons:[]`. The generic protocol's button/pressed form silently supplies no buttons. Known round001 redirect interior scripts used that ineffective form; their actual captures/fetches remain valid, while movement/exit negatives do not test intended input. Initial disassembly interaction calls were not retained in a replay log, so their historical input route is not retrospectively certified; independently saved screens/fetches remain observations.

New bounded artificial recipe: import round001-a/interior60.snapshot, step one operation to instruction boundary, save before edit; player slot1 inactive/type3 retained at X49,Y224. Set RAM046F=1,049C=3 (bank6 object pointer84A1 index3=>9E2A). `buttons:[right]`8 frames produced ControllerMask1 and X53; `buttons:[right,a]`8 frames produced X61,Y194 and visible jumping player. B8 and Up8 were received but no hit/exit established. Source exit-marker928x needs Up, grounded player and overlapping slot1; a blind Up while airborne cannot establish exit failure. Refresh flag06F5=1 and separately restoring32 location-spawn eligibility bytes05A6..05C5=FF did not produce additional actors in this saved initial state. Recipes/calls under analysis/redirect/round-002-a; no ROM changes or natural entry claim.

Later-case representative shortcut: from saved initialized interior, case064E=4/location0453=30, PC D1C9; bounded setup48+16frames displayed8TH & C BANK, player slot1 type3 and active enemy type21. Corrected Right+A8 jumps Y224->200; B8 while airborne registered but no hit established. The independently decoded location-name domain maps32 to THE CLUB RITZ (text record131). Entry gate9397..93D0 requires case4 and flags0612..0616 all bitwise nonzero, otherwise location32 becomes64. A distinct supported ClubRitz shortcut with flags all1/location32 is being tested in this same redirect; no natural final-arrest claim.

The corrected Club Ritz follow-through completed: actual container pickup set0665=50. The distant final spawn is type41 atworld0D44/0010; camera coarse52/sub4/fine0 puts it atlocal36 in the permitted edge-only refresh margin. Primary pointer correction: type41 is96CE hitresponse, not neighboring conversation routine9707. Slot13HitCount0676=12 producesSubstate1; skipping its finite animation with056B=3/057A=1 runs actual wrap to character choice. Right/A selectsArrest, actualMessageId62 is case4success, and further A advances11->13->14. Final settled arrest-terminal.png reads the ending newspaper/GAME OVER. Explicit artificial route, not unassisted defeat/progression; no injected finalscene. Full exact recipes/outcomes in round-002-a/gameplay-results.md and scenariosR002-FINAL-ARREST.
