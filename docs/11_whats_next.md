# 11. What I'd build next

The fixed loop closes the worst failures and leaves a clear list of what a
production system would add. Each item is here because something in the experiment
pointed straight at it.

## Log the propensity of every decision

The highest-leverage change. Record the probability with which each action was
taken, at the moment it was taken. Without it, every "would this new ranker have
done better?" question needs an expensive live test. With it, you can reweight the
existing log and answer offline. The discount paradox
([doc 04](04_attempt_1_broken_loop.md)) is a direct consequence of *not* having
clean propensities on past decisions.

## Off-policy evaluation

Once propensities are logged, inverse-propensity and doubly-robust estimators let
a challenger be judged on logged data *before* it ships. That turns the
champion/challenger gate from "run it live and hope" into "estimate the lift, with
a confidence interval, offline."

## Two-stage retrieval with embeddings

The retrieval here is a cheap affinity-and-popularity sampler over a small
catalogue. A real catalogue is six figures, so you need an approximate-nearest-
neighbour index over learned item embeddings to generate candidates, with the
ranker scoring only the shortlist.

## A sequence model over the session

Treating a visit as a bag of counts throws away order. A within-session sequence
model — what did they just look at, and in what order — captures the difference
between "browsing" and "about to buy."

## Delayed-reward attribution

Credit purchases to the right earlier action even when they land hours or days
later. Until that is right, no margin number is fully trustworthy.

## Budgets and exposure constraints

Uplift decides *who* gets a discount; a budget decides *how much* total you will
spend, and an exposure constraint keeps the long tail of the catalogue getting
seen instead of letting the popular items starve everything else. Both are policy
layers on top of the loop, not new models.

## Learn the targeting groups honestly

The cleanest version of uplift targeting still leans on knowing who responds. A
production system has to *learn* those groups from data — and measuring the
accuracy cost of doing so is itself the next experiment.
