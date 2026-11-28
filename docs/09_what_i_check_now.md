# 9. What I check now

The experiment turned into a checklist. None of these are exotic; the point is
that I did not reach for them automatically before, and each one corresponds to a
specific way the earlier attempts fooled me.

### 1. Am I evaluating on data my own policy generated?
If the test set is the policy's own logged decisions, good offline numbers can
just mean the policy is consistent with itself. Keep an unbiased, randomised
slice to evaluate on.

### 2. Is there any exploration?
A policy that only serves what it already likes never finds out it was wrong.
Some share of traffic has to sample the uncertain tail — that is what a bandit's
confidence bonus and a randomised seed are for.

### 3. Is the holdout forward in time?
Shuffling rows and splitting at random lets the model train on the future and
score the past. Split on time, every time.

### 4. Could a feature encode the answer?
Leakage makes everything look easy. Keep a blocklist of things a model must never
see — the outcome, and any trait it is supposed to recover — and assert against it
on every fit and every prediction, so a bad feature raises an error instead of
shipping.

### 5. Am I measuring at the unit the decision is made on?
A targeting model can read "no better than random" per *impression* and be
genuinely skilful per *shopper* — because targeting picks shoppers, and scoring
per impression buries the signal under noise. Measure where the decision lives.

### 6. Does a linear/non-linear tie mean skill or a simple world?
When a line keeps up with the trees, ask why before trusting either
([doc 07](07_the_simulator_bias.md)). A tie is information about your world.

### 7. Am I keeping the unflattering numbers in?
Churn accuracy that sits near 0.6, a spend forecast with negative R², a discount
feature below a coin flip, a model that gets rolled back. Each one teaches
something; hiding them would make the demo prettier and the thinking worse.
