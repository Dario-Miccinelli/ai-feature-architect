# Order status exercise

The starting point is [orders](orders/README.md). The reference solution
is a patch so that the original producer and consumer remain available for review.

## Reference patch

A read-only review of the [partial change](review/partial.diff) found a release
blocker. The new label in status.mjs never receives the intended value because
orders.py still normalizes it to unknown. Existing tests only exercise paid.

The [reference patch](solution.patch) predates the distinct-agent requirement.
It preserves the wire value and checks both sides of the contract. The original
run passed all six cases below. Run the integration test explicitly because
its filename falls outside Python's default test discovery pattern.

| Input | Wire status | Label |
| --- | --- | --- |
| paid | paid | Paid |
| pending | pending | Pending |
| on_hold | on_hold | On hold |
| unknown | unknown | Unknown |
| ON_HOLD | unknown | Unknown |
| future | unknown | Unknown |

## Six-agent implementation trial

We repeated the request in a clean copy of the fixture. The coordinator
launched six distinct workers in four waves and checked their results.

| Wave | Role | Contribution |
| --- | --- | --- |
| 1 | Mapper | Located the producer fallback that hides the new status. |
| 1 | Designer | Compared extending two branches with loading a shared status registry. |
| 2 | Architecture Reviewer | Identified raw unknown inputs that producer normalization can hide. |
| 3 | Implementer | Updated the Python allowlist and JavaScript label. |
| 3 | Test Engineer | Added independent unit suites and a JSON handoff test. |
| 4 | Code Reviewer | Checked the combined change and flagged the need to run the integration test explicitly. |

Two Python unit tests, five Node tests and one integration test passed.
This trial also exercised null input. The commands below replay the original
reference patch, whose test counts differ from the separate trial.

## Replay without a model

Use a clean disposable checkout with Git, Python 3.10+ and Node.js 20+.
Run from the repository root. Applying the patch changes the fixture.

```sh
git apply --check --directory=examples/orders examples/solution.patch
git apply --directory=examples/orders examples/solution.patch
cd examples/orders
python -B -m unittest -v
node --test status.test.mjs
python -B integration.py
```

The last command requires both runtimes. It checks wire values before checking
labels. A missing Node executable, timeout or failing process fails the test.
