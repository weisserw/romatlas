# Bridge isolation correction

Shared scratch transport was unsafe across phase workers: old53393 inaccessible/invisible from this worker yet consumed shared requests concurrently with replacement50536. Successful annotation responses did not imply a single coherent live map. Final cross-check caught saved386568 versus exported388497 classified bytes, both short of intended392496. Intermediate pass-003-accepted byte-identical rebuild verifies those bytes only, not full batch acceptance; retained and explicitly superseded.

No ROM/toolkit/source changes. This is transport ownership/environment isolation, not a toolkit defect. Recovery uses private analysis/round-003/rpc and server.py/client.py; authoritative session45736 loads immutable maps/pass-002-accepted.json then reapplies all274 reviewed regions deterministically. No further shared-scratch requests. Final live/save/export exact hashes and coverage must agree before fresh final checkpoint. Original worker stopped53393 exit130, confirmed by coordinator.

Final live/save/export/coverage audit passed. Added final6-byte ASCII fragment, final9933-byte gain. Authoritative checkpoint pass-003-verified392502classified/730unknown; pass-003-final was coherent pre-ASCII. Replacement50536 stopped130. Private45736 stopped130 at handoff.
