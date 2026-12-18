# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions

- Physical 14D54 is targeted explicitly by the carry exit at fixed FD7A. TickCreditActors reads a bank-5 directory and is invoked via FFA0 from that bank. Check the exceptional address addition, terminal page sentinel and preserved return stack independently of whether legitimate selectors can overflow. Evaluate the single-byte RTS contract separately from reachability.
- Inspect 15231, 1C778, 1F6DC and 1F8D8 for redundant exits after other terminators. Compare repeated routine endings before inferring their role. Test 1EE17–18 against the nearby clear-carry contact exits and first schedule offset.
- At 1FAB1 and 1FACC check the two E0 bytes as potential skip prefixes or padding. The normal attribute shift loop cannot fall through its BPL after LSR.
- The high fixed entry slots at 1FFB3–1FFC7 and 1FFCB–1FFCF alternate short JMPs with four EA bytes and a 60. Consider the regular slot layout and fixed entry destinations separately from execution of the tails. Do not treat a possible no-op path as observed.

The source describes many slot states by their motion, lifetime or contact behavior. Exact actor identities, the mounted-state interpretation, the meaning of some script IDs and the internal boundaries of shared record tails remain tentative. In particular, biased indexed loads can have bases inside preceding code. The labels describe their lookup role without treating those instructions as data.

The landing wait branches to an operand in the main instruction view at CPU 8198. Its alternate one-byte ASL interpretation does not change the primary physical mapping. A clean call to AdvanceArea beyond the ten settings records is unsupported even though the terminal comparison is higher.
