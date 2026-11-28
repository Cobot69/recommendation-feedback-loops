# 7. Why a linear model keeps up with the trees

Here is a result that looks boring and is actually the most important check in
the whole experiment: a plain logistic regression and a gradient-boosted tree
ensemble score almost exactly the same. When your fancy non-linear model barely
beats the linear baseline, that is not a tie to shrug at — it is telling you
something about the world you are modelling.

![A linear model keeps up with the trees](../assets/charts/06_lr_vs_gbm.png)

| Target | Logistic regression | Gradient boosting | Gap |
|---|---|---|---|
| Click | 0.830 | 0.832 | 0.002 |
| Purchase | 0.911 | 0.912 | 0.001 |

## Why the gap is tiny

Because the behaviour underneath is **logit-shaped**: each shopper's click
probability is a smooth, sigmoid-shaped function of a weighted sum of their
traits and the product's features. A logistic regression is exactly the right
form for that world. It can only lose to the trees on the mild interactions —
slot position, fatigue, repeat views — so it loses by a rounding error, and it
should.

## Why this matters beyond a toy

On real quick-commerce behaviour the ordering usually flips: human choices have
thresholds, saturations and interactions that trees capture and a line cannot, so
gradient boosting pulls ahead by a real margin. The honest move is to report
whichever wins rather than assume — and a near-tie is a signal in itself, not an
embarrassment.

The general habit: when a linear and a non-linear model tie, ask *why* before
celebrating either. Either the world is genuinely simple (then ship the simple
model and enjoy the interpretability), or your features have already done the
non-linear work, or something is leaking and making everything look easy. A tie
is a question, not an answer.
