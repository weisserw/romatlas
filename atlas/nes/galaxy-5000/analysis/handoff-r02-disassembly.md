# Round02 disassembly handoff

Exactly one disassembly pass is complete; ROM classification remains **incomplete**.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The displayed percentage rounds up; five bytes still lack a discriminating code-versus-data contract. Exact fraction is99.9980927678%. New accepted batch:64995bytes=11652Code+53343Data, all Static. Total classified Code31638; Observed execution coverage is unchanged and remains a separate claim. Input checkpoint r01-disassembly-final; output fresh r02-disassembly-final.

Accepted independently reviewed R01-R3–R01-R19 in full, after checking whole-batch fresh decoding/instruction endpoints, immutable ROM agreement, physical nonoverlap, bank contexts, direct-control/data barriers and independent role contracts. Primary static graphs and complete-page data evidence were reused; no redundant graph/gameplay runs. Code acceptance is based on meaningful dispatch/record/MMIO/stack/mapper contracts, not valid decoding alone; generic Data follows practical reference/consumer/neighbor and positive-pattern inspection, without inventing whole payload schemas. Review and localized qualifications: [r02/review-findings.md](r02/review-findings.md). Mechanical full evidence: [r02/independent-structural-checks.json](r02/independent-structural-checks.json). Annotation results: r02/annotation-log.json.

Substantive independent correction: automatic race-data-review references FB5D/FB60 read8829/882A after pair6/7 selection and therefore do not support race pair8/9 prefix. Menu8000/8001 writes are MMC3 operations, not ROM consumers. Excluded these address-only matches from role evidence. Independently positive palette/grid/payload patterns and genuine references still support both generic Data ranges. Fixed-wrapper annotation views split after explicit switches, with null lower slots at conditional merges or unknown caller context; physical fixed14/15 identities remain exact. No arbitrary proposed-range ceiling, widened gap or unsupported Observed claim.

Exact residual singletons, all still Unknown:

| Physical | CPU | Context | Ambiguity |
|---|---|---|---|
| $00C0F | $8BFF | [0,1,14,15] | TYA versus scalar/padding between independently bounded formats |
| $17A1D | $BA0D | [10,11,14,15] | unreferenced RTS versus scalar/padding before ordered data |
| $17BF1 | $BBE1 | [10,11,14,15] | middle RTS in three-return run, independent entry unresolved |
| $1B0C7 | $B0B7 | [12,13,14,15] | extra RTS after nonfallthrough text loop |
| $1BB2F | $BB1F | [12,13,14,15] | extra RTS after supported nametable-clear return |

Independently reassessed unchanged primary neighborhoods and complete direct graphs after combined acceptance; no new concrete discriminating entry/format fact found. Reuse [redirect/r01-sound-policy-20261212/residual-rejection-review.md](redirect/r01-sound-policy-20261212/residual-rejection-review.md) and residual-primary-evidence.json. Bare opcode, arbitrary-PC execution and adjacent Data do not distinguish these roles. This handoff does not start redirect or assert terminal exhaustion before current-source commentary/coordinator review.

Internal analysis/state.json saved; maps/current.json exported and validated. Fresh [r02-disassembly-final-verification.json](r02-disassembly-final-verification.json) confirms byte_identical=true. Map/checkpoint SHA256 c828dfcb992236dfdf45c0c2b09cddbd387ee972dd7c302894259bda7ed7cd78; map maps/r02-disassembly-final.json; generated assembly generated/r02-disassembly-final. ROM SHA256 unchanged9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e. Counts/perbank in r02/classification-counts.json and r02/per-bank.md; lead outcomes/statuses in leads.json; round/phase/counts/verification persisted in progress.md and investigation.md. R01-R1/R2 research placeholders superseded by exact accepted batch and saved clean-ending/PlanetX evidence; final credits/PlanetX completion still unresolved.

Existing commentary/source/game.asm and symbols.inc are unchanged; preserved hashes in r02/preserved-input-hashes.json. The r01 commentary gate covers old accepted code only. Next phase must carry its explanations forward into full current-source commentary for the r02 map, including new routines/data and five Unknown notes. Do not regenerate over or discard the existing commentary without preserving/carrying it forward. Editorial audit remains separate and pending.

Prior broad gameplay includes Mercury, Neptune4, Pluto4, cheated ending and clean/high-score artificial ending into PlanetX with550fetch contexts and representative controls. Saved snapshots/routes/scenarios remain valid; no unchanged replay needed for singleton roles. Natural reachability, terminal credits and whole-game compatibility not claimed. Deferred work: current-source commentary, then evidence-policy review of the five singleton roles and any newly surfaced concrete consumer/entry constraints; do not blindly relaunch exhausted runtime scans.

Toolkit issue [toolkit-issues.md](toolkit-issues.md): existing nonblocking NES-R01-01 input-schema documentation mismatch, no new toolkit issues found. Toolkit untouched. Disk24GiB free; scratch inspected; no cleanup/deletion, archive or publication. No live RPC/server/job or pending write remains. No subsequent phase started.
