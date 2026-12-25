# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 Power Pad diagnostic

The coordinator matched payload SHA1 f9cef229e6ced8b355b7235916bf0b38b65e8a72 to [OpenRetro](https://openretro.org/game/a4a2b31b-ee8d-4475-bbc2-257e306586a4/edit) and located the [Nintendo service workbook, Power Pad testing](https://markfixesstuff.com/wp-content/uploads/2026/11/Nintendo-World-Class-Service-Technical-Training-Workbook.pdf#page=30). Treat as an NTSC service diagnostic with revision uncertain. Local ROM evidence establishes the routes below.

The initial connection prompt waits for the serial signature and then stable release. A selects the eight-contact side A and B selects the twelve-contact side B (default). Test contacts by pressing and releasing each. Attribute changes and distinct pulse writes indicate transitions. Each side has its own completion message. Loss of the signature returns to startup. No independent campaign, credits, bosses or password route appeared in the complete vector flow or nine screen scripts. Only startup was visited naturally. See [scenarios](scenarios.json) for artificial completion and the controller limitation.

## Redirect 001 clarification

For the NES version the [Power Pad protocol](https://www.nesdev.org/wiki/Power_Pad) predicts high on press and D4 ending in four ones. [Local comparison](redirect/001/result.md) matches all twelve B positions and release credit. Correction to the earlier summary above — signature is required once, followed by 100 consecutive polls with no active contacts. These polls ignore the signature. During testing only an entirely zero D4 sample triggers reset. A/B selection uses modified button history. [APU length control](https://www.nesdev.org/wiki/APU_Length_Counter) and [status bits](https://www.nesdev.org/wiki/APU_Status) predict pulse one is disabled on press while release can sound pulse two. No physical hardware or audible output verified.
