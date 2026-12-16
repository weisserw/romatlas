# Ghostbusters gameplay familiarization

ROM title observed as GHOSTBUSTERS, English Nintendo license, Activision 1988
credits. Header CNROM/mapper3. Region/revision unconfirmed.
NES manual source (read/search and page screenshots):
https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Ghostbusters-Game-Manual.pdf
Practical hypotheses: Start begins/exits shop; city direction plus A enters
buildings; B shows equipment or money and selects right Ghostbuster in capture.
Road driving, shop purchases, city/building capture, Zuul stairs (22nd floor),
rooftop Gozer and ending are representative systems to visit. A presses climb
stairs. Exact source claims remain untested until runtime. Title/credits confirmed,
initial early Start presses occur during opening sequence and did not yet reach map.

## Confirmed runtime progression (round001)
Correct NES input is full `buttons` list, not shared-protocol button/pressed fields.
Natural Start press reached city. Source-guided edits to city half-resolution
coordinates $6E/$6F let ordinary A+direction building entry initialize road travel.
Shop at [94,14] with A+Up; Zuul [70,62] with A+Up when decimal PK digits $56..59
represent9000. Money digits at $5A..60 least-significant first;20000 enabled route.
Equipment bitfields $36/$37 and trap count$38 participate in entry conditions.
Driving Up accelerates, left/right steer; shop A bought vacuum ($36 bit0 set).
Zuul stairs initialized successfully; $D6 floor>=23 triggers rooftop via normal
main-loop transition. Boss controls A+Right/A sampled. $0669 nonzero selects win
branch, beam animation then ending atframe3475. Ending text confirmed after patch;
this is artificial exploration, not evidence that natural victory was achieved.
