# 12. The dataset and the features

Before any model, there is a record of what happened. Everything the system
learns comes from one event log — one row per tile shown, enriched with what the
shopper did next. This section is the ground floor: what exists, how big it is,
and exactly which columns a model is and is not allowed to read.

## The world, in numbers

| | |
|---|---:|
| Shoppers | 300 |
| Cities · delivery areas | 6 · 16 |
| Products | 115 |
| Aisles (categories) | 14 |
| Behavioural shopper types | 10 |
| Simulated span | ~45 days |
| Impressions logged | ~45,000 |
| Discount tiers the engine can choose | 0 / 5 / 10 / 15 / 20% |
| Rail size (tiles shown per session) | 6 |

## One row, one impression

Every time a tile is shown, one record is written — *before* the shopper reacts
— and then enriched with the outcome:

> `shopper · session · product · aisle · slot · price shown · discount · hour`
> → `clicked? · dwell seconds · added to cart? · purchased? · margin`

That snapshot-before-outcome ordering is not a detail; it is what makes the log
safe to learn from. A feature can never accidentally peek at the click it is
trying to predict, because the feature was frozen before the click existed.

![Of everyone shown a tile, a few reach checkout](../assets/scenes/funnel_people.svg)

## What the model is allowed to see

The inputs fall into six families — roughly thirty-three numbers plus the aisle
label. None of them is a hidden trait; all of them are built from behaviour or
from the public product catalogue.

| Family | Examples | What it captures |
|---|---|---|
| **Shopper** | click-through rate, conversion, recency, dwell, discount-response | how this person behaves in general |
| **Shopper × aisle** | aisle click-share, aisle conversion | which aisles they actually engage |
| **Shopper × item** | times shown, times opened, in-cart | *memory* of this exact product |
| **Product** | price, rating, delivery time, margin, popularity | the facts of the item |
| **Cross** | price-gap vs their usual, observed aisle affinity | how this item fits this person |
| **Context** | hour of day, slot, weekend | when and where it was shown |

Everything is smoothed with a prior, so a brand-new shopper starts at the
population average and moves away from it only as evidence arrives — rather than
swinging wildly on their first click.

## What the model is never allowed to see

![The model only ever sees behaviour, never the traits behind it](../assets/scenes/hidden_traits.svg)

The hidden traits — price sensitivity, discount affinity, the usual shopping
hour, brand loyalty — drive the shopper's responses and are walled off from every
input. A name-blocklist is checked against the model's columns on every fit and
every prediction, so a feature that even mentions a trait raises an error instead
of shipping. A new shopper is *unknown* until their behaviour says otherwise; the
system never hands them a personality it was not entitled to infer.

That wall is the whole reason the experiment can be graded honestly: the world
knows the truth, the model has to earn it from behaviour, and we can always check
one against the other.
