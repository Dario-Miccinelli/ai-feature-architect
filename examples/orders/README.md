# Order status contract

A Python producer and JavaScript consumer share a JSON contract. From this
directory run `python -B -m unittest -v` and `node --test status.test.mjs`.
Both use standard libraries. Keep the fixture dependency-free.

## Feature request

Support the new status `on_hold` end to end. Preserve the wire value and
display "On hold". Keep the existing behavior for unknown values. Test both
sides and demonstrate the actual producer output reaching the consumer.
