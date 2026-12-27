# Round 1 commentary handoff

Pass-001b is unchanged. Both frozen baselines match current files at SHA-256 977ab7a045afb15f6bf08af6aea864758a350666644f9397a030fca7ac22d57d. [Scope and verification](../commentary/progress.md), [buildable source](../commentary/source/game.asm), [limitations](../commentary/uncertainties.md). All current ranges reviewed. No toolkit issues found. No runtime claims added.

**C1-DECIMAL**. Check physical [0x59A4,0x59AB), CPU $D994–$D99A, fixed slots [0,1,2,3]. ForceUnitsDigit loads #$30 immediately before BNE CountDigit. Even on entry to that load, execution cannot fall through. The CountDigit comparison and subtraction use $D994,Y, $D99C,Y and $D9A4,Y with Y descending from width minus one. The three eight-byte arrays yield 1, 10, 100, 1000, 10000, 100000, 1000000, 10000000. Verify no independent entry then join the low bytes with the following decimal data. Keep this round's static decoding as history. Check the other static islands for similarly impossible incoming edges near data.

**D1-RTS**. Physical [0x0FF9,0x0FFA) unchanged. ResetDefaults begins with the actual stable pad callback ($916F) and ends with the sixth random-state byte. Review split callback or stack targets and layout evidence for the following byte.

If the map changes, preserve the entire previous commentary before preparation. Carry by physical range, adjusting the decimal labels, numeric formatter references and affected units. The construction scripts in analysis are historical and must not be replayed over maintained source.
