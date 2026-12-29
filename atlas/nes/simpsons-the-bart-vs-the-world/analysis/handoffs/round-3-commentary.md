# Round 3 commentary handoff

Input: maps/pass-006.json. The map and classification are unchanged.

## Result
Complete. 8,072 regions and 4,367 routine units, none pending. `editorial_audit` is pending. Byte identity verified, reading copy
refreshed, `naming_issue()` clean, all source locations valid.

All corrections of L017 are applied. All 21 banks with hand-written notes were read again beside the code: 5,709 names and notes, about
308 corrected, and 288 purpose lines, about 25 corrected. Wrong generated texts were corrected in the generator. The ledger per bank is
in commentary/progress.md.

## Self-test
`python3 -B sample.py SEED N` in analysis/tools/commentary. Seed 20261229, 70 items: 0 wrong claims. Seed 77003, 80 items: 0 wrong
claims. The worker checked its own work, and three wrong claims were found after the full pass outside both samples
(see commentary/progress.md). An independent sample with another seed is advisable.

## For the audit
- Room and picture descriptions were not compared with the pictures again.
- Many short units have only a generated summary, and small tables are described from their reader and values.

## Leads for disassembly (optional, no effect on the bytes)
- 10:9996: two patch addresses, then two 7-byte patches ($999A, $99A1).
- 10:9932: one patch address, then a 19-byte patch ($9934).
- AnimScript31 and AnimScript84 in bank 16 contain shared tails ($9945, $995C).
Open questions are in commentary/uncertainties.md, section "Added in round 3".

## Files
- analysis/round-2/: preserved commentary, notes, tools and SHA256SUMS.
- analysis/tools/commentary/: chkref.py, sample.py and round-3-credit.json are new; carry.py now compares with round 2.
