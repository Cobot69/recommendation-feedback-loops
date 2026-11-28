# 13. What failed, and what fixed it

The successes in this experiment are the least interesting part. What taught the
most were the places where a reasonable-looking choice produced a wrong number,
and the diagnosis that followed. Each one below is a small lesson in *not trusting
the first metric* — because almost every failure here looked fine until it was
examined at the right unit, on the right data, with the right reward.

## A map of the failures

| What looked fine | What was actually wrong | The fix |
|---|---|---|
| Discount feature predicts clicks | The policy had put offers where clicks were unlikely | Randomise some offers; ask the causal question instead |
| Uplift model: "no better than random" | Scored per impression, where the effect drowns in noise | Score per shopper, the unit targeting acts on |
| Lifetime agent keeps discounting | The reward was log-profit, which hides the cost of a discount | Keep the reward linear in rupees, clip the tail |
| Agent commits to a lucky action | Q-learning's `max` is biased upward in thin data | Double Q-learning: one table chooses, the other values |
| Graph model "can't learn" | Propagation shrank the gradient; it was never stepped | Adam — step size independent of gradient scale |
| More graph layers, worse results | Deep averaging makes every node look the same | Treat hop count as a dial; stop at 2–3 |
| Bigger training set, worse ranker | 38% of it was forced-discount experiment traffic | Replay that traffic for state, drop it from training |

## 1. The discount that predicted nothing

A feature that was only the discount scored at a coin flip. The instinct is to
conclude discounts do not matter. The truth was the opposite: discounts matter,
but the *policy* had been assigning them to exactly the tiles a shopper was least
likely to open, so "discount present" had become a proxy for "low intent." The
feature was poisoned by the decisions that generated it. The fix is structural —
some randomised exposure so the signal is observed cleanly, and a shift from "will
they buy?" to "does the discount *change* whether they buy?". ([Full story.](04_attempt_1_broken_loop.md))

## 2. The right answer at the wrong unit

The uplift model — the one meant to find *whom* a discount moves — read as
worthless on its first evaluation, and stayed worthless even after the randomised
data was doubled. The model was fine; the evaluation was not. It was scoring the
effect **per impression**, where a few points of lift sit under a mountain of
binomial noise. Targeting does not pick impressions, it picks **shoppers** — and
because assignment was within-shopper, every shopper had an observed individual
effect to rank against. Scored at the shopper level, the top-ranked half really
did respond more, and the interval excluded zero. The verdict flipped from "no
skill" to "useful" without touching the model. *Choosing the unit of evaluation is
a modelling decision, not a reporting detail.*

## 3. The reward that quietly loved discounts

The lifetime agent — the one deciding discounting and messaging over a shopper's
whole journey — kept reaching for the discount. The reward had been shaped as
*log* profit, a standard trick for a heavy-tailed target. But a logarithm
compresses the margin a discount gives away while leaving the probability gain
intact, so it silently tilts every decision toward discounting. The reward has to
stay **linear in rupees** to keep the economics honest; the heavy tail is handled
by clipping the handful of outsized baskets, not by bending the whole curve.

## 4. Learning your own luck

With the reward fixed, the agent still misbehaved: it would commit to whichever
action happened to get lucky in a rarely-visited state. This is the known upward
bias of Q-learning — it bootstraps through a `max` over its own noisy estimates,
and with a few thousand episodes over eighty-one states, most cells *are* noisy.
**Double Q-learning** splits the estimator in two and uses one table to choose the
next action and the other to value it, which removes the bias. The difference is
between an agent that learns the environment and one that learns its own variance.

## 5. The model that was never actually trained

The graph recommender sat at a loss of exactly log 2 — the value you get from
predicting nothing — and looked broken. It was not under-fit; it had never taken a
step. The propagation that makes a graph model work also shrinks the embeddings,
so the gradient arrived around 1e-5 against a sensible learning rate, and plain
gradient descent moved nothing. **Adam** divides by the gradient's own running
scale, so the step size stops depending on how deep the network happens to be —
and the loss fell from 0.68 to 0.18. The lesson travels: "it won't learn" and "it
was never stepped" look identical from the loss curve and have opposite fixes.

## 6. When more layers is worse

Adding graph hops helped — then hurt. Averaging each node with everything a few
steps away eventually makes every node look the same; this is over-smoothing, and
it shows up as recall turning *down* past a couple of hops. The fix is not a
better optimiser but restraint: treat hop count as a dial you can turn to zero
(which removes the graph entirely and leaves plain matrix factorisation), measure
each setting, and stop where the curve does — here, around two to three hops.

## 7. The training data that made the model worse

Enlarging the training set dragged the ranker's click AUC down. The culprit was a
distribution mismatch: a chunk of the log came from experiments that *forced* a
discount onto every tile, and that traffic had grown to more than a third of the
training table. A model fit mostly on "everything is 15% off" is not the model
that has to score ordinary traffic. The fix keeps one log but takes two views of
it: the forced traffic is replayed so the feature state stays correct, then
dropped from the serving model's training table — while the uplift model asks for
exactly that slice, because randomised treatment is precisely what *it* needs.

---

## The thread through all seven

None of these were fixed by a bigger model or more data. Every one was fixed by
asking a sharper question about the *process*: what data am I learning from, at
what unit am I measuring, what is my reward really rewarding, and is my optimiser
even stepping? That habit — distrust the first good-or-bad number until you know
which of those it is testing — is the actual deliverable of the whole experiment.
It is collected as a checklist in [doc 09](09_what_i_check_now.md).
