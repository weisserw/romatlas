# Gameplay research

Round 1 title capture identifies **Gauntlet II** (Mindscape/Tengen 1990), mapper4, 128 KiB PRG+128 KiB CHR. Exact regional revision not independently identified.

Manual: https://www.world-of-nintendo.com/manuals/nes/gauntlet_2.shtml (NES-2U-USA). Character selection: up Warrior, down Wizard, left Elf, right Valkyrie; any button begins after selection. A fires weapon; B magic; Select pauses. Exits advance or skip levels. Manual has enemies, generators, food, keys, potions, treasure and dragon mechanics. Treat details as external hypotheses until local confirmation.

https://en.wikipedia.org/wiki/Gauntlet_II reports NES conversion has no storyline/ending; later levels may loop. Ending availability remains a source-supported hypothesis, not proven from this image.

Local: title at frame23; copyright/character select by frame565. Early Start/A during title did not bypass it. Up (2f), release(2f), A(2f), release(12f) did not yet produce gameplay; longer input planned. Captures analysis/round01.

Local confirmed: up+start held60f at frame583 selected Warrior and entered level1 at frame643. Four movement+attack routes45f each reached frame823; A fired visible projectile; health count decreased1999. Down/up movement hit walls; no exit reached.

RAM shortcut source https://gamegenie.53lu.com/cheats/nes/gauntlet-ii.html lists $0046/$0052 level-select bytes. Local $46=$52=1 in level1; code around physical0x1C248 uses $46 map index and increments displayed 16-bit $52/$53, then initializes level. $0482/$0483 is NMI callback via physical0x1F681. Direct PC entry at CPU$C238 with patched stage20 had no matching return stack and froze in RAM; rejected route. Patching $16/$17 had no transition; rejected mistaken dispatcher hypothesis. Corrected callback test uses $0482/$0483=38 C2 and preserves normal NMI entry contract. All artificial observations remain separate from natural reachability.

Corrected task shortcut (local): task0 saved continuation is exact CPU PC at0544/0574, not RTS predecessor; delay is05D4. Restore gameplay.snapshot, write0046=14hex,0052=13hex,0544=38hex,0574=C2hex,05D4=00; step30f then right+A+B25f. Distinct tiled map, visible LEVEL20 and active player/projectile. Subsequent selector64hex, display63hex using same task restart then30f+left/A12f produced magenta map with visible LEVEL99. Artificial transitions; exact selector/display discrepancy and fully initialized dependent state remain unresolved. See scenarios.json, snapshots and captures. Dragon encounter and exact ending behavior deferred; no endless forcing attempted.

## Round 2 accepted stage semantics correction

Earlier46-only logical stage20/100 identification is withdrawn; captures still prove distinct artificial map visits. Primary source: [redirect findings](redirect/r01-20261213-structural/findings.md), `later20-ram-0.json` and `later20-ram-25600.json`: actual record43=72 and loaded request45=FF despite display20. C662 takes max request73..76, loader resolves6402 permutation. Correct route patches requests73..76, scheduler0 exactC238/delay0; full recipes and checklist remain in scenarios.json. Request62 selects record7 and paired actors18/19 (D236/D26E fetched);60f nearby combat lowers health197 to95. Request105 selects record108 treasure;116 selects record116 secret; bounded continuation shows active players and distinct maps. These are artificial visits, not natural later-level reachability. EBA5 wraps ordinary requests>=103 to6; treasure105..115 and secret116/117 are separate families; display wraps999 to1. Local code suggests looping progression; no ending screen observed or exhaustive absence claim. Disassembly reuses saved evidence without unchanged replay.
