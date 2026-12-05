# Game familiarization

Local license screen identifies Drac's Night Out, Parker Brothers/Microsmiths, 1991, Reebok branding. SHA-256 and mapper in workspace.json are the revision identity; exact external prototype correspondence unverified.

Sources consulted (2026-12-05):
- https://hiddenpalace.org/Drac%27s_Night_Out_%28Prototype%29 describes an unreleased NES prototype; no download followed.
- https://gamefaqs.gamespot.com/nes/587242-dracs-night-out/faqs/39654 (SubSane, v0.9, 2005). Actionable hypotheses: B jumps, A hypnotizes/activates switches, Select opens status, Start pauses/selects. Five castle rounds alternate with village exploration. First castle begins on floor 30; head left/down. Five drained villagers permit bat form in castle and wolf form in village. Bonus doorways use a three-door selection. Later rounds have more floors. Status shows round/floor/blood/time. These guide claims need runtime confirmation against this image.

Startup capture currently shows license and carriage intro. Input routes and observations are in analysis/round1/rpc.jsonl; captures/snapshots stay local.

Round1 redirect local confirmation: scene10 is a full village map (artificial request8a; scene10.png), not an ending. Both castle/village transformation consumers trigger after source-derived blood03c2>=5 and drain-counter03cc>=5 patches, consuming3 blood;30frame artificial snapshots show D2=1 and timers. Final-round girl contact congratulations screen reached using roomflag0662 bit8, supported player rectangle placement, A edge and cleared PauseFlag03ca. Saved finalroom snapshot had been paused by earlier Start, explaining failed movement/contact trials. Exact local recipes/evidence in analysis/redirect/attempt-001/handoff.md, transform.py and mina-v3.py; natural feeding/progression route remains unproved. No external research or assets added.
