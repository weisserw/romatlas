# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · The Goonies II

Title, 1987 Konami and Nintendo of America license observed in [local frame](pass1/frames/title.png). English NES version, likely US, exact revision not established. Consulted [NES-GU-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/goonies_2.shtml) and [manual scan](https://www.retrogames.cz/manualy/NES/The_Goonies_II_-_NES_-_Manual.pdf) for area progression and command/password hypotheses. Six friends precede Annie's rescue in the described quest. Guide suggests A, left/right and Start on END for the 14-letter password. Local tests verified Select then Start at Start/Continue opens the password interface. No completed password or all-friends natural route verified.

[Scenarios](scenarios.json) document ordinary Start navigation, attack, jump, climbing and Start equipment map, then seven shortcut destinations, first-person Go menu and artificial Annie rescue. No distinct terminal boss contract identified. A door requires center alignment and favorable encounter timing. Internal area index, row and X/Y are $20, $3D, $58/$59. Bank 1 $961E exits provide usable values and $E07D initializes the camera and assets. Adventure stages use $52, $43 selects room after override, $053E completes the rescue animation. The local ending shows rescue text with a police vehicle. These experiments skip progression checks.

## Release identification

[GameFAQs US release record](https://gamefaqs.gamespot.com/nes/563420-the-goonies-ii/data) and [NesCartDB](https://nescartdb.com/profile/view/1388/the-goonies-ii) agree on the published title The Goonies II and November 1987 for the US NES release. The English title and license match the local observations. [MobyGames](https://www.mobygames.com/game/7334/the-goonies-ii/) describes the switch from platforming to first-person room searches and hitting walls to find hidden doors. The room mode was exercised locally. The wall interaction is sourced gameplay context. The release year does not establish a specific cartridge revision.
