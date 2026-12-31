# Retained fallback conclusions

## D3 pass-003 handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes three manual fallback bytes. Evidence-backed coverage remains 262,157 bytes (37,411 code and 224,746 data including header and CHR). Mapped data totals 224,749 bytes. All 1,142 original regions are unchanged. The other three annotations document the exception.

The user explicitly authorized this batch to waive structural proof only for the exact remaining physical ranges `[[82816,1],[82837,1],[83203,1]]` (decimal offset and length including header). Rechecking the internal complement against [pass-002](../maps/pass-002.json) before editing confirmed exactly these three singletons, below the ten-byte limit. Each could be an empty RTS stub or a separator. [R2 review](redirect/r2/review.md) remains valid. Added unlabeled generic Data via map.annotate, Manual provenance, confidence 0, meaning unknown. No code, execution or padding inference follows.

|Region|File offset|Length|CPU alias in PRG [0,1,10,11]|Remaining ambiguity|
|---|---|---|---|---|
|1143|$14380|1|$C370|The proposed 20-byte stride fails at the third handler.|
|1144|$14395|1|$C385|Both upper selectors target $C384. A fourth handler is unproven.|
|1145|$14503|1|$C4F3|Both F2 arguments use $C4F2. The directory begins at $C4F4.|

[Lead history](leads.json) unchanged. R1-01 through R1-03 remain verified and R2 supplied no ready leads. No new research or gameplay. [Prior routes](scenarios.json) retain 5,444 sampled starts including 4,267 natural. Observed provenance remains 10,473 bytes.

Internal validation and export validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match SHA-256 `c1b4ba5897daef99ed0840fb553d2c0027468d55d4867b0035ed2159783739c3`. [Rebuild](pass-003-verification.json) byte-identical to unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB. D3 complete under the user exception. Current-source commentary and editorial review for pass-003 remain separate.

