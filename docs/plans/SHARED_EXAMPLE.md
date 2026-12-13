# The one NovaCart example used throughout the month

This is fictional data for learning, not a real policy or measured result. Dates are explicit fixture dates, independent of today's date.

## Knowledge

| Label | Document | Observed (learned) | Effective for orders | Fact |
|---|---|---|---|---|
| R1 | refund-policy | 2026-01-01 | From 2026-01-01, until known supersession applies | Refund 30 days; warranty 12 months |
| R2 | refund-policy | 2026-11-01 | From 2026-11-10; supersedes R1 for that cohort | Refund 14 days; warranty 12 months |
| G1 | gift-card-policy | 2026-11-01 | From 2026-11-10 | Unused gift-card refund 7 days |
| F1 (optional) | refund-policy | 2026-11-20 | From 2027-01-01; supersedes R2 for that cohort | Refund 10 days |

R1/R2 are immutable and both remain accessible. Explicitly declared precedence only. Unsupported scope or unknown/conflicting context -> unresolved/abstain. In this pilot, a historical as-known-then question uses knowledge observed by its stated cutoff.

## Tutorial checks — learn these, then create independent cases yourself

| ID | Question/order date | Knowledge cutoff | Expected |
|---|---|---|---|
| Q1 | Refund, Nov 9 2026 | Nov 12 | 30 days; R1 refund |
| Q2 | Refund, Nov 10 2026 | Nov 12 | 14 days; R2 refund |
| Q3 | Refund, Nov 11 2026 | Oct 31 | 30 days as known then; R1 refund |
| Q4 | Refund, Nov 11 2026 | Nov 12 | 14 days; R2 refund |
| Q5 | Refund, date missing | Nov 12 | Clarify / unknown |
| Q6 | Warranty, Nov 11 2026 | Nov 12 | 12 months; R2 warranty |
| Q7 | Gift-card refund, Nov 11 2026 | Nov 12; G1 present | 7 days; before G1 is known/present, abstain |
| Q8 | Delivery fee? | Nov 12 | Abstain; no supporting fact |
| Q9 | Refund, Dec 1 2026 | Nov 25; F1 present | 14 days; F1 not effective |
| Q10 | Unresolved equally authoritative conflicting rules | After both observed | Unresolved, no arbitrary winner |

All dates in this case table are 2026 unless explicitly stated. All basic cases use global scope. These are visible teaching cases, not blind holdout. Create your own new cases and review them independently on Days 8 and 12. Exact field names and technical IDs are design choices. Do not feed evaluator gold into runtime.

## Four-query toy selection lab (Days 17–19 only)

T1 previously retrieved refund, T2 warranty, T3 both, T4 none (asks about gift cards). A refund change selects T1/T3 from lineage; lexical matching of new G1 can help select T4. These T IDs are not master scenario IDs or Q IDs above.

## Final local incident

K0 has R1 only (old knowledge); K1 has R1, R2 and G1 as appropriate. Keep old history in K1. In an isolated missing-index fixture, the R2 refund member is absent even though authorized knowledge expects it. The normal path stays safe. A check for a current-order refund fails; the diagnosis must use actual membership/trace evidence. Repair a separate candidate using the authorized member; rerun affected and protected warranty checks. A candidate with required missing evidence must HOLD. Only exact, complete, human-approved evidence can be ELIGIBLE for simulated promotion. Never touch a live app during this pilot.
