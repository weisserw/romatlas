# Round2 commentary scope

Map: pass-002-reviewed, SHA256 105ac5cc9aa2e56e8fd6b1f165fd28f884bf7f7229fad7ea379d71cd5a4f7e32. ROM: 163856 bytes. Classified: 52177 (10209 Code, 9200 Data, 32768 CHR); Unknown: 111679. Source readability covers all 200 classified regions plus 105 unknown scaffold intervals. Classification remains 31.84%, independently of this completed source-readability pass.

Prior commentary is preserved ENTIRE at analysis/round-2/commentary, including source/assets, frozen baseline/before, verification, review, reading copies and prose. Fresh preparation used the current map/state; 58 unchanged classified intervals carried sound source edits by physical bounds. Changed unknown intervals received fresh boundary notes; stale dependency claims were revised. No stale assembly was copied over changed structural intervals.

Full source inspection covered startup/NMI, replicated reset/mapper/stack trampolines, actor allocation/dispatch/motion/contact/timers, display selection, stage handler families and state machines, sprite renderers, background column parser and PPU writer/run-stream loader, audio record initialization/command parser/APU output/envelopes/vibrato/priority, controller sampling/filtering, all data structures, generic containers and CHR. Source has 184 described routine/control-flow entries and review has 264 compact units, retaining old review credit. Additional branch targets use enclosing-routine and condition/loop names. RAM symbols describe established mechanical roles; unrelated bytes remain address-based.

Unknown scenes/assets and unresolved selector/layout domains are explained in commentary/uncertainties.md. No classified range remains deferred. Final editorial acceptance stays pending; audit was not invoked.
