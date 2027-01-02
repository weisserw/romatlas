# D1 handoff

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

Incomplete. [Verified pass-001](pass-001-verification.json) matches [map](../maps/pass-001.json) and analysis/state.json. 43,788 code bytes, 218,353 non-code, 8,213 observed instruction bytes including 2,379 edited-only. No incoming lead IDs. [Progress](progress.md) lists ten gaps, outcomes, bank counts and SHA-256. [Investigation](investigation.md) documents dispatch, bank switches and unresolved RTS and cursor cases for redirect. [Scenarios](scenarios.json) cover solo, CPU, second player, edited round 80 and final title animation. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Commentary should review the entire source including paired banks, data records and artificial-only paths. For local analysis, import analysis/d1/cfg.py from workspace root with analysis/d1 on sys.path. Its indices are PRG-relative. Add 16 for file offsets. Do not replay build.py on current state. Use map.load. The next phase must retain physical slot views and preserve the in-stream arguments after JSR $C043 or $C89C.
