# Gameplay research — Flight of the Intruder, likely USA

ROM-local licensing strings identify Flight of the Intruder/Mindscape; exact commercial revision not independently identified. Mapper 2, 128 KiB PRG, CHR RAM.

Source: https://www.world-of-nintendo.com/manuals/nes/flight_of_the_intruder.shtml (NES manual transcription, consulted 2026-12-10). External instructions are experiment hypotheses, not classification evidence.

The manual describes twelve missions, each with multiple waypoints. Map: Select can change available waypoints; A/Start enters. Takeoff: hold Left to reach full thrust; A toggles hook, B gear. F-4 cockpit: arrows steer, A fires, Select changes weapon, B+Up/Down changes thrust. A-6 rear view: A rockets, B selected bombs/missiles, Select changes ordnance. Start pauses outside map. Landing uses Left/Right thrust, gear/hook and gentle touchdown. Later missions include night bombing and a mission focused on landing; final missions target Nam Dinh/Hanoi. These routes remain unconfirmed locally until scenario results say otherwise.

Local boot: licensing text slowly reveals at 60–180 frames. Durable snapshot `analysis/pass-001/title-snapshot.json` is at frame 180, despite its name still licensing rather than title.

## Round3 local carrier-side transition investigation
Source-backed finite bank0 event window A35D/A3B1 was tested from the saved corrected deck snapshot, independently of earlier mode/pair-only landing attempts. Exact local recipe and720-frame artificial route: analysis/redirect/round3-20261211-residual/approach-plan.json and approach-result.json. Actual target/countdown initialization, control drain and A357/9FD2 transition reached coherent cockpit responding to steering/firing. This clarifies a carrier-side transition without identifying it as incoming landing; no natural landing or game win is claimed. Other windows select already supported event/resources; no new residual structure or credible complete incoming-landing state contract emerged. Preserve earlier external guide hypotheses and scenario limitations.
