# I gave 300 shoppers secrets my model was never allowed to see

*It took three tries before it stopped guessing wrong about them.*

I built a small city of shoppers. Each one carries secrets — how much they care
about price, which aisle they live in, the hour they actually open the app,
whether a discount moves them or just annoys them. Then I forbade every model
from reading those secrets. The models only ever saw behaviour: what was shown,
what got clicked, what got bought. The question was whether a recommender could
*recover* the secrets from behaviour alone — and what goes wrong on the way.

It went wrong twice before it went right, and the two failures taught more than
the success did.

## The one idea

**What you show decides what you learn, and what you learn decides what you show
next.** Get that loop wrong and a model spends its life confirming its own past
decisions, growing more confident about a world it quietly created.

![The learning loop](assets/diagrams/01_learning_loop.svg)

## Three attempts

![Three attempts to close the loop](assets/diagrams/04_three_stages.svg)

- **Attempt 0 — no loop.** A fixed policy that never adapts. Honest, clean data,
  and a flat line going nowhere.
- **Attempt 1 — broken loop.** A model that learns from the data its own choices
  produced. It gets *confident, not correct* — and the discount signal collapses
  to a coin flip.
- **Attempt 2 — fixed loop.** Uplift targeting, an online bandit that updates
  every session, deliberate exploration, and a champion/challenger gate. The
  model finally ranks for the shopper instead of for its own history.

## What changed, across the three

![Three stages, three scorecards](assets/charts/00_stage_scorecard.png)

![Engagement over sessions](assets/charts/01_engagement_over_sessions.png)

| | No loop | Broken loop | Fixed loop |
|---|---|---|---|
| Click-through rate | 11% | 24% | **29%** |
| Conversion / impression | 5.5% | 16% | **22%** |
| Still active by session 6 | 44 / 300 | 70 / 300 | **110 / 300** |
| Messages to promo-fatigued shoppers | 0 | 4.2 each | **0.6 each** |
| Margin kept per shopper | ₹14 | ₹22 | **₹38** |

## The cast

![Five kinds of shopper, each with hidden traits](assets/scenes/personas.svg)

Every shopper carries traits the model has to *infer* from behaviour alone — a
bargain hunter runs hot on price and deals, a promo-fatigued shopper tunes
messages out. → [who they are](docs/02_the_simulated_city.md) · [what the model may and may not see](docs/12_the_dataset.md)

## Four ideas worth the read

- **The discount paradox** — why the discount signal scores *below a coin flip*
  even though discounts clearly work. → [doc 04](docs/04_attempt_1_broken_loop.md)
- **One signal, half the city** — remove "usual shopping hour" and 148 of 300
  shoppers get a different rail; plus SHAP-style explanations of *why* a tile
  ranks where it does. → [doc 06](docs/06_one_signal_ablation.md)
- **Why a linear model keeps up with the trees** — what a near-tie is really
  telling you. → [doc 07](docs/07_the_simulator_bias.md)
- **What failed, and what fixed it** — seven reasonable choices that produced
  wrong numbers, and the diagnosis each one needed. → [doc 13](docs/13_what_failed_what_fixed.md)

## What I check now

- [ ] Am I evaluating on data my own policy generated?
- [ ] Is there any exploration, or does the policy only see what it already likes?
- [ ] Is the holdout forward in time?
- [ ] Could a feature secretly encode the answer?
- [ ] Am I measuring at the unit the decision is made on (the shopper)?
- [ ] Does a linear/non-linear tie mean skill, or a simple world?
- [ ] Am I keeping the unflattering numbers in?

Full version in [doc 09](docs/09_what_i_check_now.md).

## Read in order

1. [The question](docs/01_the_question.md)
2. [The city of shoppers](docs/02_the_simulated_city.md)
3. [The dataset and the features](docs/12_the_dataset.md)
4. [Attempt 0 — no loop](docs/03_attempt_0_no_loop.md)
5. [Attempt 1 — broken loop (the discount paradox)](docs/04_attempt_1_broken_loop.md)
6. [Attempt 2 — fixed loop](docs/05_attempt_2_fixed_loop.md)
7. [What each signal is worth (ablation + SHAP)](docs/06_one_signal_ablation.md)
8. [Why linear ≈ non-linear here](docs/07_the_simulator_bias.md)
9. [What failed, and what fixed it](docs/13_what_failed_what_fixed.md)
10. [Old loop vs new loop](docs/08_old_vs_new_systems.md)
11. [What I check now](docs/09_what_i_check_now.md)
12. [Where this stops being true](docs/10_limitations.md)
13. [What I'd build next](docs/11_whats_next.md)
