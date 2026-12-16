# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source handoff

Reviewed all 50 pass-001 scaffold entries and 394 units, covering file offsets 0 through 24591. Unit lengths and source labels were checked against [game.asm](source/game.asm). This includes the header, both fixed PRG banks, their CPU mirrors, and both pattern halves of CHR 0. No deferred ranges or known current-source readability gaps. Editorial audit remains pending for final acceptance.

The source has 835 labels and 383 named values. Routine and branch names connect the foreground and NMI, team selection, physics, power item, rope effects, PPU streams, scoring and four-part audio. The 40 command, 16 direction, three ring, 38 script and interrupt vector entries use symbolic words. Direct memory operands have symbols. Local numeric immediates remain for arithmetic, dimensions and individual tile or display coordinates. See [limitations](uncertainties.md) for uncertain interpretations. No incoming or new structural lead IDs.

The [fresh verification](verification.json) rebuilt all 24592 bytes identically, SHA-256 b971b9c5d052dd53d1dca73370c36c4247050ed18a1d7ffb41c3bd047f3107f7. [Reading copy](reading-after.asm) refreshed from the verified source. Both frozen map/state hashes match the working files. No toolkit issues found. The round-one local editing helper under analysis records the original batch only and is not a maintenance command for subsequent source revisions.

## Final editorial acceptance after r1-roster

[Editorial review](editorial-audit.md) completed on the unchanged pass-001 baseline. The updated listing contains 836 labels. All 394 units have checked physical starts and source references. The [audit](audit.json) accepted all 50 regions, refreshed the reading copy and rebuilt the full image byte-identically. Source SHA-256 4183864637873288d8b0cdf6186c7da70b73af1682db1522a1837284e063d6a8. The earlier round-one handoff is retained as history. No pending editorial ranges or new structural questions.
