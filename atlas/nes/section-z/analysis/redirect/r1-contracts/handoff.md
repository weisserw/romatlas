# Round 1 redirect · pass-001 · ready for disassembly

[Plan](plan.md) · [primary findings and split review](evidence.md) · [lead records](../../leads.json) · [input](../../../commentary/handoff.md) · [pass counts](../../pass1/stats.md) · [toolkit report](../../toolkit-issues.md)

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

Input map SHA-256 4a7556edb12dc84abf2226231b41588289cb122c6d38417f34ccd68e6d14834c. No edits to input, map, source, state or traces. 26,918 Code, 104,163 non-code, 6,270 observed code bytes. No new acceptances. NES-01 remains one confirmed input protocol bug with buttons-array workaround. No blockers, suspected bugs or missing features recorded. 21 GiB free and 6.4 MiB scratch.

Review C1-Stack ($1F553–1F577 Data to Static Code), P1-Tail.Display ($1F00F unknown to Static Data), R1-Font (complete last glyph at $1E158). One possible new byte. The exact remaining unknowns if accepted are $19F09, $1C018, $1EFFB–1EFFE. Their [evidence review](evidence.md#rejection-review-and-residuals) separates alternate stub, parameter and non-code claims. No actionable experiment left on those premises. Reuse this review if unchanged. Continue via disassembly, full current-source commentary and redirect.
