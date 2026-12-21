## Round 6 — pass-006 disassembly

ROM classification: 100.00% (786448 / 786448 bytes classified; 0 bytes unknown).

The user's round 6 exception permits Manual generic Data only for the following five single-byte gaps. The loaded state matched pass-005 and current.json, and the computed physical complement matched the authorized list exactly before annotation. Each $60 could be a native return or a detached byte. Its meaning and code versus data status remain unproven. CPU aliases assume the indicated PRG bank at $A000.

|File offset|Hex|Length|PRG|Alias|Prior ambiguity|
|---:|---|---:|---:|---|---|
|297884|48B9C|1|36|AB8C|TurnBeforeScript exits earlier or tail calls. No independent suffix entry was established.|
|385305|5E119|1|47|A109|The camera branch skips this suffix after ReplaceScript. Similar setups omit it.|
|492206|782AE|1|60|A29E|The tens packet and wrapper already account for the transfer and return path.|
|492221|782BD|1|60|A2AD|The repeated ones suffix fits both copied residue and a redundant return.|
|495095|78DF7|1|60|ADE7|The overlapping script dispatch into packed graphics leaves both a detached byte and a callback possible.|

Evidence-backed coverage remains 786443 bytes, comprising 29329 Observed code, 91442 Static code and 665672 Static data. The five Manual fallbacks bring data to 665677 bytes. IDs 6224–6228 carry zero confidence, no label and no execution view. All 6223 earlier regions matched pass-005 exactly. The 6228 current regions partition the image without gaps or overlaps. No new gameplay, reachability claims, research or lead changes.

Store validation, save, export and checkpoint map validation passed. The fresh pass-006 rebuild matched input/game.nes byte for byte. State, current and checkpoint maps share SHA256 65e681b009c4fd63b84165b6b8f81bf427950a605b727dc55c4ca6db109a6ff5.

[Per-bank counts](counts.md) · [Application log](apply.log) · [Verification](../pass-006-verification.json) · [Prior assessment](../terminal-handoff.md) · [NES-01](../toolkit-issues.md) remains nonblocking.
