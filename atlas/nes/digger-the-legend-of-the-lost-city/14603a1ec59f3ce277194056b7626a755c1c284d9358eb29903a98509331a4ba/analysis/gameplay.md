# Gameplay research and ROM confirmation

ROM copyright/title capture confirms Digger T. Rock, Rare/Milton Bradley 1990; exact region/revision remains unidentified.

Sources consulted 2026-12-04 (hypotheses until tested):
- https://www.digitpress.com/library/manuals/nes/Digger%20T%20Rock%20-%20The%20Legend%20of%20the%20Lost%20City.pdf — directional movement/digging/climbing, A jump, B tool/kick, Select supply, Start pause. Movement/jump/kick tested in cavern1.
- https://gamegenie.53lu.com/cheats/nes/digger-t-rock-the-legend-of-the-lost-city.html — RAM $0007 cavern selector, $000A health, $001B lives. Stage selector confirmed against consumer code and successful cavern4 initialized visit; others untested. Eight caverns claimed, ending after cavern8.
- https://cah4e3.shedevr.org.ru/cheatsbase_d.php — copyright-screen Morse cheats mentioned; not needed or tested.

Cavern1 natural start: initial passive frames54, additional240, Start press2/release, passive120+600, Start press2/release,45 traced frames. Actual entry frame1063. The long passive interval includes title/attract screens; precise minimal route remains unoptimized. Entry snapshot preserves reproducible starting state.

Supported artificial progression: restore entry snapshot; explicitly release A/B/right; RAM $0007=4; RAM $0000,$0001=$21,$83. This selects the existing NMI dispatcher initialization entry $8321 in banks[0,1,2,3]; 40 frames initialize cavern4, then right+A30 frames exercise it. This is artificial reachability only. Captured changed cave palette, layout and depth460 confirm initialized visit.

## Redirect representative progression and terminal return

Selectors3/6 were initialized from the savedentry throughRAM7/8321 and exercised withmovement/A/B. The source-backed cave7 completion route selectsFE28, not selector8. Captures show CONGRATULATIONS/LOSTCITY, finalTOBECONTINUED, then title/highscores; active framepointerFE54 changedto89E8 after the predictedending counter/bit20 sequence. All were artificial scenarios; no naturalgamecompletion claim. Exactrecipes, snapshots, boundedrequestjournal and limitations are in `analysis/scenarios.json` and `analysis/redirect/r01-20261204-structural/`.
