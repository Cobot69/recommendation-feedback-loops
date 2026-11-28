# 8. Old loop vs new loop

When people call a recommender "modern," they usually mean it moved from a nightly
batch job to live, session-level serving. That move buys freshness and costs you
two new ways to be wrong. Both designs are legitimate; they fit different
constraints.

![Two ways to serve a recommendation](../assets/diagrams/05_old_vs_new.svg)

## Nightly batch + precomputed recommendations

- **How:** crunch everything overnight, compute a recommendation for every user,
  write it to a table, serve that table all day.
- **Good at:** simplicity, cost, reproducibility — the rec for a user is a row you
  can look at.
- **Bad at:** freshness (this morning's behaviour is invisible until tonight) and
  cold start (a new user has no row, so they get a generic fallback).
- **Fits when:** tastes move slowly, traffic is enormous, and a day of staleness
  costs little.

## Session features + online updates

- **How:** build features from events as they arrive, score at request time, let
  part of the policy update within the visit.
- **Good at:** freshness and cold start — a brand-new shopper is handled
  explicitly rather than with a generic row.
- **Bad at:** it opens the door to **leakage** (a live feature accidentally
  encoding the outcome) and **feedback** (the policy biasing its own training
  data) — the two failures this whole write-up is about.
- **Fits when:** intent shifts fast within a visit and new users arrive
  constantly — someone opening the app knowing they want milk *now*.

## The discipline the online world has to re-earn

The batch world got some safety for free; the online world has to put it back by
hand. Three habits carry most of the weight: one feature definition used for both
serving and training (so there is no train/serve skew), a feature snapshot always
taken *before* the event it describes (so a label cannot leak backwards), and
exploration traffic kept for measurement rather than quietly folded into the
everyday model. Those are not model choices — they are plumbing — and they are
what make "the dashboard shows exactly what the storefront did" a fact rather than
a hope.
