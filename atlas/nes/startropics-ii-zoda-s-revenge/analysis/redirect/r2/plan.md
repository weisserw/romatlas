# Redirect 2 on pass-002 after commentary-2

R1-RTS, file $33527. Direct A-window entry scan and neighboring array analysis did not discriminate code from non-code. Revisit with accepted starts and complete source. Check for alternate slot entries, computed or split target construction and forged return stack contracts (including minus one), using actual mapper and indirect consumers. Look beyond adjacent returns for equivalent defeat/exit logic, singleton spacers, alignment or copy contracts. Test whether independently constrained layout or control discriminates the singleton. Stop if only an isolated opcode or incidental values remain, with no discriminating context. Review gameplay shortcuts and other source uncertainties for actionable connected paths.

New milestone shortcut from pause2. Slot 1 alone has nonnegative health ($60 at $0331), flags $81, state $7F, defense $E0 and type 5. Hero nearby. Set $0331 to 1 and attack to test entry at DefeatActor and its successor, inspect room, actor state and subsequent transition. If no contact, inspect gate before any further edit. No assumption that this enemy is a named boss.

hit.log reached B3DC with zero attack slots. Pause2 ended with B already asserted and animation busy ($41=$80). Test release and step down for separation before fresh B from the free animation in hit. Inspect attack slots and signed state. If still gated stop input retries.

fresh.log still shows all four attacks inactive and no health change. Stop input retries. Distinct targeted mechanic test from pause2. B466 STA $70B0,Y in mapped 25 can seed an active attack with existing power 5, mask $80 and height $0F. Use Y=0,4,8 with tracing off to set flags, X, Y to 1,$98,$3C at target 1, restore saved PC/A/Y before stepping. No arbitrary entry at a proposed byte. These stores and $0331=1 are artificial, never classified fetches. Inspect actual contact sequence and result. If blocked by movement or state change, stop.

contact.log stopped on NMI ($FFAE) during second edit without gameplay. Restore pause2, use only the first store for AttackFlags, align target slot 1 ($BF/$CB) to existing attack X/Y $94/$31 via internal RAM patch. Preserve other state and allow normal interrupts.

aligned.roots confirms defeat and B513/B516. PAL prompt in frame, slots 0 and 1 state D0. Test continuation through the visible prompt with A and movement.

after.png clarifies the partial prompt as PAUSE, type 5 has cleared. Distinct terminal route discovered at E3AF onward. $85 bypasses battle result resolution. $0192=0 prevents review-mode reset at CheckTerminalFlags. Test from cliff with $00=$85, $0192=0 via supported transition. Expect script $86 and terminal hold, as distinct from D607. Allow bounded continuations if screen or script advances.

final.log froze at $0904 in [30,28,16,31], same symptom as NES-001. Retry terminal from upper with working cart RAM and $20=1 gate.

ending and book reached script 06 in [30,28,20,31], staff credits visible. At book, $3A..3F=0E 06 9F 3B 3B C0. C03B+3B continues the timed portrait loop. E3 10 seeds $3A and E4 1D repeats each page. Shorten to one remaining, skip long delays by writing 1 to $3C at the specific F1 C0 waits, inspect new C08D continuation and FB stop with normal inputs thereafter.
