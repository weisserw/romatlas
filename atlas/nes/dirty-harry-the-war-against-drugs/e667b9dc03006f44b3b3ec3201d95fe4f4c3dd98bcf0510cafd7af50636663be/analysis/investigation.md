# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R001-PW — Supported password RAM shortcut
Source hypotheses MISTY/BIRD in gameplay.md. Password menu durable snapshot at frame1144, context [28,29,30,31]. Up one frame/release one changes display AAAAA to BAAAA and RAM $0625 from1 to2; $0625..$0629 initially [1,1,1,1,1]. This supports one-based alphabet encoding. Patched $0625..$0629=[13,9,19,20,25] (MISTY), Start3/release270 bounded transition underway. Artificial execution explicitly distinguished from natural input route. A right/up sequence with one-frame gaps did not alter second character (menu repeat cooldown $0531=7); avoid repeating ineffective short taps.

## R001-PCM — Signed sample banks candidate
Banks16–27 show continuous small signed sample values (7,509–8,147 of 8,192 bytes per bank in signed ±31), smoothly varying sequences, essentially no RTS/JMP bytes and no conflicting discovered code. Bounded consumer search found physical $3fe5c STA $4011 preceded by LDA ($e6),Y; ADC #$80; LSR, directly supporting signed PCM-to-DAC conversion. Decode consumer to establish banking/bounds before classifying these as data; no claim of original encoding generator. Uniform regions elsewhere will be localized, not whole-gap inferred.

## Round001 consolidated result

ROM classification: 77.46% (304607 / 393232 bytes classified; 88625 bytes unknown).

Accepted broad instruction batch14,405 bytes plus91 direct-call root contexts yielding1,607 additional Static bytes. No competing instruction alignment conflicts. Each source JSR target preserves effective pre-call banks; call-return bank propagation was not assumed. Discovery stops at calls and mapper-affecting operations, protecting inline payloads.

Data:16-byte iNES header,131,072-byte CHR pattern backing; six full physical banks0–3,10–11 contain1,638 five-byte records each with first field always multiple4 and a two-FF trailer. Strong repeated-field constraints support non-code; no exact metatile consumer/layout semantics asserted. Twelve signed sample-shaped banks16–27 supported by DAC consumer at$3fe4e..$3fe92 and characteristic distributions; exact sound clip endpoints and skipped bank tails remain unspecified. Other maximal uniform runs of at least32 bytes were classified only where they do not overlap code, with immediate boundary inspection; no fill-purpose claim.

Broad gameplay final: levels1,2,3 visited; island building up-input attempt did not transition. Boss/ending deferred because scheduler/room trigger prerequisite unresolved; do not patch arbitrary stage3 or jump into a task with unknown stack. This is a nonterminal easy-gain handoff to redirect, not a claim that remaining candidates lack productive methods.

Verification: maps/pass-001.json validated, generated/pass-001 rebuilt byte-identically, input hash unchanged. Counts/unknown complement and per-bank appendix in progress.md; source readability review pending commentary.

## Round002 disassembly — complete single pass, ROM incomplete

ROM classification: 99.42% (390939 / 393232 bytes classified; 2293 bytes unknown).

Accepted86,267 proposal unknown bytes (25,908 code,60,359 noncode), plus65 supplemental unknown bytes (47 code,18 data). Corrected1 existing Static BRK byte to Data. Internal kinds:41,966 Code;217,727 Data;131,072 Image;174 Text. No proposal overlap/double count; net86,332 previously unknown bytes. Independent structural review, decoder/context identity audit, inline barriers, event consumer/sentinel correction and generic noncode rationale: [review](disassembly-round-002/structural-review.md), [decode results](disassembly-round-002/decode-review.json). All11,278 proposed instructions matched exact widths/text/physical context. Supplemental18 artificial actual roots plus1 Static successor; no natural reachability inference.

Accepted all sized proposal subsets after review. Excluded unsupported evidence: invalid constant-bank sound graphs and wrong-bank stale-task frozen shortcut; no wrong-bank roots annotated. Retained112 intervals/2,293 bytes with materially ambiguous small code/data boundaries, isolated returns/veneers and mixed fragments. Exact banked residual/counts in disassembly-round-002/counts.json. No supported ordinary continuation deferred outside this reviewed batch; indirect/mapper/inline barriers retained. R001 ready lead outcomes saved in leads.json.

Reused recorded external stages0/1/2, three interior routes, corrected rooftop opponent and targeted negative health/contact experiment; no unchanged long replay. Ending remains unvisited, unsupported stage2→3 not attempted. Existing gameplay/scenarios provenance retained. This is a productive easy-gain stop, not terminal exhaustion.

map.validate ok; maps/current.json = analysis/state.json = maps/pass-002.json SHA256 `4a8b85574fd5235ad0916511b79baf5588297f88f710147202a293da9dfd84bd`. Fresh generated/pass-002 rebuild byte_identical=true, ok=true (analysis/pass-002-verification.json). ROM SHA256 unchanged `e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be`. Prior commentary/source untouched; new full current-source readability is pending separate commentary phase. Toolkit: no new toolkit issues found; existing NES-001 unchanged, no blocker (toolkit-issues.md). No toolkit edits, archive, publication, cleanup or agents. Disk29GiB free at review; evidence retained.

| Bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4612 | 3499 | 81 |
| PRG07 | 4564 | 3620 | 8 |
| PRG08 | 5181 | 2950 | 61 |
| PRG09 | 5417 | 2732 | 43 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6998 | 2 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7061 | 601 | 530 |
| PRG30 | 6843 | 889 | 460 |
| PRG31 | 6041 | 1043 | 1108 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Disassembly round003 — single pass complete, ROM incomplete

ROM classification: 100.00% (393215 / 393232 bytes classified; 17 bytes unknown).

Accepted all2276 reviewed unknown proposal bytes:1515 Static Code/761 Static Data. Corrected21 old Code→Data world-action bytes and2 old Data→Code BPL displacement/RTS bytes. Internal kinds{'Data': 218507, 'Code': 43462, 'Unknown': 17, 'Text': 174, 'Image': 131072}. Fresh718-node exact decode, primary stack/mapper/finite-domain/boundary/noncode review at [structural review](disassembly-round-003/structural-review.md). No supplemental unsupported expansion.17unknown bytes/9fragments retain material code/data ambiguity; productive handoff, not terminal exhaustion.

map.validate ok, map/state/pass003 equal SHA2560f20e46fcfab8fae9797b3302c47533e7162f9244049b765fa1a9067552fe424; fresh generated/pass-003 byte-identical rebuild true (pass-003-verification.json). Input unchanged; prior commentary source unchanged SHA25683406a1b7a53bc95bf3f5b9f6017fdef71ec0f8fe627ea598b84d888cd57c846. Full new current-source commentary is pending, final editorial acceptance pending. Reused broad gameplay evidence; ending unvisited/no useful new recipe. Three R002 leads verified; historical rejections preserved. No new toolkit issues found; existing confirmed NES-001 documentation/input-validation issue unchanged, no blocker ([report](toolkit-issues.md)). No toolkit edits, cleanup, deletion, publication/archive or spawning. All serve processes stopped.

| Bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4692 | 3500 | 0 |
| PRG07 | 4570 | 3622 | 0 |
| PRG08 | 5238 | 2951 | 3 |
| PRG09 | 5447 | 2745 | 0 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6999 | 1 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7531 | 654 | 7 |
| PRG30 | 7102 | 1087 | 3 |
| PRG31 | 6635 | 1554 | 3 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Disassembly round004 complete

ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown).

Accepted4StaticCode bytes after independent combined-v2 review: EEFA retained case loopback3 and A1E3 bounded return-island center1; no observed/natural-entry claim. Code43466, Data218507, Text174, Image131072.13Unknown/7fragments remain. Rejection history preserved; no additional actionable connected continuation. Reused artificial terminal graphics/PCM sentinel/inventory Start/cinematic restart evidence; natural victory/full audio deferred. Full current-source commentary for new4bytes and final editorial audit pending; previous source preserved. Validation/checkpointpass004 byte_identical=true/ok=true. See disassembly-round-004/structural-review.md,counts.json,verification.json; handoff-disassembly-round-004.md. No new toolkit issues found; existingNES-001 unchanged/nonblocking (toolkit-issues.md). All ownedservers stopped; no toolkit edit, replay, cleanup or publication.

| Bank | Code | Noncode | Unknown |
| --- | ---: | ---: | ---: |
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4692 | 3500 | 0 |
| PRG07 | 4570 | 3622 | 0 |
| PRG08 | 5238 | 2951 | 3 |
| PRG09 | 5447 | 2745 | 0 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6999 | 1 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7532 | 654 | 6 |
| PRG30 | 7102 | 1087 | 3 |
| PRG31 | 6638 | 1554 | 0 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Redirect round004 outcome
`analysis/redirect/round004-final-role-review/`: retrieved primary windows/controls, reassessed retained epilogues and splitBA95Data. New concrete zero-writer-to-index0 inference fails because C058 alignment falls through C06A/newYield, replacing continuation; negative scope localized. No supported proposal or surviving productive method. Terminal incomplete recommended pending coordinator primary inspection: `analysis/handoff-redirect-round-004.md`, mandatory `rejection-review.md`. Input ROM/map/state/source unchanged; exact13bytes/7fragments. No runtime started; all writes finished.
