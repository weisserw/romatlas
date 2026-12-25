# Ninja Crusaders · classification exception

The user authorized a batch exception to structural proof for exactly one physical interval in pass-002. Both the saved store and portable map had the same complement, decimal offset and length `[[125188,3]]`, including the 16-byte iNES header. This is $1E904–$1E906 inclusive in PRG bank 15, CPU $E8F4–$E8F6 in the fixed window. The exception permits generic Data with Manual provenance and unknown meaning for those three bytes alone.

The [boundary review](redirect/r2-boundary/review.md) found that the preceding routine returns before the interval and the stage flags start after it. Each $60 could encode RTS. Padding, separate return entries and mixed use remain indistinguishable. Neither an entry nor a layout rule is established. R1-C remains unresolved as a structural inference. The exception makes no claim about execution or reachability.

The evidence-backed portion covers 131085 of 131088 bytes. Count the remaining three separately whenever reporting full map coverage. Revisit this decision if independent evidence distinguishes the alternatives.
