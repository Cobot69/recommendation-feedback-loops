# 2. The city of shoppers

Everything here is a controlled world, and that is the point. There are **300
shoppers** spread across **6 cities** and sixteen delivery areas, shopping a
catalogue of **115 products** in fourteen aisles. Each shopper carries a set of
**hidden traits** — the secrets — and no model is ever allowed to read them. The
only way a model can know a shopper is a bargain hunter is to notice that they
click more when there is a discount. That is the test.

## Five kinds of shopper

Each shopper is drawn from one of ten behavioural types. Five do most of the
storytelling:

| Type | In plain words |
|---|---|
| **Bargain hunter** | Compares prices, waits for offers, converts on a discount. |
| **Brand loyalist** | Buys the same brands, barely looks at alternatives. |
| **Explorer** | Opens a lot, buys a little, roams across aisles. |
| **Convenience** | In and out — short sessions, few comparisons. |
| **Promo-fatigued** | Ignores discounts and tunes out messages fast. |

(The full cast also includes high-intent buyers, cart abandoners, habitual
replenishers, category specialists, and the broad-but-weak who like everything a
little and nothing much.)

![Five kinds of shopper, each with hidden traits](../assets/scenes/personas.svg)

Each bar above is a trait the shopper *has* and the model has to *infer*: a
bargain hunter runs hot on price and deal sensitivity and cold on loyalty; a
promo-fatigued shopper tunes messages out almost entirely.

What every shopper actually meets is a rail of tiles — ranked and priced for
*them*, not for the average customer:

![The storefront rail, personalised per shopper](../assets/scenes/app_rail.svg)

## The secrets each one keeps

Behind every shopper sits a vector of traits: how sensitive they are to price,
how much a discount pulls them, their loyalty to a brand, which aisles they lean
toward, the hour of day they are most active, how quickly messages fatigue them,
and how likely they are to come back after a good or bad session. These drive
every click, cart and purchase — and nothing else in the system can see them.

![How one session flows through the system](../assets/diagrams/02_architecture.svg)

## Why keep them hidden

Because it is the only honest way to grade the model. In the real world you never
know the "true" propensity, so you can only compare a prediction to a noisy
outcome that your own choices shaped. Here, the world can be asked for the true
click probability of any shopper–product pair, so the sharper question becomes
answerable: *did the model recover the structure, or did it just memorise the log
it was handed?*

The separation is strict. A shopper's traits feed their responses and never
appear as a model input — a brand-new shopper is simply *unknown* until their
behaviour says otherwise, rather than being handed a personality the system was
never entitled to.
