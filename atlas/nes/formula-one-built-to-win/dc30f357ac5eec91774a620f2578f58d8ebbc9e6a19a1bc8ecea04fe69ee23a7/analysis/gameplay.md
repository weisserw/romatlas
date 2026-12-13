# Gameplay familiarization — round 1

ROM strongly identified as Formula One: Built to Win (USA): SETA/Nintendo strings, named US courses and sixteen F1 circuits match manual. No revision checksum reference consulted.

Source: https://www.digitpress.com/library/manuals/nes/Formula%20One%20-%20Built%20to%20Win.pdf (publisher manual hosted by Digitpress). Manual says A accelerates/selects, B brakes, left/right steer, up nitro, Select retires race, Start pauses. Normal mode has three battery-backed drivers, town/shop/license progression: 30 US races before sixteen F1 races. Free mode offers car/course selection and time trial, useful shortcut to representative tracks/cars without normal progression. These broad rules are research hypotheses until locally tested.

Confirmed locally: intro/title/name entry naturally reached. Name grid: A enters selected letter; three Down presses from row1 reach command row. NES debugger requires held `buttons` array, see toolkit-issues.md NES-001. No downloaded ROM/assets. Research limited to manual and search-result guide summaries; GameFAQs route not yet needed.

Intended experiments: normal-mode town/race/shop then free-mode advanced cars/tracks. For artificial progression, inspect mode $55, state $56, substate $57 (established by fetched FE90/A600 inline dispatches); stage/course contract not yet established. Do not equate those dispatcher indices with course IDs.

Later experiment source: https://gamehacking.org/game/29633 lists $0037 car model, $00B6 speed, $003F/$00C2 first position, $07A1=04 Super A license, $07D4 driver points. Only license04/pointsFF used on restored normal map. Hawaii town confirmed SUPER A and office reached Formula One promotion dialogue. These edits establish artificial-state reachability, not natural completion of 30 courses. Free mode Formula1 car chosen naturally; eight F1 course menu visited, cursorA6/AA patched to7 after Down demonstrated both track index0→1. Race displayed distinct F1 cockpit, speed88mph after A360, banks12/13/14/15. External code meanings remain hypotheses except observed license display and entered states.
