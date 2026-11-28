"""Illustrative scene drawings (SVG) that make the experiment easy to picture:
shopper personas, the app rail they see, a notification, the funnel as people,
and the 'hidden traits' idea. White background, one shared visual language.

    python scripts/build_scenes.py   ->  ../assets/scenes/*.svg
"""
from __future__ import annotations
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "scenes"
OUT.mkdir(parents=True, exist_ok=True)

INK, MUTE, HAIR = "#1f2a37", "#6b7280", "#e5e7eb"
CLAY, NAVY, TEAL, PLUM, RED, BLUE, GREY = "#c6762e", "#2b4a7a", "#109184", "#6d4c7d", "#b4452e", "#3b6fb0", "#94a3b8"
TINT = {CLAY: "#f9f1e8", NAVY: "#eef2f8", TEAL: "#e7f3f1", PLUM: "#f1ecf4", RED: "#fbeeeb", BLUE: "#eef3fa", GREY: "#f3f4f6"}
FONT = "font-family=\"'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif\""


def head(w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {FONT}>'
            '<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%">'
            '<feDropShadow dx="0" dy="2" stdDeviation="5" flood-color="#1f2a37" flood-opacity="0.10"/></filter>'
            '<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#64748b"/></marker></defs>'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>')


def eyebrow(x, y, tag, title):
    return (f'<text x="{x}" y="{y}" fill="{TEAL}" font-size="14" font-weight="700" letter-spacing="2.5">{tag}</text>'
            f'<text x="{x}" y="{y+34}" fill="{INK}" font-size="25" font-weight="700">{title}</text>')


def person(cx, top, color, sw=3.6):
    r = 12
    return (f'<g stroke="{color}" stroke-width="{sw}" stroke-linecap="round" fill="none">'
            f'<circle cx="{cx}" cy="{top}" r="{r}" fill="{color}" stroke="none"/>'
            f'<line x1="{cx}" y1="{top+r}" x2="{cx}" y2="{top+r+34}"/>'
            f'<line x1="{cx-18}" y1="{top+r+14}" x2="{cx+18}" y2="{top+r+14}"/>'
            f'<line x1="{cx}" y1="{top+r+34}" x2="{cx-14}" y2="{top+r+58}"/>'
            f'<line x1="{cx}" y1="{top+r+34}" x2="{cx+14}" y2="{top+r+58}"/></g>')


def tiny(cx, cy, color):
    return (f'<g fill="{color}"><circle cx="{cx}" cy="{cy}" r="4.3"/>'
            f'<path d="M{cx-6} {cy+16} a6 6 0 0 1 12 0 z"/></g>')


def meter(x, y, label, level, color):
    w = 104
    return (f'<text x="{x}" y="{y+8}" fill="{MUTE}" font-size="11">{label}</text>'
            f'<rect x="{x+58}" y="{y}" width="{w}" height="9" rx="4.5" fill="#eef0f3"/>'
            f'<rect x="{x+58}" y="{y}" width="{round(w*level)}" height="9" rx="4.5" fill="{color}"/>')


# ---------------------------------------------------------------- personas
def personas():
    data = [
        (CLAY, "Bargain hunter", "Waits for offers,", "converts on a discount", [("Price", .9), ("Deal", .9), ("Loyal", .1), ("Msgs", .7)]),
        (NAVY, "Brand loyalist", "Same brands,", "ignores the rest", [("Price", .2), ("Deal", .2), ("Loyal", .85), ("Msgs", .35)]),
        (TEAL, "Explorer", "Opens a lot,", "buys a little", [("Price", .45), ("Deal", .45), ("Loyal", .15), ("Msgs", .6)]),
        (PLUM, "Convenience", "In and out,", "quick checkout", [("Price", .25), ("Deal", .25), ("Loyal", .5), ("Msgs", .35)]),
        (RED, "Promo-fatigued", "Tunes out discounts", "and notifications", [("Price", .5), ("Deal", .1), ("Loyal", .5), ("Msgs", .08)]),
    ]
    W, H = 1200, 540
    s = [head(W, H), eyebrow(40, 56, "THE CAST", "Five kinds of shopper, each with hidden traits")]
    x0 = 30
    for color, name, b1, b2, meters in data:
        cx = x0 + 110
        s.append(f'<g filter="url(#sh)"><rect x="{x0}" y="150" width="220" height="330" rx="16" '
                 f'fill="#ffffff" stroke="{HAIR}" stroke-width="1.5"/>'
                 f'<rect x="{x0}" y="150" width="220" height="8" rx="4" fill="{color}"/></g>')
        s.append(f'<rect x="{x0}" y="150" width="220" height="70" fill="{TINT[color]}" opacity="0.6"/>')
        s.append(person(cx, 182, color))
        s.append(f'<text x="{cx}" y="285" text-anchor="middle" fill="{INK}" font-size="16" font-weight="700">{name}</text>')
        s.append(f'<text x="{cx}" y="306" text-anchor="middle" fill="{MUTE}" font-size="11.5">{b1}</text>')
        s.append(f'<text x="{cx}" y="321" text-anchor="middle" fill="{MUTE}" font-size="11.5">{b2}</text>')
        yy = 348
        for lab, lv in meters:
            s.append(meter(x0 + 20, yy, lab, lv, color)); yy += 30
        x0 += 232
    s.append("</svg>")
    (OUT / "personas.svg").write_text("".join(s), encoding="utf-8")
    print("  personas.svg")


# ---------------------------------------------------------------- app rail
def app_rail():
    W, H = 760, 620
    s = [head(W, H), eyebrow(40, 56, "WHAT THEY SEE", "The storefront rail, personalised per shopper")]
    # phone
    px, py, pw, ph = 250, 110, 300, 470
    s.append(f'<g filter="url(#sh)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="34" '
             f'fill="#ffffff" stroke="{INK}" stroke-width="2.4"/></g>')
    s.append(f'<rect x="{px+120}" y="{py+14}" width="60" height="7" rx="3.5" fill="{HAIR}"/>')
    s.append(f'<text x="{px+22}" y="{py+56}" fill="{INK}" font-size="19" font-weight="800">Nimbus</text>')
    s.append(f'<text x="{px+pw-22}" y="{py+56}" text-anchor="end" fill="{TEAL}" font-size="12" font-weight="700">10 min</text>')
    s.append(f'<rect x="{px+20}" y="{py+70}" width="{pw-40}" height="30" rx="15" fill="{TINT[GREY]}" stroke="{HAIR}"/>')
    s.append(f'<text x="{px+36}" y="{py+90}" fill="{MUTE}" font-size="12">Search for milk, snacks …</text>')
    s.append(f'<text x="{px+22}" y="{py+132}" fill="{INK}" font-size="13" font-weight="700">For you</text>')
    tiles = [(CLAY, "Dark choc", "₹82", "15% off"), (TEAL, "Oat milk", "₹62", None),
             (NAVY, "Cold brew", "₹150", "10% off"), (PLUM, "Banana 1kg", "₹48", None),
             (BLUE, "Chips", "₹30", "5% off"), (RED, "Protein bar", "₹199", None)]
    tx, ty, tw, th = px + 20, py + 146, (pw - 54) / 2, 95
    for i, (c, name, price, badge) in enumerate(tiles):
        gx = tx + (i % 2) * (tw + 14); gy = ty + (i // 2) * (th + 12)
        s.append(f'<rect x="{gx}" y="{gy}" width="{tw}" height="{th}" rx="12" fill="#ffffff" stroke="{HAIR}" stroke-width="1.4"/>')
        s.append(f'<rect x="{gx+10}" y="{gy+10}" width="{tw-20}" height="38" rx="8" fill="{TINT[c]}"/>')
        s.append(f'<circle cx="{gx+28}" cy="{gy+29}" r="11" fill="{c}" opacity="0.85"/>')
        s.append(f'<text x="{gx+12}" y="{gy+66}" fill="{INK}" font-size="11.5" font-weight="600">{name}</text>')
        s.append(f'<text x="{gx+12}" y="{gy+84}" fill="{INK}" font-size="12" font-weight="800">{price}</text>')
        if badge:
            s.append(f'<rect x="{gx+tw-58}" y="{gy+70}" width="52" height="18" rx="9" fill="{TINT[CLAY]}" stroke="{CLAY}" stroke-width="1"/>')
            s.append(f'<text x="{gx+tw-32}" y="{gy+83}" text-anchor="middle" fill="{CLAY}" font-size="9.5" font-weight="700">{badge}</text>')
    s.append(f'<text x="{px+pw/2}" y="{py+ph+30}" text-anchor="middle" fill="{MUTE}" font-size="12.5" font-style="italic">'
             'every tile is ranked and priced for this shopper, not the average one</text>')
    s.append("</svg>")
    (OUT / "app_rail.svg").write_text("".join(s), encoding="utf-8")
    print("  app_rail.svg")


def _mini_phone(s, px, py, pw, ph, title, tcolor):
    s.append(f'<g filter="url(#sh)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="28" '
             f'fill="#ffffff" stroke="{INK}" stroke-width="2.2"/></g>')
    s.append(f'<rect x="{px+pw/2-26}" y="{py+12}" width="52" height="6" rx="3" fill="{HAIR}"/>')
    s.append(f'<text x="{px+pw/2}" y="{py-14}" text-anchor="middle" fill="{tcolor}" font-size="15" font-weight="700">{title}</text>')


# ------------------------------------------------------------- notification
def notification():
    W, H = 900, 560
    s = [head(W, H), eyebrow(40, 56, "WHAT TO SEND", "Blast everyone, or interrupt only when it's worth it")]
    # left: blast
    _mini_phone(s, 120, 150, 280, 340, "Generic blast", RED)
    s.append(f'<rect x="150" y="200" width="220" height="92" rx="14" fill="{TINT[GREY]}" stroke="{HAIR}"/>')
    s.append(f'<circle cx="176" cy="226" r="12" fill="{GREY}"/>')
    s.append(f'<text x="198" y="222" fill="{INK}" font-size="12.5" font-weight="700">Nimbus</text>')
    s.append(f'<text x="166" y="256" fill="{INK}" font-size="12.5">Today’s deals are live!</text>')
    s.append(f'<text x="166" y="276" fill="{MUTE}" font-size="11.5">Shop now — groceries in minutes</text>')
    s.append(f'<text x="260" y="360" text-anchor="middle" fill="{RED}" font-size="13" font-weight="700">✕ dismissed</text>')
    s.append(f'<text x="260" y="384" text-anchor="middle" fill="{MUTE}" font-size="11.5">sent to all · opened 15%</text>')
    # right: targeted
    _mini_phone(s, 500, 150, 280, 340, "Targeted", TEAL)
    s.append(f'<rect x="530" y="200" width="220" height="92" rx="14" fill="{TINT[TEAL]}" stroke="{TEAL}" stroke-width="1.3"/>')
    s.append(f'<circle cx="556" cy="226" r="12" fill="{TEAL}"/>')
    s.append(f'<text x="578" y="222" fill="{INK}" font-size="12.5" font-weight="700">Nimbus</text>')
    s.append(f'<text x="546" y="256" fill="{INK}" font-size="12.5">Your oat milk is due —</text>')
    s.append(f'<text x="546" y="276" fill="{MUTE}" font-size="11.5">back in 10 min, 10% off today</text>')
    s.append(f'<text x="640" y="360" text-anchor="middle" fill="{TEAL}" font-size="13" font-weight="700">✓ clicked</text>')
    s.append(f'<text x="640" y="384" text-anchor="middle" fill="{MUTE}" font-size="11.5">sent to few · opened 35%</text>')
    s.append(f'<text x="{W/2}" y="525" text-anchor="middle" fill="{MUTE}" font-size="12.5" font-style="italic">'
             'the fixed loop stays quiet unless the message is likely to land</text>')
    s.append("</svg>")
    (OUT / "notification.svg").write_text("".join(s), encoding="utf-8")
    print("  notification.svg")


# ----------------------------------------------------------- funnel people
def funnel_people():
    W, H = 1000, 540
    s = [head(W, H), eyebrow(40, 56, "THE FUNNEL", "Of everyone shown a tile, a few reach checkout")]
    tiers = [("Impression", 20, TEAL, "shown a tile"), ("Click", 11, BLUE, "opened it"),
             ("Add to cart", 5, PLUM, "considered it"), ("Purchase", 2, CLAY, "bought it")]
    y = 150
    for name, n, c, note in tiers:
        row_w = n * 34
        x = 120 + (20 * 34 - row_w) / 2
        for i in range(n):
            s.append(tiny(x + i * 34 + 10, y + 12, c))
        s.append(f'<text x="80" y="{y+18}" text-anchor="end" fill="{INK}" font-size="14" font-weight="700">{name}</text>')
        s.append(f'<text x="{120+20*34+24}" y="{y+12}" fill="{INK}" font-size="14" font-weight="700">{int(n/20*100)}%</text>')
        s.append(f'<text x="{120+20*34+24}" y="{y+30}" fill="{MUTE}" font-size="11">{note}</text>')
        y += 92
    s.append(f'<text x="{W/2}" y="510" text-anchor="middle" fill="{MUTE}" font-size="12.5" font-style="italic">'
             'each person is a shopper; the drop at every step is where personalisation earns its keep</text>')
    s.append("</svg>")
    (OUT / "funnel_people.svg").write_text("".join(s), encoding="utf-8")
    print("  funnel_people.svg")


# ------------------------------------------------------------ hidden traits
def hidden_traits():
    W, H = 1040, 520
    s = [head(W, H), eyebrow(40, 56, "THE SECRET", "The model only ever sees behaviour, never the traits behind it")]
    # shopper
    s.append(person(170, 250, PLUM))
    s.append(f'<text x="170" y="360" text-anchor="middle" fill="{INK}" font-size="14" font-weight="700">a shopper</text>')
    # thought bubble
    s.append(f'<g filter="url(#sh)"><rect x="60" y="120" width="300" height="120" rx="18" fill="{TINT[PLUM]}" stroke="{PLUM}" stroke-width="1.5"/></g>')
    s.append(f'<circle cx="150" cy="252" r="7" fill="{TINT[PLUM]}" stroke="{PLUM}"/>')
    s.append(f'<circle cx="135" cy="268" r="4.5" fill="{TINT[PLUM]}" stroke="{PLUM}"/>')
    for i, t in enumerate(["\U0001f512 price sensitivity", "\U0001f512 usual shopping hour", "\U0001f512 discount affinity", "\U0001f512 brand loyalty"]):
        s.append(f'<text x="82" y="{152+i*24}" fill="{PLUM}" font-size="13" font-weight="600">{t}</text>')
    # barrier
    s.append(f'<line x1="470" y1="110" x2="470" y2="420" stroke="{RED}" stroke-width="2" stroke-dasharray="7 6"/>')
    s.append(f'<text x="470" y="440" text-anchor="middle" fill="{RED}" font-size="12.5" font-weight="700" font-style="italic">never shared</text>')
    # model box
    s.append(f'<g filter="url(#sh)"><rect x="560" y="150" width="420" height="200" rx="18" fill="#ffffff" stroke="{TEAL}" stroke-width="2"/>'
             f'<rect x="560" y="150" width="420" height="46" rx="18" fill="{TEAL}"/><rect x="560" y="176" width="420" height="20" fill="{TEAL}"/></g>')
    s.append(f'<text x="770" y="180" text-anchor="middle" fill="#ffffff" font-size="16" font-weight="700">What the model sees</text>')
    for i, t in enumerate(["✓  clicks, carts, purchases", "✓  prices shown and paid", "✓  aisles and items opened", "✓  hour of day, repeat views"]):
        s.append(f'<text x="588" y="{232+i*28}" fill="{INK}" font-size="14">{t}</text>')
    s.append(f'<path d="M300 250 H 455" fill="none" stroke="#64748b" stroke-width="2.2" marker-end="url(#ar)"/>')
    s.append(f'<text x="378" y="240" text-anchor="middle" fill="{MUTE}" font-size="12" font-style="italic">behaviour only</text>')
    s.append("</svg>")
    (OUT / "hidden_traits.svg").write_text("".join(s), encoding="utf-8")
    print("  hidden_traits.svg")


if __name__ == "__main__":
    personas(); app_rail(); notification(); funnel_people(); hidden_traits()
    print("scenes done")
