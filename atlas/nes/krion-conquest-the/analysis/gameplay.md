# Gameplay research

The [US cartridge record](https://www.arcade-history.com/game/55702/the-krion-conquest-model-nes-vf-usa) and [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=7) agree on a US release in January 1991. The [gameplay overview](https://retroexplore.com/game/1580-the-krion-conquest) and manual describe the broom spell used to cross gaps. The local test confirmed the menu choice only.

## Round 1

The Krion Conquest, English NES, likely US from [Vic Tokai America title](r1/select.png), revision uncertain. [Manual, controller section](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/The-Krion-Conquest-Game-Manual.pdf#page=4) suggests D-pad, A jump, B shoot/charge, Start magic and directions+B on broom. Verified movement, jumping, shots, magic menu with Fire, Freeze, Ball, Shield and Broom. No proof of a broom ride, specific new spell or password. [Scenarios](scenarios.json) follow intro skip, title, round one, later stages, boss and win screen. Stage forcing uses debugger RAM, no claim of a built-in cheat.

Replay with play1.py in a fresh server by iterating scenarios and calling run(name,frames_and_held_buttons,restore,patch_decimal), redirecting d to a fresh evidence directory first. Each input replaces the whole port 1 mask, empty releases. Snapshot load followed by trace.clear, RAM patches then reassert input. Step budgets per call 50M ticks/20s. Trace Instruction with zero detail capacity on last 3 frames of each interval (all frames for intervals ≤4), disabled otherwise. Log fields name, sequence, restore, patches, final state, summary. Detail drops intended, zero aggregate drops. .json contexts cumulative since last clear. No RAM execution attributed to ROM.
