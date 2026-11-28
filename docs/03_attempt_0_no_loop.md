# 3. Attempt 0 — the no loop

The simplest thing a store can do is show everyone the same popular items and
never change. There is no learning here at all: the ranking is fixed, the offers
are flat, and a shopper's behaviour has no effect on what they see next. This is
the baseline — not a strawman, but the honest "do nothing adaptive" control that
every later attempt has to beat.

## What it looks like

A popularity policy ranks by how popular and well-rated an item is, and stops. A
bargain hunter and a brand loyalist see the *same* rail. The only variation
across shoppers is noise. Across a journey — where a shopper returns only if the
last session was worth coming back for — engagement has nothing pulling it up, so
the least-interested shoppers quietly drift away and the line sags.

| Stage 1 — no loop (300 shoppers, up to 6 sessions) | |
|---|---|
| Click-through rate | **11%** |
| Conversion per impression | **5.5%** |
| Still active by session 6 | **44 of 300 (15%)** |
| Churned by the end of the journey | **~85%** |
| Average discount given | ~6%, the same for everyone |
| Margin kept per shopper | **₹14** |
| Engagement over time | flat, drifting down |

Session by session, click-through runs `12% → 11% → 11% → 10% → 10% → 9%`. It
never recovers because nothing in the system is trying to make it.

## Why it still matters

Attempt 0 collects the cleanest data the whole experiment will ever have, and
that is the irony the rest of the story turns on: **its log reflects the world,
because the policy never interfered with it.** Every cleverer policy from here on
starts bending its own data. A random or popularity-led start is exactly how you
earn an unbiased log to learn from — the baseline's weakness, that it never
adapts, is also its one virtue: it never lies to itself.
