# Round04 corrected reset-clause inference

Input pass004 map/state 8b52b0a89c9843f5e77be799f54811b776afff27b0d6f9ea0d45420b948bf1c0. Current-source readability complete; final editorial pending. Research only; zero accepted bytes.

## R04-Q01 / E316: supported narrow Static Code proposal

Physical [123686,123689), CPU E316, banks [12,13,14,15], bytes4C84FF. Fresh ending-call-reset.json confirms accepted JSR EF98 immediately before candidate and independent E319 wait routine immediately after. This six-byte ending-call/reboot clause has an explained terminal function independent of an actual return. Fresh reset-contract.json confirms FF84 SEI/LDX FF/TXS, PPU disable/waits, APU/video initialization and terminal JMP E212. Its resetting stack pointer discards prior call state; it needs no caller-supplied ordinary RTS frame. boot-continuation.json confirms E212 disables NMI and explicitly maps logical pair6 before banked game services. Candidate itself and FF84/E212 all reside in fixed physical bank15 and introduce no mapper ambiguity.

Fresh ending-terminal.json confirms F022/F026 loops: EF98 has no ordinary return, exactly as previously established. That rules out a *reachable normal return continuation*, not an unreachable fallback/reboot code clause. Prior demand for R03 motion-tail's ordered two-target duplication was an unnecessarily specific proof benchmark. Here ending call + reset initialization contract + independent next entry + exact instruction boundary jointly establish an executable fallback clause. No statement that EF98 returns, that the jump executes, or that natural ending resets is made.

Strongest literal competitor: detached three-byte reset-address template (4C tag + FF84 word). This is logically possible, but the local accepted call/reset clause explains the opcode and target together; no local record/tag reader or parallel template format gives the literal reading comparable independent support. Generic literal possibility cannot veto every statically inferred unentered code clause. No data classification is inferred from missing use.

The reset decoder deliberately includes a few instructions beyond terminal JMP E212 to show raw physical following bytes. Those decodes into already Data/footer are not code proposals; reset contract ends precisely physical131074 after JMP at131071.

## Frontier

E316 ready in principle; footer FFF7 assessed separately next. Other residual primary rejections reviewed with scopes preserved; final combined proposal and opportunity review pending. No terminal exhaustion claim.

## R04-Q01 / FFF7: separately supported standalone reboot trampoline

Physical [131079,131082), CPU FFF7, banks [12,13,14,15], bytes4C84FF. immutable-reset-boundaries.json independently verifies hardware vectors begin FFFA (NMI FF5F/reset FF84/IRQ E173), so candidate ends exactly at the architectural vector boundary. Current-source-proof.json and constants.inc:352 show three independent *single-byte* readers of debug_feature_flags=FFF6: two camera bit5 checks and one sign-gated debug-button entry. Thus the immediately preceding byte has an established data role outside the candidate; no reader consumes a wider tag/pointer record across FFF7. The candidate alone occupies the three-byte gap between that scalar and actual vectors.

This is a complete absolute JMP to the independently established reset entry. reset-contract.json shows that target initializes SP itself and enters boot, so a standalone entry has a coherent reboot contract with no artificial caller-frame premise. The E316 ending/reboot clause independently explains identical bytes as the same reset operation; footer inference is not made from duplication alone. Combining invariant fixed bank15, independent exact vector/scalar boundaries, reset target/stack contract, and matching explained reboot operation supports an unentered reset trampoline. The strongest competitor is a tagged literal reset-pointer record (4C tag plus FF84). That interpretation would explain the encoded address but has no observed or static tag/record reader, repeated metadata stride or other independent format evidence here. Code inference does not require a natural caller or proof of the historical footer-generation purpose. Neither hardware reset nor another vector is claimed to route through FFF7.

Both subclaims are Static, separately reviewable; total proposed6bytes, accepted0. If either fails independent review it can be rejected without rejecting the other. The footer reassessment does not justify classifying the isolated RTS, FF, 1450 or zero: their complete local contracts and concrete alternatives are materially different, as rejection-review.md records.

## Connected and independent continuation review

Reset target continues through existing FFAB setup/JMP E212, then pair6 mapping and already classified boot initialization. It exposes no new unknown instructions or data and changes no classification of footer metadata/vectors. Ending helper's complete timed-panel sequence and F022 terminal loop are already classified and have saved artificial The End evidence. No further unknown continuation is being deferred to a later round.

All remaining exact gaps were inspected in current-source-proof.json against the prior decisive decodes; source-opportunity-triage.json captures the 257 current-source uncertainty/generic mentions and historical dispatcher/audio/geometry questions. Current-source readability has no unreviewed rows/units. Historical lead expansions are verified, not missing current work. Generic record names/action/sound/coordinate meanings do not supply a concrete unknown structural target. Broad progression includes later countries, final room, two final forms and stable The End; stale earlier boss-deferred text is superseded by the later visited final-form scenario. Natural boss defeat remains unclaimed. No unchanged gameplay replay or synthetic PC execution would distinguish the isolated residual roles, so neither was run.

No identified additional promising actionable structural method survives this review; this is a combined READY handoff, not terminal-incomplete exhaustion. Independent disassembly must evaluate the new inference and preserve all earlier views/provenance.
