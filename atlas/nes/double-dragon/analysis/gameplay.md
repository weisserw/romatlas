# Double Dragon (NES) familiarization

Title captured locally: Double Dragon, 1988 Tradewest/Technos Japan. Mapper 1, 128 KiB PRG/128 KiB CHR. Region/revision beyond title not independently identified.

Actionable external hypotheses consulted 2026-12-04:
- NES manual, https://www.digitpress.com/library/manuals/nes/Double%20Dragon.pdf : four stages (City Slum, Industrial Area, Forest, Hideout). Treat as route milestones; not ROM classification evidence.
- https://etherealgames.com/nes/d/double-dragon/preformatted-cht-file-action-replay-game-genie-us/ : US cheat list suggests level selector RAM $003D, hearts $0040, lives $0043, player health $03B4, timer $0505. Values/semantics require local testing. ROM Game Genie alterations are not used.
- https://nesmaps.com/maps/DoubleDragon/DoubleDragon.html corroborates four missions and health/timer RAM hints; no extracted map images downloaded. Guide suggests stage 2 fence/ladder and boss transition, a representative distinct mechanic.

Local observations: startup frame 28 shows English title/license, frame 90 adds gold title glyphs. Start pulse at frame 28 did not leave title; avoid assuming early inputs were accepted. Later menu timing exploration recorded in round-001/runtime.jsonl.

Correction: all early `button`/`pressed` requests silently released NES inputs. They do not establish that Start timing is problematic. The NES API requires `buttons:["start"]` (release `buttons:[]`). Files named mission1.snapshot/ppm were captured on the TITLE, not a verified mission. Preserve filenames as historical artifacts; never infer milestone visits from names. Later game-valid capture also still showed title; test longer accepted Start hold and inspect actual frame/RAM before progression claims.

## Redirect r001-a: boss entry and ending cinematic

The final opponent's delayed spawn required actorX-cameraX<$81, then event13 animation class$40. Moving the initialized player's X/priorX to$0180 advanced camera to$0100; after38 bounded frames the opponent emerged and then moved during representative action inputs. Boss defeat remains unverified.

Stage3/section3 runs a scripted cinematic rather than navigation controls. Saved ending-continued was already actor1 state3; setting that actorX=$90,Y=$4F reached its movement thresholds. Accelerating only initialized wait/cycle timers to$FE let actual transitions continue through state7 and three final subindices. The captured ending shows the reunited couple; observed terminal code writes transition$80/control$FE/lives$FF. This is an artificial ending route, not natural victory. Exact patches, budgets, per-step state, captures, snapshots and fetch context are in redirect/r001-a/ending_route.py, ending-route-state.json and ending-contexts.json.
