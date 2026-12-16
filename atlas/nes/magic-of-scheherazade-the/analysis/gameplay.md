# Gameplay research

At initialization — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 · The Magic of Scheherazade, NES USA
Title (r1/title.png) and $1fff0 identify English US version, revision undetermined. https://retromaggedon.com/index.php/the-magic-of-scheherazade-nes-passwords/ and https://gamefaqs.gamespot.com/nes/587433-the-magic-of-scheherazade/cheats suggest END to see ending. https://strategywiki.org/wiki/The_Magic_of_Scheherazade/Passwords suggests W plus chapter. Local $B78C in pair 12/13 also accepts reversed digit then W ($B7CC list), END and SOUND. Select toggles Continue at title, Start accepts, A enters letter. Verified password buffer $400 (A=$30), count $05. END forced into input buffer enters closing dialogue, 5W initializes chapter index $82=04 and prompts for name then class. See scenarios and r1/session.txt for exact inputs. https://pixelguides.org/the-magic-of-scheherazade/ suggests five chapters with Goragora in the fifth. Guide information is route guidance only.

### Verified shortcuts and controls
Right changes message speed before Start. Name entry A followed by Start and the Fighter confirmation reaches the ordinary prologue. In the 5W branch, $04C1=00 after the chapter card lets $B42E report completion. By the town gate A jumps, B is assigned SPEAK, Select opens the inventory with partners, magic, equipment and troopers. The saved chapter route enters with player level 25. Supplementary debugger branches below are artificial only.

* In the pair 6/7 $B56D–B5AA encounter lookup, $82 skips count-prefixed groups at physical $C029. Triples contain room match against $94, formation and variant. Chapter index 4, selector $7A gives $11,$03. At c5play, changing $94 and tail-entering $E06D from the frame wait produced Fire Division and the Select Partner / Formation / You Fight Alone menu. No claim a natural step in this room does that.
* The active room is $AB. Pair 12/13 $8D65 stores A and performs a reload, calling $E08C and pair 8/9 $813B. $82A1 indexes by chapter $82 and 16 times $AB, fetching $10 bytes to $B0–BF through $E8D1. Chapter 5 records at file $3BB25 + 16 times room include exit IDs at +4 through +7. Town room $20 has the six bytes from $3BD2D in $B8–BD. $98–99 have four $FF exit IDs each. Chapter 5 room $99 matched $3C4B5 and led to a dark scene with player and HUD. Changing only the chapter or room need not initialize dependent flags.

### US edition and public description

[MobyGames](https://www.mobygames.com/game/13336/the-magic-of-scheherazade/releases/) and [NesCartDB](https://nescartdb.com/profile/view/142/the-magic-of-scheherazade) list The Magic of Scheherazade for the US NES in 1989. [Hardcore Gaming 101](https://www.hardcoregaming101.net/the-magic-of-scheherazade/) describes real-time action, turn-based encounters and the special formations available with particular pairs of companions. The local Fire Division test confirms the partner and formation choices. It did not test every formation.
