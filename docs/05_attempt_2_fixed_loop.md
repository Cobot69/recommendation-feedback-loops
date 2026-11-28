# 5. Attempt 2 — the fixed loop

The fix is not a better model. It is four changes to the *loop* around the model,
each aimed at a specific way Attempt 1 fooled itself. "Learn from data" is not
enough; you have to control **which** data, keep sampling the parts you are
unsure about, and judge a discount on the right question.

## The four fixes

1. **Exploration.** Keep a slice of traffic deliberately randomised so the tail
   of the catalogue is still sampled. Without it, a confident policy never
   discovers it was wrong. The forced-experiment traffic is used to *measure*,
   not to train the everyday ranker — one log, two deliberately different views.

2. **Online updates.** Instead of a frozen nightly model, a contextual bandit
   updates **after every session** — one choosing the ranking style, one choosing
   the discount tier — each picking its move by an upper-confidence bound, so an
   option is tried either because it looks good *or because it is still poorly
   understood here.*

3. **Uplift targeting, not propensity.** The question moves from "who will buy?"
   to "**whom does a discount actually change?**" A propensity model spends the
   budget on people who were going to buy anyway. The uplift model is fitted on
   the randomised slice, with the discount removed from its inputs so it cannot
   predict its own cause.

4. **Champion vs challenger.** A new model only goes live if it clears a gate — a
   real accuracy gain *and* no calibration regression on a forward-in-time
   holdout. Otherwise the current model keeps serving. A rollback is the gate
   working, not a failure.

## What it buys

![Three stages, three scorecards](../assets/charts/00_stage_scorecard.png)

![Engagement over sessions](../assets/charts/01_engagement_over_sessions.png)

| Across the journey | No loop | Broken loop | **Fixed loop** |
|---|---|---|---|
| Click-through rate | 11% | 24% | **29%** |
| Conversion per impression | 5.5% | 16% | **22%** |
| Still active by session 6 | 44 | 70 | **110 of 300** |
| Churned by the end | ~85% | ~77% | **~63%** |
| Messages to promo-fatigued shoppers | 0 | 4.2 | **0.6** |
| Margin kept per shopper | ₹14 | ₹22 | **₹38** |

Engagement now *climbs* across sessions instead of plateauing, because the loop
keeps looking for what it does not yet know rather than re-serving what it
already likes.

## The budget goes where it matters

![Discount by shopper type](../assets/charts/03_discount_by_profile.png)

Uplift targeting sends discounts to the shoppers a discount *moves* and leaves
full-price buyers alone:

| Shopper type | Broken loop | Fixed loop |
|---|---|---|
| Bargain hunter | ~8% | **~13%** |
| Cart abandoner | ~8% | **~11%** |
| Explorer | ~7% | ~6% |
| High-intent | ~7% | **~3%** |
| Brand loyalist | ~7% | **~2%** |
| Promo-fatigued | ~7% | **~2%** |

That is the whole arc in one table: **bargain hunters get more, price-insensitive
and promo-fatigued shoppers get fewer, and the budget stops subsidising people who
were going to buy anyway.**

## When to interrupt, and when to stay quiet

The same discipline governs messaging. A broken loop blasts everyone; the fixed
loop scores each possible message by what it is actually worth — the margin it
might create, discounted by the attention it spends and the chance it is ignored —
and sends nothing when the best available message does not clear the bar.

![Blast everyone, or interrupt only when it's worth it](../assets/scenes/notification.svg)

That is why the promo-fatigued shopper goes from ~4 messages to well under one:
not a rule that says "message less," but an expected-value calculation that finds
the interruption is not worth it for *them*.

## The shape of the story

Static policy → a model that learns from what it chose to show → a system that
corrects for its *own* decision-making bias. Stage 1 never learns. Stage 2 learns,
but only from its own shadow. Stage 3 keeps exploring, asks the causal question,
and refuses to ship a model it cannot prove is better — which is what finally lets
engagement rise instead of stalling.
