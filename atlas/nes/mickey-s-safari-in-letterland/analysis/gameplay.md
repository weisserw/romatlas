# Gameplay research

The US NES release of Mickey's Safari in Letterland dates to 1993. The local headerless CRC32 982DFB38 matches the [US catalog entry](https://nesdir.github.io/982DFB38_USA.html). [NesCartDB](https://nescartdb.com/profile/view/1275/mickeys-safari-in-letterland) lists NES-M8-USA and March 1993. [GameFAQs](https://gamefaqs.gamespot.com/nes/587454-mickeys-safari-in-letterland/data) describes the letter tablets and alphabet jewels. The boot copyright predates release.

## Round 1

Mickey's Safari in Letterland, English title, NES, Disney 1992 on boot. NTSC debugger, exact retail revision uncertain. [Manual transcription](https://www.world-of-nintendo.com/manuals/nes/mickeys_safari_letterland.shtml) and [manual scan](https://www.digitpress.com/library/manuals/nes/Mickey%27s%20Safari%20in%20Letterland.pdf) suggest Start for difficulty, holding Right on Normal for automatic obstacle traversal, collecting tablets and matching letters, three jewels for a word reward, and all lands for museum and alphabet finale. Harder modes involve manual jumps and net use. Six locations are Yukon, Swamp, Forest, Pyramid, Jungle and Caribbean. No password shortcut used.

[Local scenarios](scenarios.json) confirm Start for Normal, Right to change land, A to enter, rightward play in Yukon and a separate later Caribbean run after changing the map selection. Normal limits from $FAFC at four-byte stride are one each, Advanced two and Super Advanced 5/4/4/5/4/4. In artificial progression the shelf used Right and A. Changing the target to match B passed the quiz, then the museum and animated alphabet appeared. This verifies the transition under edits only. The final song and credits sequence were not independently confirmed.

## Round 1 redirect

[Artificial routes](scenarios.json) now cover all six land settings in combination with the earlier visits. Swamp and Forest ran at difficulty 1, Pyramid and Jungle at 2. Practice selection moved A to B. The reward [image](redirect/r1/reward.png) shows partial ANT. Credits advanced between producer pages and a page counter edit skipped to [THE END](redirect/r1/creditLast.png) before [title](redirect/r1/creditExit.png). Those three screen tests used direct state dispatch after boot. No continuous finale, audio, or ordinary progression claim. [Methods](redirect/r1/review.md) and [sampled execution](redirect/r1/fetch.txt).
