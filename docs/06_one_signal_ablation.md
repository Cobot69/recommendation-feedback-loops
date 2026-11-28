# 6. What each signal is worth

A signal is not interesting because it exists. It is interesting because of what
happens to the model when you take it away — or add it in. There are two honest
ways to ask the question, and they answer different halves of it.

## Method 1 — ablation: remove it and re-measure

Remove one group of features, blank it to a neutral value so the model keeps its
shape and only the information is gone, re-rank all 300 shoppers, and count how
many end up with a different top-6 rail.

Take away the single signal of *when* a shopper usually opens the app — nothing
else — and **148 of 300 shoppers get a different top-6.** Half the city is ranked
differently once the model can no longer tell a breakfast shopper from a midnight
one.

![Remove one signal, reshuffle the rail](../assets/charts/05_ablation_top6.png)

| Signal group removed | Shoppers (of 300) whose top-6 changed |
|---|---:|
| Aisle affinity | 300 |
| Product facts (price, rating, delivery) | 299 |
| Engagement rates | 272 |
| Price-gap (cross) | 271 |
| Product memory (this shopper × this item) | 258 |
| Usual shopping hour | 148 |

Two kinds of ablation answer two different questions. **"Only this group"** asks
*how far does a signal get you alone?* — fit a model on nothing else. **"Leave one
out"** asks *can we survive losing it?* — drop one group, keep the rest. They
disagree often, and that disagreement is the useful part: a signal can carry you
most of the way alone and still be fully covered by its neighbours, so losing it
costs almost nothing. "Important alone" and "irreplaceable" are not the same
claim, and conflating them is how teams over-value a flashy feature.

## Method 2 — attribution: open up one prediction (SHAP-style)

Ablation is global and blunt — it re-trains the world. A **contribution** method
goes the other way: take one finished prediction and split it into the push each
signal gave it, so the parts sum back to the whole. Averaged over everyone, it
says which signals the ranker leans on; for one shopper, it says *why this tile.*

### Globally — what the ranker leans on

![Which signals the ranker leans on overall](../assets/charts/08_shap_global.png)

What you like (aisle affinity) and what you have opened before (product memory)
dominate; the raw offer on the tile barely moves the prediction — the same
counter-intuitive fact the [discount paradox](04_attempt_1_broken_loop.md)
explains from the other side.

### Locally — why this shopper, this tile

![One prediction, opened up](../assets/charts/09_shap_local.png)

A bargain hunter, shown a discounted snack at 8pm. Start from the base rate, then
add each signal's push — aisle affinity and the evening peak pull the estimate up,
the high price pulls it back down — and the pieces add up to the final number the
engine ranked on. This is the difference between a model that scores and a model
you can *argue with*: every tile carries its reasons.

## Why bother at all

Because ranking is a *contest*, not a score. A signal can barely move a global
accuracy number and still reshuffle the rail for half your customers — nudging one
predicted click by a hair can swap positions five and six, invisible in aggregate,
decisive on the screen. Feature importance measured at the loss function tells you
about the loss function. Measured at the decision — the rail, the one thing the
shopper sees — it tells you about the product.
