## Pass 001 evidence and pending questions

No initial leads in leads.json. Verified routes in [scenarios](../scenarios.json). Numbers after buttons are frame counts, '+' holds simultaneously, '-' releases everything, bracketed segments enable aggregate tracing and name p1/*.json. Each step reasserts the complete port 1 buttons array. Use emulator.start then reset, max_operations 50,000,000 per step and timeout_ms 30000. Named snapshots are session-local. Patches are hex internal RAM via emulator.memory.write, consecutive values comma-separated. Restore the named branch point first. Nothing wrote PRG backing or used register edits. Each sample clears traces, capacity zero, kind Instruction. Deliberately dropped detail, zero aggregate drops across accepted samples. JSON stores summary then physical opcode offset, CPU alias and effective PRG slots per contextual root. No coverage credit for successor-only targets. The initial timed-out trace, initial single-button no-op, and an exploratory interior decode at $C0F3 contributed no classifications. Helpers [RPC](../p1.py) and [sampling](live.py) are local. Replays should use fresh capture names.

### Static pass

MMC1 startup [0,1,30,31]. analysis.pointers offset 262154 count 3 resolved NMI $C0ED, reset $BFE0, IRQ $C12B. The reset path resets MMC1 then jumps to $C093. $C144 selects fixed-high mode and $C12D serializes A+8 into PRG. analysis.discover_context with those slots and $C093/$C0ED/$C12B, use_observed=false max_instructions=512, yielded 25 candidates (all in graph), 10 references and zero diagnostics. The bank-aware [local walk](graph.py) uses the toolkit opcode metadata in [study.py](study.py) and explicit barriers. [Build](build.py) records map.annotate inputs. Historical scripts describe this pass only. In these scripts b is a 16 KiB page. Map views use [2b,2b+1,30,31], or null lower slots for fixed code. Reset copy in every page uses $BFE0 under that page. Only page 0 observed at reset. Fixed code may execute with many lower pairs, retained in sample records. No inferred lower-bank targets on fixed-page calls lacking a page contract.

$C3C6/$C034 advance stacked return by four, so skip inline clear base and count. $C003/$C424 consume stacked call sites, push handler minus one from local words and RTS. The zero-high fallback selects page 3 ($FB+8), then $A300. Page 14 $8000 uses $CB stage bias and $0219,X type with $80 split, 128 slots at $8018. Secondary selector words at 3:$A30C end before stage biases at $A338. Slots with zero entries supply no code seed. $F160 has 16 low-nibble slots. Page 7 $82E1 uses commands F4–FF with carry set. Page 1 $A7C3 is bounded by $A7D9 indexed values, $AC9C by first handler at $ACA2. Audio $8557 instead pulls and jumps to direct addresses in adjacent lists bounded by first handlers $85D4 and $87D8. These dispatch candidates converge on consistent object fields, audio state, script pointers and shared exits. Checked no overlaps, unresolved illegal opcodes or sample starts outside the graph. No case assumes raw pointers prove execution.

$C023 suspends via task records, $C4A2 resumes via stacked PC, and clearing an actor at page 14 $820B prevents resumption past $B8BA. $B8BD has three indexed operand references. Nonzero immediate loads make branches at $B743 and $F3F3 unconditional and a zero load similarly forces $F9CD. Page 1 $8110/$8112 discard the calling return. Neighboring data are protected from linear fallthrough. Additional static entry contracts include fixed JMP service arrays near $C000, $C8E0 and $E830 (including targeted RTS stubs), page 1 stage skip $8496, Y adjustment $8E40/$8EC2, pointer setup $9B32, six-slot OAM loop $A4C2, paired title transfer interpreters on pages 1 and 7, page 3 $BCF9–$BD09 stride-three selectors feeding a common actor initializer and $BDB6 actor proximity logic, page 14 $84A4 save/override/restore and fixed PPU shadow writes $C510/$C51E and $E0D8. Static entries establish contracts only. Mixed runs retain Static provenance. Sampled starts are counted independently.

Examined code gaps, direct operand references, repeated layouts, long valid opcode runs and potential call or I/O signatures. Intervening code such as $A4C2 was separated. Large PRG data spans include audio streams, relative sprite records, repeated page layouts, graphics and script mixtures. Generic data identifies non-code only. Page 1 $BF34 contains seventeen counted credits fitting $BF2D group counts. No tile-level or complete resource schema assumed. NMI, reset and IRQ copies share fixed trailer bytes. See region evidence for boundaries.

### Redirect handoff

41 bytes in 18 half-open physical gaps, all listed below. First inspect page 1 $8000–$8028 across the 3-byte service slots, null JMPs and repeated RTS/FFFF groups. Resolve stub versus template data separately, including whether the repeated FF pairs are independent data. Other isolated $60 bytes have both plausible fallback returns and table or alignment interpretations. Compare $A147 selector domain for its last pair, the final delimited record near $A120, the page 7 title script boundary and fixed branch exits near $F4A3/$F4DC. Apply the same contract tests as targeted stub returns, without requiring execution. No substantial routine body or live input lead remains evident in these gaps. Boss trials established the stage-specific trigger but not a sustained encounter. Revisit only with matching room/actor initialization. Credits reached artificially over corrupt backgrounds. Sample gains and failed trials are in scenarios.json. The obvious normal menu alternative and multiple later map transfers added no evidence in these gaps.

    004019-00401c 4c0000
    00401f-004031 6060604c000060ffff60ffff60ffff60ffff
    004e4f-004e50 60
    005039-00503a 60
    006130-006131 60
    006167-006169 6060
    0063a7-0063a8 60
    00733c-00733d 60
    01c76c-01c76d 60
    03c849-03c84a 60
    03e0e7-03e0e8 60
    03e119-03e11a 60
    03e880-03e881 60
    03f164-03f165 60
    03f457-03f458 60
    03f466-03f467 60
    03f4b3-03f4b5 3860
    03f4ec-03f4ef a90060

[Checkpoint](../pass-001-verification.json) verified byte identical, internal map.validate succeeded, map.save analysis/state.json, map.export maps/current.json, run.py checkpoint pass-001. Map SHA-256 51346c30b08a1d53c41cc2b03829761504c795a83ca3a5d1565199399e43afb3, input SHA-256 329f7ded1cdbbea272acbec63d25d40dd314f96130db9690f78e62c38093b872. Two nonblocking NES protocol discrepancies [NES-01 and NES-02](../toolkit-issues.md), controller array and discovery budget. Incomplete, hand off to full-source commentary and redirect.
