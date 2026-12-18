# SAVE10 · implementation plan

**Recommendation** — share one calculation across quotes and new orders.
Replay a stored order unchanged. Confirm replay and rounding rules with the
product owner before implementation.

This worked plan synthesizes a three-agent review of the local
[checkout snapshot](checkout/REQUEST.md). All tests below are proposed.
The fixture has no storage adapter or test project.

## What exists

| Evidence | Consequence |
| --- | --- |
| [Checkout.Preview](checkout/Checkout.cs#L15-L16) and [Checkout.Place](checkout/Checkout.cs#L18-L26) both add shipping to merchandise | A change in one path can leave the other charging a different price. |
| [IOrders](checkout/Checkout.cs#L7-L11) exposes lookup and save. [Place](checkout/Checkout.cs#L18-L21) returns early on a hit. | Moving validation ahead of lookup changes retry behavior. The interface provides no concurrency guarantee. |
| [Cart, Quote and Order](checkout/Checkout.cs#L3-L5) are public positional records | Keep existing constructors and generated deconstruction signatures. |
| [Receipts.RefundAmount](checkout/Receipts.cs#L5) returns the stored total | Persist the net total. Applying the discount during refund would deduct it twice. |

## Proposed flow

```mermaid
flowchart LR
    Q[Preview] --> C[New shared Calculate]
    P[Place] --> F{Order found?}
    F -->|Yes| R[Return stored order]
    F -->|No| C
    C -->|Invalid| E[Reject without saving]
    C -->|Quote| V[Show discount and total]
    C -->|New order| S[Save discount and net total]
    S --> A[Refund uses stored total]
```

**Option A · additive overloads.** Keep both original methods as wrappers
passing a null code. Add overloads with a trailing nullable string. Add
non-positional init properties for the discount on Quote and Order with zero as
the legacy default. This keeps direct calls intact and requires one pricing
implementation. Additional properties can affect serialized output, equality
and logs. Overloads can also affect reflection by method name.

**Option B · separate contracts.** Introduce dedicated discounted result types
and explicitly named methods backed by the same calculation. This costs extra
mapping and requires a migration path for readers. Choose B if a strict client
rejects extra fields or a caller depends on unambiguous method names.

Start with A subject to a consumer check. Keep campaign management and
external services out of scope.

## Decisions to confirm

- Treat null as absent and accept only exact `SAVE10`. Reject other strings
  with an argument error on preview and new orders.
- Round 10% of decimal merchandise to cents once, midpoint away from zero.
  Add shipping unchanged after subtracting the rounded discount. Reject negative
  merchandise for coded purchases until credit handling is defined. Preserve
  existing behavior on the no-code path.
- Treat the order ID as authoritative on replay, even with an invalid code.
  This preserves lookup-first semantics. If all invalid attempts must fail,
  validate the code before lookup and change T5 accordingly.

## Backlog

| ID | Depends on | Deliverable and acceptance criteria |
| --- | --- | --- |
| A1 | — | Check consumers of Checkout.cs and capture legacy behavior in a new checkout test project. Decide A or B from T1 and T6. Record the three product decisions above. |
| A2 | A1 | Add the shared calculator and preview entry point in Checkout.cs. Pass the quote portions of T1–T4 and T7. |
| A3 | A2 | Wire Place to the calculator after lookup. Store discount and net total. Pass T1–T5 and T7 for orders, including the Receipts.cs regression. |
| A4 | A3 | Identify the real IOrders adapter and verify T6 before enabling callers. Block rollout if the field is lost or old readers break. |

## Proposed acceptance tests

| ID | Setup | Observable result |
| --- | --- | --- |
| T1 | Old calls and constructors, merchandise $10.05, shipping $5 | Quote and new order both total $15.05 with zero discount. Existing Order deconstruction still compiles. |
| T2 | Same cart with SAVE10 | Both expose $1.01 discount and $14.04 total. One save. Refund equals $14.04. |
| T3 | SAVE10 with $0 merchandise and $5 shipping | Both show zero discount and a $5 total. |
| T4 | BAD, empty string, save10 or padded code on a fresh ID | Preview and placement reject each value. The fake store observes zero saves. |
| T5 | Replay T2 with a changed cart and BAD | Return the original $14.04 order and $1.01 discount. Zero additional saves. |
| T6 | Read a legacy order and round-trip T2 through the real adapter | Legacy discount is zero. New values survive reload. Verify old reader, equality and reflection expectations against real consumers. |
| T7 | Negative merchandise with SAVE10 | Both reject before save under the proposed policy. |

## Release and review

Deploy compatible readers before writers, then enable coded calls. To roll back,
stop new coded calls and retain readers for discounted orders. Never recompute
stored totals. A concrete storage migration depends on the missing adapter.

The Mapper identified the refund dependency. The Designer proposed overloads
and a versioned alternative. The Verifier challenged unknown-code retries and
negative values. That review added T5 and T7 and made replay a product decision.
No concurrent exactly-once guarantee follows from separate lookup and save calls.
