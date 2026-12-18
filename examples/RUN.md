# Order status exercise

The starting point is [orders](orders/README.md). The reference solution
is a patch so that the original producer and consumer remain available for review.

## Observations

A read-only review of the [partial change](review/partial.diff) found a release
blocker. The new label in status.mjs never receives the intended value because
orders.py still normalizes it to unknown. Existing tests only exercise paid.

In a separate working copy, three workers took six roles in successive waves.
The Mapper and Designer agreed on two small changes. The Architecture Reviewer
requested a direct unknown-value test because normalizing inputs in Python can
mask a broken JavaScript fallback. The Implementer changed the producer and
consumer while the Test Engineer owned test files. The Code Reviewer identified
a discovery gap. The integration test needs an explicit command, included below.

The coordinator ran the unit suites and passed actual serialized values over
stdin to Node. All six cases passed. This exercise used a small fixture and
reused workers across phases.

| Input | Wire status | Label |
| --- | --- | --- |
| paid | paid | Paid |
| pending | pending | Pending |
| on_hold | on_hold | On hold |
| unknown | unknown | Unknown |
| ON_HOLD | unknown | Unknown |
| future | unknown | Unknown |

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
