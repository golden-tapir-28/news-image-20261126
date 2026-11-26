#!/usr/bin/env python3
"""THE WORLD - Thursday 26 November 2026.

Renders one day's world news as a single-page newspaper front page,
1024x1024 PNG, using Pillow (already installed in this environment).
No network access. Deterministic: the same code and fonts always
produce the same bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
RED = (139, 26, 26)
GREY = (96, 93, 86)
BAND = (238, 234, 222)
HAIR = (60, 58, 52)

FONT_PATHS = {
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    ],
    "serif_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
}


def font(kind, size):
    for path in FONT_PATHS[kind]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit_font(draw, text, kind, start_size, width):
    """Largest font size (down from start_size) that fits `width`."""
    size = start_size
    while size > 8:
        fnt = font(kind, size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return font(kind, 8)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, leading, fill):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x, y, w, weight=1, fill=INK):
    draw.rectangle([x, y, x + w, y + weight - 1], fill=fill)


def centered(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def story(draw, x, y, w, kicker, headline, body, max_body_lines,
          head_size=21, head_lead=26, body_size=13, body_lead=16):
    """One column story: red kicker, serif headline, sans body."""
    kf = font("sans_bold", 14)
    draw.text((x, y), kicker, font=kf, fill=RED)
    y += 20
    hf = font("serif_bold", head_size)
    hl = wrap(draw, headline, hf, w)
    y = draw_lines(draw, x, y, hl, hf, head_lead, INK)
    y += 4
    bf = font("sans", body_size)
    bl = wrap(draw, body, bf, w)[:max_body_lines]
    y = draw_lines(draw, x, y, bl, bf, body_lead, INK)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30                      # side margin
    CW = W - 2 * M              # 964 content width
    col_w = 305
    gap = 24
    x1, x2, x3 = M, M + col_w + gap, M + 2 * (col_w + gap)

    # ---- top date line -------------------------------------------------
    hline(d, M, 12, CW, 2)
    df = font("sans_bold", 15)
    d.text((M, 19), "THURSDAY 26 NOVEMBER 2026", font=df, fill=INK)
    right = "ONE DAY  •  ONE PAGE  •  35 STORIES"
    rw = d.textlength(right, font=df)
    d.text((W - M - rw, 19), right, font=df, fill=GREY)
    hline(d, M, 42, CW, 1)

    # ---- masthead -------------------------------------------------------
    mf = font("serif_bold", 88)
    mw = d.textlength("THE WORLD", font=mf)
    d.text(((W - mw) / 2, 48), "THE WORLD", font=mf, fill=INK)
    tf = font("serif", 20)
    centered(d, W / 2, 146, "The day's world news, summed up on one page",
             tf, fill=GREY)
    hline(d, M, 172, CW, 3)
    hline(d, M, 178, CW, 1)

    # ---- lead story -----------------------------------------------------
    y = 188
    kf = font("sans_bold", 16)
    d.text((M, y), "NORTH AMERICA  —  THE LEAD", font=kf, fill=RED)
    y += 24
    hf = font("serif_bold", 42)
    lead_head = ("Trump's tariff blitz on 14 economies\n"
                 "rattles world markets")
    y = draw_lines(d, M, y, wrap(d, lead_head, hf, CW), hf, 51, INK)
    y += 6
    bf = font("sans", 16)
    lead_body = (
        "Washington — US trade chief Jamieson Greer proposed sweeping new "
        "tariffs on 14 economies yesterday, with China facing levies of up "
        "to 45% under the 1974 Trade Act, after the Supreme Court struck "
        "down earlier duties. Wall Street slid: the Nasdaq fell nearly 4% "
        "in an AI-led rout and all three major indexes closed down.\n"
        "A second federal judge blocked the birthright-citizenship order; "
        "Macy's 100th Thanksgiving parade was postponed to Saturday by "
        "high winds; a California pier collapsed in huge waves; and "
        "Nvidia's Jensen Huang was reinstated after resigning over affair "
        "reports.")
    y = draw_lines(d, M, y, wrap(d, lead_body, bf, CW), bf, 20, INK)
    y += 7
    # market strip
    d.rectangle([M, y, W - M, y + 30], fill=BAND)
    strip = ("NASDAQ -4% IN AI ROUT   •   ALL THREE US INDEXES DOWN   •   "
             "HUANG REINSTATED AT NVIDIA")
    sf = fit_font(d, strip, "sans_bold", 15, CW - 16)
    sw = d.textlength(strip, font=sf)
    d.text(((W - sw) / 2, y + 8), strip, font=sf, fill=INK)
    y += 42
    hline(d, M, y, CW, 1)

    # ---- middle row: Europe / Middle East / Asia-Pacific --------------
    y += 8
    mid_top = y
    story(d, x1, y, col_w,
          "EUROPE & UKRAINE",
          "Ukraine knocks out five warplanes in deep strike",
          "Ukraine struck the Savasleyka air base, destroying three MiG-31 "
          "jets and two Su-34 bombers, and hit refineries in Samara as "
          "Russian refining fell to a 20-year low. The US approved a "
          "possible $622m F-16 sale for Kyiv; Germany's Merz warned Moscow "
          "is \u201cescalating massively\u201d across Europe.",
          max_body_lines=9)
    story(d, x2, y, col_w,
          "MIDDLE EAST",
          "Houthis hit Saudi refinery; Brent tops $94",
          "Houthi forces claimed strikes on Saudi Arabia's largest "
          "refinery, Ras Tanura, and the Riyadh financial district, "
          "pushing Brent crude above $94 a barrel. In Gaza, an Israeli "
          "strike on the Al-Shati camp killed a family of four and the "
          "death toll reached 74,746. Israeli judges recommended dropping "
          "the most serious charges against Netanyahu.",
          max_body_lines=9)
    story(d, x3, y, col_w,
          "ASIA-PACIFIC",
          "Pakistan's first astronaut reaches Tiangong",
          "Muhammad Zeeshan Ali became the first foreign astronaut aboard "
          "China's Tiangong station. Taiwan shares fell 1,927 points as "
          "the US proposed tariffs of up to 15% on its goods. India marked "
          "Constitution Day and announced a 15,000-crore package for "
          "Nepal; the India-China power gap narrowed to a decade low. "
          "Gukesh faces Sindarov in the World Chess final.",
          max_body_lines=9)
    y = mid_top + 258
    hline(d, M, y, CW, 1)

    # ---- bottom row: Africa / Latin America / World & culture ---------
    y += 8
    bot_top = y
    story(d, x1, y, col_w,
          "AFRICA",
          "ECOWAS approves regional force",
          "ECOWAS approved a roadmap for a regional security force by "
          "end-2027 and an $850m rice programme. A Cairo tanker fire "
          "killed 31.",
          max_body_lines=4, head_size=18, head_lead=22,
          body_size=12, body_lead=15)
    story(d, x2, y, col_w,
          "LATIN AMERICA",
          "Bolsonaro in ICU; hostages freed",
          "Brazil's Jair Bolsonaro was rushed to intensive care with an "
          "acute bowel obstruction. Police freed 20 hostages held 17 "
          "hours in Cartagena. Venezuela signed a $400m deal with Shell.",
          max_body_lines=4, head_size=18, head_lead=22,
          body_size=12, body_lead=15)
    story(d, x3, y, col_w,
          "WORLD & CULTURE",
          "Hera eyes asteroid crater",
          "The Hera spacecraft is set to investigate the asteroid struck "
          "to test Earth's defences. Duran Duran guitarist Andy Taylor "
          "died at 65. COP31 ended without a climate pact.",
          max_body_lines=4, head_size=18, head_lead=22,
          body_size=12, body_lead=15)
    y = bot_top + 136
    hline(d, M, y, CW, 1)

    # ---- In brief --------------------------------------------------------
    y += 7
    bf2 = font("sans_bold", 15)
    d.text((M, y), "IN BRIEF", font=bf2, fill=RED)
    y += 21
    briefs = [
        "US unveils F-15EX fighters at Kadena, Okinawa.",
        "Bangladesh raises garment minimum wage 36%.",
        "Flipkart CEO to step down in December.",
        "Trump to headline TSMC groundbreaking, 4 Dec.",
        "CAS reinstates Senegal's 2025 AFCON final win.",
        "Ghana win Amputee Football World Cup, 1-0.",
        "US tightens remote AI chip access rules.",
        "Man United denied at Sporting.",
        "Sooryavanshi hits 204 off 53 balls vs UAE.",
        "India approves 11,000-crore scheme; 6,000 IIT seats.",
        "WHO chief visits Cuba, pledges $2m for vaccines.",
    ]
    rows = (len(briefs) + 2) // 3
    for i, item in enumerate(briefs):
        col = i // rows
        row = i % rows
        bx = M + col * (col_w + gap)
        by = y + row * 15
        text = "\u2022  " + item
        bf3 = fit_font(d, text, "sans", 12, col_w)
        d.text((bx, by), text, font=bf3, fill=INK)
    y += rows * 15 + 7
    hline(d, M, y, CW, 2)

    # ---- footer ----------------------------------------------------------
    ff = font("sans", 11)
    foot = ("THE WORLD — 35 stories from 7 regions  •  All events reported "
            "25-26 November 2026")
    centered(d, W / 2, y + 6, foot, ff, fill=GREY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
