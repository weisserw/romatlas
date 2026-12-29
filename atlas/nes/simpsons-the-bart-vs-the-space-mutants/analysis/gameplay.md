# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Bart vs. the Space Mutants

Local [title](r1/title.png), [copyright](r1/f265.png) and [TV](r1/tv.png) establish the English 1991 NES game. NTSC debugger, exact regional revision unverified. [Stage and ending overview](https://en.wikipedia.org/wiki/The_Simpsons%3A_Bart_vs._the_Space_Mutants) helped identify the objectives and Mount Rushmore image. [Cheat listings](https://gamefaqs.gamespot.com/nes/587620-the-simpsons-bart-vs-the-space-mutants/cheats) include cross-platform controls. No validated NES level code used. Local [scenarios](scenarios.json) take precedence.

Start pulses advanced TV and aliens to Springfield. Right+B advances past purple objects, A jumps, Select cycles to X-ray specs. Activation via Start not clearly visible. The early goals and timer change while moving. Scene values from local debugger, in game order, are 6 street, 9 mall hats, 7 carnival balloons, 8 museum exit signs and 10 plant rods. Later stages were reached via the scene request patch and tested with movement and action inputs. 3 shows Mount Rushmore. No natural route from stage 1 through bosses or credits demonstrated. See [ledger](investigation.md) for transition details.

## Round 2

Reused [encounter and plant trials](redirect/r1a/notes.md) and [scenario ledger](scenarios.json). Patched world X with synchronized scroll, goal and room reload triggered a street fight. Plant script selection produced victory dialogue. No natural boss completion, credits selector or new manual route asserted. [Review](r2/review.md) separates positive fetches from other static evidence.

## Release identification for the README

[GameFAQs US release record](https://gamefaqs.gamespot.com/nes/587620-the-simpsons-bart-vs-the-space-mutants/data) gives the published English title The Simpsons: Bart vs. the Space Mutants and a 1991 US NES release. [Nintendo Life](https://www.nintendolife.com/games/nes/simpsons_bart_vs_the_space_mutants) confirms the platform genre and level objectives. The local street route corroborates the purple-object objective. These sources identify the release, without determining a revision for this image.
