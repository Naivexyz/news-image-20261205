#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024).

Every story below was verified against a named source on 5 Dec 2026
(UTC 02:47 / Beijing 10:47). Nothing is invented.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 24, 34)           # near-black
NAVY = (14, 30, 51)          # masthead
RED = (178, 34, 34)          # kicker / accents
GOLD = (201, 162, 39)        # date line
GREY = (96, 100, 108)        # sources
RULE = (180, 172, 155)       # hairlines
CARD = (255, 255, 255)       # secondary cards
STAT_BG = (232, 226, 210)    # stat strip

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(d, y, text, f, fill, x0=0, x1=W):
    d.text(((x0 + x1 - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    draw_center(d, 16, "THE WORLD IN ONE IMAGE", font(SERIF, 46), (250, 247, 240))
    draw_center(d, 74, "SATURDAY,  5  DECEMBER  2026", font(SANS_B, 24), GOLD)
    d.rectangle([0, 118, W, 124], fill=RED)

    # ---------- headline ----------
    y = 142
    draw_center(d, y, "CRYPTO  •  MARKETS", font(SANS_B, 22), RED)
    y = 172
    draw_center(d, y, "BITCOIN CRASHES", font(SERIF, 76), INK)
    y = 252
    draw_center(d, y, "BELOW $50,000", font(SERIF, 76), RED)
    y = 336
    deck = ("First time since August 2024 — down about 60% from its October 2025 "
            "record high of $126,210. The trigger: a U.S. warning that advances "
            "in AI could one day break the cryptography securing crypto.")
    for line in wrap(d, deck, font(SANS, 23), 920):
        draw_center(d, y, line, font(SANS, 23), (52, 58, 68))
        y += 29

    # ---------- stat strip ----------
    stats = [
        ("$49,581", "price, 18:35 GMT — down 7.6% on the day"),
        ("-60%", "from the $126,210 all-time high"),
        ("$1.45B", "long positions liquidated in 24 hours"),
        ("$6.2B", "record ETF outflows in November"),
    ]
    sy = 440
    d.rectangle([40, sy, W - 40, sy + 70], fill=STAT_BG)
    cw = (W - 80) // 4
    for i, (num, lab) in enumerate(stats):
        cx = 40 + i * cw
        if i:
            d.line([cx, sy + 10, cx, sy + 60], fill=RULE, width=2)
        draw_center(d, sy + 8, num, font(SANS_B, 26), RED, cx, cx + cw)
        for j, line in enumerate(wrap(d, lab, font(SANS, 15), cw - 24)):
            draw_center(d, sy + 38 + j * 18, line, font(SANS, 15), (52, 58, 68),
                        cx, cx + cw)
    d.text((40, sy + 78), "Sources: Moneycontrol · Investopedia · BeInCrypto · CoinGlass",
           font=font(SANS, 14), fill=GREY)

    # ---------- secondary stories, 2 x 2 ----------
    cards = [
        ("U.S. ECONOMY", "America shed 6,000 jobs in November",
         "Far below the 90,000 expected. Jobless rate fell to 4.0% as workers "
         "left the labour force. Fed meets Dec 8-9.",
         "Reuters / U.S. Bureau of Labor Statistics"),
        ("TECHNOLOGY", "NSA: go post-quantum — now",
         "Anthropic and other tech giants backed the shift; Bitcoin Core aims "
         "to draft proposals by January 2027.",
         "Investopedia / NSA"),
        ("EUROPE", "Lagarde elected chair of the World Economic Forum",
         "The ECB president takes the top job at Davos after the Forum's board "
         "voted unanimously on Friday.",
         "Xinhua"),
        ("ECONOMY", "OECD: global growth seen at 3.2% in 2026",
         "The world economy holds steady into next year despite trade strains "
         "and this week's rout, the OECD said.",
         "OECD via Xinhua"),
    ]
    gy = 542
    ch, gap = 144, 12
    for idx, (tag, head, detail, src) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x0 = 40 + col * ((W - 80 - gap) // 2 + gap)
        x1 = x0 + (W - 80 - gap) // 2
        y0 = gy + row * (ch + gap)
        d.rectangle([x0, y0, x1, y0 + ch], fill=CARD, outline=RULE, width=2)
        d.rectangle([x0, y0, x0 + 6, y0 + ch], fill=RED)
        tx = x0 + 20
        d.text((tx, y0 + 10), tag, font=font(SANS_B, 15), fill=RED)
        hy = y0 + 32
        for line in wrap(d, head, font(SANS_B, 21), x1 - tx - 14)[:2]:
            d.text((tx, hy), line, font=font(SANS_B, 21), fill=INK)
            hy += 26
        dy = hy + 2
        for line in wrap(d, detail, font(SANS, 14), x1 - tx - 14)[:2]:
            d.text((tx, dy), line, font=font(SANS, 14), fill=(52, 58, 68))
            dy += 18
        d.text((tx, y0 + ch - 19), "Source: " + src, font=font(SANS, 13), fill=GREY)

    # ---------- in brief ----------
    by = gy + 2 * ch + gap + 14
    d.text((40, by), "IN BRIEF", font=font(SANS_B, 20), fill=RED)
    d.line([150, by + 12, W - 40, by + 12], fill=RULE, width=2)
    briefs = [
        "U.S. forces destroyed a 2nd Iranian sea drone laying mines in the Strait of Hormuz — CENTCOM.",
        "At least 62 killed in unrest in Indonesia's Papua region, police say.",
        "Five die in a fire at Russia's nuclear research centre in Sarov; no radiation risk, officials say.",
        "Ebola outbreak passes 12,500 cases with 6,166 deaths — Africa CDC.",
    ]
    yy = by + 30
    for b in briefs:
        d.text((40, yy), "•", font=font(SANS_B, 16), fill=RED)
        lines = wrap(d, b, font(SANS, 16), W - 110)
        for j, line in enumerate(lines):
            d.text((62, yy + j * 21), line, font=font(SANS, 16), fill=(38, 44, 54))
        yy += 21 * len(lines) + 3

    # ---------- footer ----------
    d.line([40, H - 32, W - 40, H - 32], fill=RULE, width=2)
    d.text((40, H - 26),
           "All figures as reported on 5 December 2026. Sources: Reuters · Investopedia · Moneycontrol · Xinhua · BLS.",
           font=font(SANS, 13), fill=GREY)

    img.save(OUT)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
