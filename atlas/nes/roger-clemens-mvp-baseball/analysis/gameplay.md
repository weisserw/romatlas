# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 — Roger Clemens' MVP Baseball, USA NES

Title and 1991 LJN notice confirmed on screen. Coordinator matched payload SHA1
to https://nesdir.github.io/018A8699_USA.html and CRC to
https://nescartdb.com/profile/view/719/roger-clemens-mvp-baseball .
Exact revision unconfirmed. US manual references
https://www.digitpress.com/library/manuals/nes/Roger%20Clemens%27%20MVP%20Baseball.pdf#page=8
and https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Roger-Clemens-MVP-Baseball-Game-Manual.pdf#page=15
suggest seasonal passwords, Up/Down editing, A submission and A to pitch.
Locally Start after pitcher animation opens mode selection. A advances, wait
for fade before moving. Down from exhibition selects season, Up wraps to
password. Tested editing and invalid submission. Choose different teams, Start
on pitching roster, B or appropriate confirmation to finish lineup. Flags stay
up until $0717/18 countdown expires. Timed A near pitch and Right+A reached a
ball in play, no precise timing rule inferred. See scenarios.json for tested
routes including artificial postseason and World Champs. No verified password,
player pitching control, manual full season or separate credits claim.

## R2 — Staff credits

[Title shortcut](redirect/r2-credits/review.md) verified from ROM and ordinary inputs. After the pitcher animation release A, A, B, B, Up, Down, Select individually. A held while typing skipped the first page. Supersedes the earlier credits uncertainty. The final score route to the same printer is static only.
