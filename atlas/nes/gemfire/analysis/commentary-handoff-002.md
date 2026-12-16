# Round 2 commentary handoff

Current-source readability complete for pass-002-classified: all7541Code and357582Data/Image bytes; explicit notes for159181unknown bytes. All866scaffold entries and379meaningful units reviewed. No readability gaps/deferred ranges; final editorial audit remains pending. Whole-ROM classification remains365123/524304 (69.64%), incomplete.

[Source](../commentary/source/game.asm),[reading copy](../commentary/reading-after.asm),[inventory](../commentary/review.json),[verification](../commentary/verification.json),[scope](../commentary/progress.md),[questions](../commentary/uncertainties.md). Entire previous commentary preserved under [round2 history](round-2/commentary/); new frozen before/map/state correspond to pass-002-classified. Nine unchanged code blocks/1243bytes and34prior units carried by exact physical bounds, affected meanings refreshed.

Examples: named VM frame/dispatch/local/memory/control/arithmetic machinery;47native32target-prefix operations; compiler call bridges/bitfields; BIOS argument/return/service producers; audio scheduling/routing/envelopes,57music and64instrument records;336text fragments,99VMrecords and5frameheaders. Corrected stale reset/audio bank claims and identified software SP/overflow guard. No invented game identities or selector-domain claims.

Fresh byte-identical verify passed; source SHA256 bdf652b7fe336b237889e576a190fa22f769a50b3b913add5b956138b13e9fe0; original ROM SHA256 b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811. Reading refreshed afterward; map/state match frozen preparation hashes. No final audit, toolkit/ROM changes or publication.

Redirect: prioritize CopyWithTemporaryBank F098/caller VM C08F and helper C291 to derive specific RAM6000 upload-source arguments; trace service27 callback arguments; use named VM handlers for independent lower-bank entry contracts. Reassess residual selector/audio/inline boundaries under exact views, not a whole-gap sweep. Detailed physical identities and bounded checks in uncertainties.md. Existing mapper5 execution blocker persists; no gameplay exhaustion or terminal assessment.

[Toolkit report](toolkit-issues.md): one missing feature (MMC5 debugger),zero confirmed bugs,zero suspected bugs; no new issues during commentary. Structural classification, static reachability, readability and final editorial gates remain separate.
