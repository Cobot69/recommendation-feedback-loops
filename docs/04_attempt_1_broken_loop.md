# 4. Attempt 1 — the broken loop

The obvious upgrade: train a model on the logged behaviour and let it rank. Two
targets — the probability of a click and the probability of a purchase — fitted
in nightly batches on everything logged so far, then serving each shopper the
items it expects them to click and the discounts it expects to convert them. This
is where most recommender projects begin. It is also where the loop quietly
breaks, because the model is now learning from data its own earlier decisions
produced.

## It gets confident, not correct

When a policy keeps showing the same kinds of items, the log fills with outcomes
for *those* items. The model learns "these get clicks" and buries everything it
rarely showed — not because those items are bad, but because there is no evidence
either way. Confidence climbs; coverage shrinks.

![Why the loop breaks](../assets/diagrams/03_broken_loop.svg)

Engagement does rise at first — the ranker genuinely is good at clicks — and then
sags, because the loop keeps narrowing what it will show and the promo-fatigued
shoppers, blasted with offers, start dismissing and leaving.

| Stage 2 — broken loop | vs Stage 1 |
|---|---|
| Click-through rate | **24%** (was 11%) |
| Conversion per impression | **16%** (was 5.5%) |
| Still active by session 6 | **70 of 300** (was 44) |
| Messages to promo-fatigued shoppers | **4.2 each** (was 0) |
| Margin kept per shopper | ₹22 (was ₹14) |
| Engagement over time | rises, then dips on its own bias |

The ranker itself is strong — on a forward-in-time holdout it reaches a
click AUC around **0.83** and a purchase AUC around **0.91**. So Stage 2 is not
useless. It is *biased*: excellent at the world it made, blind to the world it
stopped sampling.

---

## The discount paradox

Here is the symptom that gives the game away. Intuitively, "there is an offer on
this tile" should predict clicks. Yet a model given *nothing but the discount*
scores an AUC of about **0.4949** — essentially a coin flip.

![The discount paradox](../assets/charts/04_discount_paradox.png)

The trick is that the **same feature behaves differently depending on the log it
is measured on**:

| Log it is scored on | Discount-only AUC | Why |
|---|---|---|
| Random exploration | ~0.57 | Discounts were handed out at random, uncorrelated with intent, so the signal is honest. |
| Broken-loop policy | ~0.4949 | The policy put offers exactly where a click was least likely, so "discount present" now predicts "won't click." |
| Fixed-loop policy | ~0.52 | Exploration and uplift targeting partly undo the confounding, and a little honest signal returns. |

### Three things that are easy to confuse

1. **Discounts have no predictive power.** *False.* On the random log the feature
   sits clearly above 0.5 — discounts move behaviour.
2. **The policy selectively gave discounts to low-intent shoppers and items.**
   *This is the real cause.* A discount placed exactly where a click was unlikely
   makes the discount look like a jinx.
3. **Selection bias from learning on your own decisions.** The feature's apparent
   worthlessness is a property of the *log*, not of discounts. Change how
   discounts are assigned and the same feature changes its score.

### Why this does not mean discounts are useless

An AUC near 0.5 on a policy-shaped log says the feature cannot *rank clicks on
that log* — not that discounts fail to cause purchases. The causal question
("does a discount change this shopper's behaviour?") is answered by the uplift
work in [the fixed loop](05_attempt_2_fixed_loop.md), not by a predictive AUC on
a confounded log. Reading 0.4949 as "discounts don't work" is precisely the
mistake the broken loop sets you up to make.
