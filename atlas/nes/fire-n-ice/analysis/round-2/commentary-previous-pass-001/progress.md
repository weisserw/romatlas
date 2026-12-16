# Round1 current-source commentary

Phase active, final consistency/coverage work. Input maps/pass-001.json equals maps/current.json; baseline source and state frozen at preparation. All7587 classified instruction fragments across PRG0/1/6/8/10/15 read in physical order and covered by249 meaningful named routine/control units in source/game.asm. Authored source provenance: analysis/round1/commentary/units.tsv (manual mechanical summaries), labels.json and noncode-notes.json. No classification changes.

Applied958 bank-resolved labels,1243 symbolic direct-control operands,144 initial RAM storage names,120 mode-local cinema fields and8 game object fields; shared hardware symbols distinguish mapper writes from CPU ROM reads. Task-record indexed fields use dedicated aliases rather than PPU shadow names. Coalesced7440 per-instruction boilerplate boundaries into readable code runs while preserving physical build order. All185 non-code scaffold intervals now have explanatory data/CHR/unknown notes using preserved bounded generic-bank inspection. Unknown gaps retain raw bytes and do not imply fallthrough.

Verification after major batches: initial135 units0f6cb9a2… true; symbol batch6ec26a25… true; boundaries8add1093… true; compacted source0fa6f3e5… true; cinema local symbols5297e727… true. All exact reports are superseded by the final verification to follow. Current small object-field/phase-constant consistency edits not yet final verified.

Remaining concrete tasks: complete source consistency/coverage checks, populate reviewed scaffold/unit locations without altering scaffold, write focused uncertainty/redirect notes, fresh final verify and reading-after refresh, compact handoff. No current-source-complete or redirect-ready claim yet. Final editorial_audit remains pending for coordinator acceptance.

## Completed current-source gate

All7772 scaffold entries reviewed with source locations;7587 code fragments are grouped into249 coherent units, and all185 non-code/unknown boundaries have notes. No pending readability range. Coverage/source provenance in analysis/round1/commentary/readability-coverage.json and unit-catalog.json. Fresh verify ok=true/byte_identical=true at source SHA256c0a08298999bd3ca879403d215a6adc8f0d79585e9cee54d17212d69b58e5c57; reading-after refreshed afterward. Final report retained as analysis/round1/commentary/final-verification.json. Final editorial_audit remains pending; no audit run.

Classification unchanged224919/262160 (85.79%),37241unknown. Map/state and frozen commentary baseline retain exact pass-001 hash70f713ae…. Final compact handoff analysis/round1/commentary-handoff.md; uncertainty questions commentary/uncertainties.md. Existing toolkit NES-001 remains with workaround, no new findings or blockers. Next phase may be redirect after coordinator acceptance; no archive/publication/deletion.
