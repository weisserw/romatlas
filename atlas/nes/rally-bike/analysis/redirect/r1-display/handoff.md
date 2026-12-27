# Round 1 redirect · pass-001 · incomplete, batch ready

[Input verification](../../pass-001-verification.json) • [current commentary](../../../commentary/progress.md) • [ledger and rejection review](ledger.md) • [leads](../../leads.json)

All ranges below are half-open. Effective PRG slots for page p are [2p,2p+1,14,15]. File offsets include header. Map unchanged. Zero newly classified bytes proposed. Two ready refinements concern already classified bytes. Review together and update readable boundaries and evidence. The exact residual stays $1DAFC–$1DAFD.

## R1-streams

The [event walk](events.py) and [results](events.txt) follow $BFFE pointers through [fixed dispatch](../../../commentary/source/game.asm#L5940), per-opcode AdvanceEvent and the four page-specific handlers at $BB7A, $BA33, $BA79 and $BDED. Each row word stays inside the corresponding row region. Opcode 10 occurs only on pages 0/1/4/5. The four subtype rules add one byte after the subtype for page 0 values 0–2, page 1 values 0–1 and page 5 nonzero. The other cases only consume the subtype. Type 5 exits to results. A six-byte final header ends exactly at the next object for pages 0/2/3/4. Two apparent event blocks extend past that finish into music. Row commands separately have 6/4/3/1/6/5 complete 14-byte slots plus FFFF before events. The latter cannot match an ordinary row and is not consumed as a palette. No claim of natural firing of every event. The stored spawn parameters at $031B/C and $031E–20 have no further direct named reader in the source. Exact interpretation is unnecessary.

[QueueTrack](../../../commentary/source/game.asm#L12246) uses $FDFD + 8 × cue. [MapSoundStream](../../../commentary/source/game.asm#L13111) maps low IDs via $FF4F and ordinary IDs 12–29 to page 3. [The reader](../../../commentary/source/game.asm#L12761) consumes two bytes for 00/01/02/05 and one for notes, loop ends, marks, repeats or stops. [Linear grammar check](sound.py) and [boundaries](sound.txt) stop at repeat or stop without simulating playback. Proposed Static data splits follow.

|Page|File|CPU|Role|
|---|---|---|---|
|1|075DB–07943|B5CB–B933|Cue 6, four music streams after finish at B5C5|
|5|17AFC–17CFD|BAEC–BCED|Cue 3, four music streams after finish at BAE6|
|6|1BCBE–1BED9|BCAE–BEC9|Cue 11 ending, four streams after parts layout|

Each of the first eight streams begins with mark 08, ends in repeat 09 then a stored 03 just before the next independent start. Treat the trailing 03 as part of the data block without claiming playback reads it. All four ending streams terminate on 03 directly. The other cues already lie in mapped sound areas. Page 3 $9AF7–$9B11 looks like a further short sequence between directory entries, but lacks its own directory start. Retain mixed sound data. This is not a reason to defer the three supported splits. The existing [screen graphics](../../../commentary/source/game.asm#L5194) and [event labels](../../../commentary/source/game.asm#L999) obscure these roles.

## R1-parts

[PrepareParts](../../../commentary/source/game.asm#L8191) sets Delta to one. [AddWord](../../../commentary/source/game.asm#L8905) preserves registers. The first two uploads read successive bytes to $2007 with Y zero. The [lap loader](../../../commentary/source/game.asm#L9354) uses 16-byte stride instead. [Game-over strips](../../../commentary/source/game.asm#L5050) use seven 5-byte records at $E60F. Their displacements are 0,30,60,90,C0,F0,120 hex, lengths 30 hex except final 20. They cover $140 consecutive pattern bytes at PPU $1B00. The six sources fit exactly without gaps through the ending music and directory.

|Page|File|CPU|Role and constraint|
|---|---|---|---|
|3|0F829–0F82B|B819–B81B|Common tile pointer B0B9|
|3|0F82B–0FF4B|B81B–BF3B|Parts image via BF3B, 114 × 16 ending at pointer|
|6|1B4EE–1B76E|B4DE–B75E|Parts image via BEE9, 4 × A0 hex|
|6|1B76E–1B7BE|B75E–B7AE|Lap image via BEC9, 5 × 16|
|6|1B7BE–1B8FE|B7AE–B8EE|Game-over image via BEE7, seven strips|
|6|1B8FE–1BCBE|B8EE–BCAE|Parts nametable via BEE5, 4 × F0 hex, PPU $2000|

Confirm 2,864 Image bytes, 960 layout bytes and pointer independently. Check [Delta setup](../../../commentary/source/game.asm#L8196) through UpdateAudio before layout. Audio scratch uses distinct fields. The earlier page 6 ScreenGraphics area has overlapping transfers from screen selectors (214 tiles each), extra 41 tiles and 13 sprite tiles. The last 16 bytes at B1C5 have two matching bitplanes before the parts handler, consistent with existing Image. Transfer counts alone are not source-file boundaries. Similarly [course upload ends](audit.txt) overlap record starts on all six pages, including rows on 2 and 3. No contrary code evidence or reason to extend those image annotations.

## Progression and disposition

[Collection recipe](collect.py) restored d1 antecedents by untraced replay, matching RAM at every saved state. [Scenarios](../../scenarios.json) append exact steps and evidence for eight artificial runs. [close](capture/close.json) cleared the four music flags at $0590/$05A0/$05B0/$05C0 after tally. Page 3 $AF16 cleared the ending and the [frame](capture/close.ppm) showed GAME OVER. [post](capture/post.json) repeated the edit there and reached the [title](capture/post.ppm). The [handler](../../../commentary/source/game.asm#L3914) tests track completion then falls through to game over via phase 97. No further credits selector found. The three setup-only races now have [highway](capture/ride1.ppm), [rock collision/loss](capture/ride2.ppm) and [railroad](capture/ride4.ppm) samples. The latter two use their own page pairs. No boss contract identified. Full playthrough and every rare contact remain untested. More races offer little prospect of distinguishing the display pair.

[Recording script](record.py) checked CPU identities and zero aggregate drops. 109 additional starts covering 247 already mapped code bytes, total 5,906 starts and 13,003 bytes, unedited still 8,614. Use capture/*.json contexts to refresh provenance where appropriate without replay. No contrary fetch or code gap. [Display review](ledger.md) rejects both unsupported certainty and a caller prerequisite. No further concrete independent lead after source, bank, table and progression checks. Pass to disassembly for the combined refinements, then commentary and redirect. No toolkit issues found in [report](../../toolkit-issues.md).
