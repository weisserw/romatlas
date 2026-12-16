# Destination Earthstar familiarization — round 1

Title screen directly identifies Destination Earthstar, copyright 1989 Acclaim / Imagineering. Mapper3, 32K PRG/32K CHR, NTSC debugger. External release identification (USA February1990) is contextual, not hash/revision proof.

Sources consulted: https://gamefaqs.gamespot.com/nes/587226-destination-earthstar/cheats and original manual indexed at https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Destination-Earthstar-Game-Manual.pdf . The manual describes distinct space cockpit and side-scrolling planet/base stages, with a leader at cavern end. Source claims remain hypotheses until tested.

Useful tested route: NES `emulator.input` needs complete `buttons` array and `port` 1/2, releasing with `buttons:[]`; shared `button`/`pressed` examples do not work here (NES-001). Start on port1 accepts game start. During gameplay hold Down+Select on port2 and pulse B three times with releases, then release all: cheat state RAM $38=$39=3 confirmed. Port2 Right+A+Start ($91) invokes a space transition; repeated short pulses may occur during cutscenes and do not independently demonstrate distinct level visits. The sideview handler at F1F? compares port2 mask $89 (A+Up+Right), unlike the published $91 combination; not yet validated independently.

Progression variable $5F (0..7) is supported by main-loop transition and stage initialization consumers. Artificial normal-transition shortcut: import clean actual snapshot, release both ports, patch RAM $5F=desired_stage-1, $18=$41, $3B/$3C=$CD/$FF. Advance 300 frames then continue up to600 bounded frames with right+A. This reached distinct stage3 and stage7 arrival planets and active blue patterned cavern gameplay; captures r001-stage3/7.ppm and r001-visit3/7.ppm. Artificial setup is not proof of natural stage reachability. No ROM edits.

Ending/boss: stage7 cavern reached. F5E9 completion checks bit7 of $03A6; F6C6 uses scroll timer $064A, position $064B, extent $0650 and blockers $0640/$04AA. A bounded ending shortcut is being recorded in r001-ending-patches.json. Final result belongs in scenarios/progress; do not infer an ending from stage number alone.
