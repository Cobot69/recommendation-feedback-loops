# 1. The question

A recommender is not a one-off prediction. It is a loop. It shows you something,
you react, it learns from your reaction, and it uses what it learned to decide
what to show you next. That last arrow is the one people forget. The data a
recommender trains on is not a neutral sample of the world — it is a record of
the recommender's own past decisions. If it only ever showed you snacks, it only
ever learns about snacks, and it will tell you, with great confidence, that you
do not care about anything else.

![The learning loop](../assets/diagrams/01_learning_loop.svg)

I wanted to watch that failure happen on purpose, in a system small enough to
hold in my head, where I knew the right answer because I had designed it myself.
So I gave every shopper a set of hidden traits, hid them from the models, and
measured how close the models could get using behaviour alone.

## Old loop vs new loop

The traditional shape is a **nightly batch**: crunch everything overnight,
precompute a recommendation for every user, write it to a table, and serve that
table all day. Simple, cheap, and stale — someone who changed their mind this
morning is met with yesterday's guess, and a brand-new shopper gets a generic
fallback because the batch has never seen them.

The newer shape is **session + online**: features are built from events as they
arrive, scoring happens at request time, and part of the policy updates within
the visit. Fresher, and far better with new shoppers — but it introduces two
failures the batch world could mostly ignore: **leakage** (a feature that
secretly encodes the outcome) and **feedback** (the policy biasing the very data
it will learn from next). Those two are the whole subject of what follows.

Neither shape is "right"; they trade different things, and [doc 08](08_old_vs_new_systems.md)
lays out when each fits. This experiment lives in the online world, because that
is where the interesting mistakes are.
