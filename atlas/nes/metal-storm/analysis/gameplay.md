# Gameplay research

The US release and tested routes are documented below. See [scenarios](scenarios.json) for controller sequences and RAM shortcuts.

## Pass 001 • Metal Storm, US NES

The licensed Irem America title copyright and internal METAL STORM string identify the US build. Specific revision unknown. The [manual transcription](https://www.world-of-nintendo.com/manuals/nes/metal_storm.shtml) describes inverted gravity, passwords, and stage progression. [GameFAQs](https://gamefaqs.gamespot.com/nes/587450-metal-storm/cheats) separates Japanese and expert strings. Expert Stage 7 M9V-KMWH-N4V is an untested fallback, superseded here by a reliable local initialization method. No external claim supplies ROM classification.

Start enters play. Select then Start enters the password editor. Right+B followed by Up+A+B+Right produced movement, shooting and inversion, confirmed in frames/i.png and frames/j.png. Normalized $51 selects 33 stage or arena records per difficulty, with a second set at +33 indicated by $94C6 and the $06CF flag. Pairs at CPU $8B8D include numbered rooms, zero-room boss arenas, stage 7 rematches and final target 8/0. $34=5, $35=0 runs initialization. See scenarios.json for visits. Final boss clear goes through mode 6 submode 8, then 8/6 and 8/7 into the ending interpreter on PRG pair 2,3. Animation was reached, complete credits and expert play not verified.

[Retro-Bit’s release history](https://retro-bit.com/metal-storm/) and [GameFAQs release data](https://gamefaqs.gamespot.com/nes/587450-metal-storm/data) date the US NES release to 1991. The 1990 title copyright refers to a different event.

## Redirect 1 • cartridge format cross-check

[NESdev Nintendo header](https://www.nesdev.org/wiki/Nintendo_header) supplied the expected $FFE0 title boundary. Local [calculations](redirect/r1-fixed/results.txt) match whole PRG and CHR sums, with a mismatch against last-16-KiB-only PRG and zero-sum header conventions. No platform compatibility or console route inferred. Demo reader ceiling and fixed-slot crossing are documented in the [handoff](redirect/r1-fixed/handoff.md). No new runtime scenarios.
