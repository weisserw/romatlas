# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Skate or Die! (NES, likely US)

ASCII trailer, Ultra title screen and English shop match the [NES manual](https://www.digitpress.com/library/manuals/nes/Skate%20Or%20Die.pdf) pp. 2 and 6. Exact revision unconfirmed. Manual suggests D-pad and A for shop, sign-in before competition, practice or a five-event sequence, and Pete/Eddie/Lester for pool practice. It suggests using Down to advance in the pool. Multiple players and other opponents remain untested. No password required for practice. These were experiment hypotheses.

In [local runs](scenarios.json), Start entered the shop and movement with A selected practice. Up accelerated at the junction, Left steered. The Jam exit led to a foot selection, Lester, and a scrolling alley. Start toggled pause. Event variables $2F then $2D select Race 1, Jam 2, Freestyle 3, High Jump 4 and Pool Joust 5. Competition sequence from $C53D is 3 → 4 → 1 → 2 → 5 → 0. $31=0 takes the replay prompt, $31=2 routes through combined competition results. RAM trials reached scores and a shop return transition. No distinct boss or separate credits state identified in the seven-mode dispatch. Avoid treating the forced final score as a played tournament.

### Release identification and public description

The PRG payload matches US NES-DI-USA by CRC32 423ADA8E and SHA1 5a6f865718f24afc9b1d65fa9a33246481c91970 in the [NES Directory](https://nesdir.github.io/423ADA8E_USA.html). [GameFAQs](https://gamefaqs.gamespot.com/nes/587621-skate-or-die/data) also dates the US NES release to December 1988. [Take On The NES Library](https://takeontheneslibrary.com/finished/175-skate-or-die/) describes how defending successfully for five passes reverses the roles in Pool Joust. This rule is sourced externally and the event itself was visited locally.
