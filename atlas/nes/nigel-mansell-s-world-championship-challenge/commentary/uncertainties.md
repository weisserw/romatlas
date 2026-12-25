# Pass 003 limitations

The two Manual data entries have unknown meaning and no structural proof. [R2a review](../analysis/redirect/R2a/review.md) exhausted the available checks.

- R2-slot at file $40A6, CPU $8096 with [2,3,14,15]. The local circuit entry skips the byte and the direct call selects another bank. An isolated return and a spare byte remain possible.
- R2-prefix at file $1B0BD through $1B0BF, CPU $B0AD with [12,13,14,15]. Both preceding paths return. A clipped actor read remains possible and later row alignment cannot establish a graphics boundary.

[Prior limitations](../analysis/round-2/commentary/uncertainties.md) on the embedded host, external calls and natural reachability still apply.
