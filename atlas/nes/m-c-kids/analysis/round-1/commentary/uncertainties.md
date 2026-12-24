# Commentary uncertainties

The entries between the scene callbacks need independent review in redirect. Compare the bank 1 split targets at $A653 and $A6B0 with the parameter copies and explicit single-return callbacks in bank 13. The unresolved file offsets are $1A040, $1A086, $1A094, $1A0D6–$1A0D7 and $1A15A. Test the hypothesis of extra omitted callback slots against ordering, duplication and the ends of the four-byte presets. The adjacent pair admits a split interpretation.

At $1A346 compare the two empty actor initializers starting at $8337 with split actor tables and the preceding contact tail jump. This gap lies outside the scene initializer group.

Treat $15D4D after the HUD return and $171BA in the camera logic separately. Check the exit paths, alternate entry boundaries and any independent targets before extending the stub interpretation. None of these bytes was classified here.

Actor type numbers and tile classes are selectors, not sprite identities. Naming follows the callback contract. StateA, StateB and TypeParam can be timers, phase bits or links depending on the actor. Zero page temporaries are reused across subsystems. Bank 10 sound command semantics, several property fields and the exact identities of many characters and resources remain open. See the original investigation ledger for reachability limits and the extra stack requirement at $D3CF.
