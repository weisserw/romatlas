# Pass-002 redirect

[Prior word, branch and nearby pair tests](../r1-contracts/results.txt) and [adjacent comparisons](../r1-contracts/follow.txt) left both bytes ambiguous. [A+B tests](../../pass2/fire.txt) discriminate only $9EF8. No replay.

* $19F09 and $1C018. Test implicit continuation by bank change. A call ending at $9EF8 in a different bank could resume at bank 12 without any literal $9EF9. Also inspect any stores crossing windows, inline returns, dispatch and page transfer bounds. Require a matching consumer and surviving return or data contract, stop when crossing is unsupported.
* $1C018. Test the proposed disabling stub against actual page arithmetic and reset layout. A mismatch would explain bypass, but require independent placement evidence such as a bypassed invocation. Inspect both boundaries for an explicit address-specific technical reference as a distinct method after the disk listing success. Stop if no comparable listing or competing interpretations remain.
* Inspect pass-002 commentary including generated labels, unresolved topics, scenario milestones and accepted code changes. Check the internal complement and evaluate remaining structures separately. No forced RTS or ungrounded replay.
