# Independent R011 review

Accepted all six exact intervals, 13 bytes, as Static Data without execution views. Reviewed saved primary evidence against immutable ROM, current internal complement, frame/native source excerpts, interpreter contracts, target record identities and 505 accepted CF/stub comparisons. No runtime replay or new reachability claim.

5928/90474/137213 are bounded CF suffixes after closed VM flow and immediately before independently established native frame stubs. CF alone would not suffice; initialized neighboring frames, established return representation and independent stub boundaries jointly support noncode storage. The template comparison supports the representation without asserting a universal generator rule.

33627 and82445 are exact three-byte D6 gaps within independently established same-frame VM bodies. Their words select accepted physical records33638 and82340 in those frames. Surrounding accepted VM records provide boundaries; native decode crosses those boundaries. This is more than a pointer-looking word. Lack of incoming VM CFG edges leaves entry unresolved, not structural role.

90572..90576 reviewed separately: D6 9E A1 CF permits native DEC $9E,X / LDA ($CF,X). Valid decoding supplies no native entry/register/memory contract. The coherent alternative has an established same-frame target90542 and established CF return suffix ending exactly at independent native stub90576. Combined context supports generic VM-associated Data; no assertion that this suffix executes or that its original source statement is recovered. A future native entry contract would reopen this classification.

Retain six singletons unknown:253770 RTS could be native entry or trailer;260362/260366 tag-looking bytes lack bounded format discrimination;260431/260775/261828 skipped EA markers permit executable padding and noncode storage equally. Prior RTS+1 return contracts prove only those paths skip each marker; they differ from exact-PC PHP/RTI NOPs. No opcode-only annotations.

Evidence: analysis/redirect/redirect-004/{findings.md,primary-evidence.json,target-contracts.json,template-comparison.json}; review audit independent-review.json. Natural reachability unresolved. Prior commentary/source preserved for next phase.
