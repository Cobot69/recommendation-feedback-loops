# 10. Where this stops being true

A controlled world is what makes the lessons legible, and it is also what bounds
them. Being clear about the edges is part of the craft — here is where the story
would change outside the sandbox.

![Honest, not heroic](../assets/charts/07_customer_models.png)

- **The world is logit-shaped,** which is exactly why a linear model keeps up with
  gradient boosting ([doc 07](07_the_simulator_bias.md)). On messier real
  behaviour the trees usually pull ahead by a real margin.
- **Some predictions are honestly weak.** Forecasting who will churn lands around
  0.61, and who will buy next week around 0.60 — appropriate for a short history.
  A demo reporting 0.95 here would mean the evaluation had leaked. The spend
  forecast beats a naïve baseline threefold on error yet still carries a negative
  R²: right about most shoppers, wrong about the few large baskets that dominate
  total spend. Both numbers stay on the page.
- **No inventory, no stockouts.** Everything is always available; a sold-out item
  would just remove a row from every experiment.
- **No weather, no external events.** Time of day is the only context that moves
  demand.
- **Conversions are immediate.** A purchase is credited inside the session that
  showed the impression; real purchases arrive hours or days later, which changes
  which actions look profitable.
- **Views are counted at decision time,** not when a tile is actually seen, so
  everything rendered counts as shown — including what sat below the fold.
- **Small by design in places.** A good policy deliberately stays quiet for most
  shoppers, so some comparisons run on small numbers and should be read as
  indicative rather than settled.
- **One machine, one file.** Fine for a city of a few hundred shoppers and tens of
  thousands of events; not a distributed platform.

None of this undoes the lessons — the loop failures and the fixes are structural,
not artefacts of the data being generated. They bound what the *numbers* can
claim, which is why the edges are stated out loud rather than left for a reader to
find.
