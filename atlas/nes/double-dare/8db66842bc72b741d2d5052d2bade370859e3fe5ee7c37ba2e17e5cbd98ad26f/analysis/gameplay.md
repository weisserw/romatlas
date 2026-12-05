# Gameplay familiarization

The natural 152-frame presentation capture identifies **Double Dare** (GameTek,
Rare/MTV credit, 1988 title copyright). Exact commercial revision remains unknown.
This local mapper-7 ROM is the authority.

Manual sources inspected 2026-12-04:
https://www.digitpress.com/library/manuals/nes/Double%20Dare.pdf
https://www.gamingalexandria.com/highquality/NES/Double%20Dare/Double%20Dare%20-%20Manual.pdf

The manual describes Start for start/pause, directional selection and challenge
speed/angle, A/B for confirmation and throwing. One human team can face the CPU;
two human teams use separate ports. Winning two trivia rounds gives access to a
timed obstacle course; if CPU wins it does not play that course. Obstacles require
positioning, grabbing a flag and passing it to the partner; prizes display at end.
These are sourced experiment hypotheses until observed against this ROM.

Local findings: initial presentation uses RAM $0530/$0531 as elapsed frame counter;
code at CPU $8317 increments it and tests $021b before transitioning via $8102.
A supported artificial shortcut sets $0530/$0531 to $1b,$02 from the clean title
snapshot. RAM $23 selects the bank-0 NMI/state dispatch table at $80c0; investigate
this contract for broad progression instead of long repeated manual play.


## Round001 redirect additions
Primary saved RAM corrects R001-L05: physical choice was accepted (05F1=4), prior attempts stopped during the result path. Source-backed1D=FF patch at initialized substate2 crosses A50C wrap and uses ordinary BBEB/BD87 setup. Separate spaghetti-target SPEED/ANGLE challenge visited, Start accepted and A/right exercised. See analysis/redirect/r001-static-20261204/physical-timer-plan.json and physical-timer-4.png.

Eight obstacle kinds and47nonzero secondary state slots inspected statically. Final-flag-pass producer effects at bank7 A48C..A4B5 support a completion/prize shortcut from an initialized course state. First attempt inherited timeout and fails as win evidence; corrected live timer/056A=0 shows WELL DONE then DOUBLE DARE PRIZES/eight icons. This is synthetic completion; no obstacles actually cleared/prizes earned through play. Exact patches and negative/positive captures are in course-success/course-win artifacts; scenarios.json updated. No ordinary gameplay reachability or full-game compatibility claimed.


## Round002 redirect completion

Round002 redirect representative artificial obstacle0approach/transfer/climb from courseready-4 snapshot:state1->2->3;Up pulsesY192->187,pose27->28;63actual bank7context roots retained. No clear/natural obstacleorder claim. Reuse obstacle-final.snapshot and obstacle-plan/results/fetch-contexts under r002-contracts-20261204;scenarios updated. Existing credits/prize routes retained;no startup replay.
