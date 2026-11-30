"""Build the final presentation (Presentation 3, December 2026) as an editable .pptx.

Follows review/feedback/FINAL_PRESENTATION_STORYLINE.md (version 2), written after the Presentation 2
grade: four separate sections in order (Introduction, Methods, Results, Discussion), each slide
marked with its section; titles that state the point as a full sentence; every figure and table
numbered; Kylie Bemis's questions answered on the slides. 15 minutes: 18 main slides, backups after.
Every number on a slide is read from, or checked against, the result files below.

Reads:  slides/fig/ (run slides/fig_talk.py and slides/fig_final.py first), results/stakes_by_year.csv,
        results/stakes_cases.csv, results/adcvd_episodes_collapsed.csv, results/review_queue_watchlist.csv,
        results/review_queue_eval.csv, results/review_queue_capacity.csv, results/review_queue_checkpoints.csv,
        results/recovery_benchmark_fall20.csv, results/model_family_check.csv, results/feature_ladder.csv,
        results/model_importance.csv, results/model_recalibration.csv, results/window_sensitivity.csv,
        frozen_forecast.csv (read only)
Writes: slides/Mandadi_Khalsa_Presentation3.pptx
Run:    python3 slides/build_deck3.py
"""
import os
import sys

import pandas as pd
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

sys.path.insert(0, ".")  # the shared modules are at the repo root
import modeling as M  # noqa: E402

INK = RGBColor(0x14, 0x16, 0x1A)
GREY = RGBColor(0x6E, 0x73, 0x7C)
RED = RGBColor(0xC8, 0x10, 0x2E)
PALE = RGBColor(0xF3, 0xF4, 0xF6)
PINK = RGBColor(0xFB, 0xE7, 0xEA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
W, H = 13.333, 7.5
FOOT = "RAHUL REDDY MANDADI   +   RAUNAKSINGH KHALSA"
FIG = "slides/fig"
FONT = "Avenir Next"
X0, CW = 0.75, 11.83
Y_FOOT, Y_RULE, Y_HEAD, Y_BODY, Y_TAKE = 0.32, 0.74, 0.92, 2.15, 6.40
SECTIONS = ["INTRODUCTION", "METHODS", "RESULTS", "DISCUSSION"]
OUT = "slides/Mandadi_Khalsa_Presentation3.pptx"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
prs.core_properties.author = "Rahul Reddy Mandadi and Raunaksingh Khalsa"
prs.core_properties.last_modified_by = "Rahul Reddy Mandadi"
prs.core_properties.title = "Borrowed or Real? Which import declines last after a U.S. trade duty"
prs.core_properties.comments = ""
BLANK = prs.slide_layouts[6]


# ================================================================ helpers
def txt(slide, text, x, y, w, h, size, bold=False, color=INK, align=PP_ALIGN.LEFT, italic=False,
        spacing=1.0):
    """A text box. **segments** render bold and in ink; everything else takes the passed colour."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        for j, seg in enumerate(line.split("**")):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            r.font.size = Pt(size)
            r.font.bold = bold or (j % 2 == 1)
            r.font.italic = italic
            r.font.color.rgb = INK if (j % 2 == 1) else color
            r.font.name = FONT
    return tb


def rule(s, y):
    ln = s.shapes.add_connector(1, Inches(X0), Inches(y), Inches(X0 + CW), Inches(y))
    ln.line.color.rgb = GREY
    ln.line.width = Pt(0.75)


def chrome(s, section=None, names=True):
    """Section marker top left (the current one in red), names top right, a rule under both."""
    if section:
        tb = s.shapes.add_textbox(Inches(X0), Inches(Y_FOOT), Inches(6.2), Inches(0.30))
        p = tb.text_frame.paragraphs[0]
        for n, name in enumerate(SECTIONS, 1):
            r = p.add_run()
            r.text = f"{n} {name}" + ("      " if n < len(SECTIONS) else "")
            r.font.size, r.font.name = Pt(10), FONT
            r.font.bold = n == section
            r.font.color.rgb = RED if n == section else GREY
    if names:
        txt(s, FOOT, 6.6, Y_FOOT, 5.98, 0.30, 9, color=GREY, align=PP_ALIGN.RIGHT)
    rule(s, Y_RULE)


def slide(title, section, notes):
    """A slide with its section marker and a sentence title of at most two lines."""
    if len(title) > 108:
        raise SystemExit(f"title is {len(title)} characters, over two lines at 26pt: {title!r}")
    s = prs.slides.add_slide(BLANK)
    chrome(s, section)
    txt(s, title, X0, Y_HEAD, CW, 1.05, 26, bold=True, spacing=0.95)
    s.notes_slide.notes_text_frame.text = notes
    return s


def caption(s, text, y=Y_TAKE):
    rule(s, y - 0.12)
    txt(s, text, X0, y, CW, 0.85, 15, color=GREY, spacing=1.08)


def picture(s, fig, x=None, top=Y_BODY, maxw=CW, maxh=None):
    p = f"{FIG}/{fig}"
    iw, ih = Image.open(p).size
    maxh = maxh or (Y_TAKE - 0.25 - top)
    wid = min(maxw, maxh * iw / ih)
    hei = wid * ih / iw
    x = (W - wid) / 2 if x is None else x
    s.shapes.add_picture(p, Inches(x), Inches(top), width=Inches(wid), height=Inches(hei))
    return wid, hei


def bullets(s, items, top=Y_BODY, size=20, step=0.95, x=X0 + 0.1, w=CW - 0.3, floor=Y_TAKE - 0.15):
    """Bullets with an estimated wrap, so a long one does not draw over the next."""
    per_line = int(w * 72 / (size * 0.47))
    y = top
    for b in items:
        txt(s, b, x, y, w, 0.8, size, color=GREY, spacing=1.08)
        lines = sum(max(1, -(-len(seg) // per_line)) for seg in b.replace("**", "").split("\n"))
        y += step + (size * 1.08 / 72 + 0.02) * (lines - 1)
    if y - step + size * 1.1 / 72 > floor:
        raise SystemExit(f"bullets run to {y - step:.2f}in, past {floor:.2f}in: {items[0][:40]!r}")


def boxes(s, items, top=Y_BODY, height=3.6, size=17, gap=0.35):
    """Side-by-side grey boxes, each with a red heading and a grey body."""
    n = len(items)
    bw = (CW - gap * (n - 1)) / n
    for i, (head, body) in enumerate(items):
        bx = X0 + i * (bw + gap)
        box = s.shapes.add_shape(1, Inches(bx), Inches(top), Inches(bw), Inches(height))
        box.fill.solid()
        box.fill.fore_color.rgb = PALE
        box.line.fill.background()
        box.shadow.inherit = False
        txt(s, head, bx + 0.25, top + 0.18, bw - 0.5, 0.5, 20, bold=True, color=RED)
        txt(s, body, bx + 0.25, top + 0.78, bw - 0.5, height - 0.9, size, color=GREY, spacing=1.12)


def table(s, rows, x, y, widths, size=15, head_size=13, row_h=0.42, head_h=0.55, mark=(), left=(0,)):
    """A plain table: grey header row; rows in `mark` are shaded pink and set in red."""
    tb = s.shapes.add_table(len(rows), len(widths), Inches(x), Inches(y), Inches(sum(widths)),
                            Inches(head_h + row_h * (len(rows) - 1))).table
    tb.first_row = tb.horz_banding = False
    for j, wd in enumerate(widths):
        tb.columns[j].width = Inches(wd)
    for i, row in enumerate(rows):
        tb.rows[i].height = Inches(head_h if i == 0 else row_h)
        for j, val in enumerate(row):
            cell = tb.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PALE if i == 0 else PINK if i in mark else WHITE
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.margin_left = cell.margin_right = Inches(0.08)
            tf = cell.text_frame
            tf.word_wrap = True
            tf.text = ""
            for k, line in enumerate(str(val).split("\n")):
                p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.LEFT if j in left else PP_ALIGN.CENTER
                for m, seg in enumerate(line.split("**")):
                    if not seg:
                        continue
                    r = p.add_run()
                    r.text = seg
                    r.font.name = FONT
                    r.font.size = Pt(head_size if i == 0 else size)
                    r.font.bold = i == 0 or i in mark or m % 2 == 1
                    r.font.color.rgb = GREY if i == 0 else RED if i in mark else INK
    return tb


def pct(v):
    return f"{100 * v:.0f}%"


# ================================================================ numbers, read from the result files
# stakes: imports from the named country in the named products, 12 months before each duty, 2016 to
# 2025, an upper bound; the 2024 aluminum case (96 catch-all codes) left out (measure/stakes_check.py)
st_ = pd.read_csv("results/stakes_by_year.csv")
sc_ = pd.read_csv("results/stakes_cases.csv").query("2016 <= year <= 2025")
assert round((st_.pre12_bn - st_.aluminum_2024_bn).mean()) == 17
assert round(sc_.pre12.median() / 1e6, -1) == 90

ep = pd.read_csv("results/adcvd_episodes_collapsed.csv")
assert len(ep) == 502
months = sorted(f[:7] for f in os.listdir("panel/hs8") if f.endswith(".parquet"))
assert (months[0], months[-1], len(months)) == ("2015-01", "2026-08", 140)

# outcomes by month 18, one count per case (Fig. 6; report Table 2)
bm = pd.read_csv("results/recovery_benchmark_fall20.csv").set_index(["sample", "measure"]).value
LAST = bm[("real", "not recovered")] + bm[("real", "exited")]
LAST_FAKE = bm[("placebo", "not recovered")] + bm[("placebo", "exited")]
assert (pct(LAST), pct(LAST_FAKE), pct(bm[("real", "exited")])) == ("57%", "21%", "16%")
assert (round(100 * bm[("real", "KM recovered by 12")]), round(100 * bm[("real", "KM recovered by 18")])) == (23, 25)

# the 44 lists at one in five (Fig. 8)
wl = pd.read_csv("results/review_queue_watchlist.csv", dtype={"hs8": str})
wl["hs8"] = wl.hs8.str.zfill(8)
lm = sorted(wl.decision_month.unique())
assert (len(lm), lm[0], lm[-1]) == (44, "2020-06", "2025-06")
ev = pd.read_csv("results/review_queue_eval.csv")
ev = ev[(ev.capacity == 0.2) & (ev.measure == "precision")]
main = ev[ev.weighting == "relationship"].set_index("ranking")
P_MOD, P_DROP, P_RAND = (main.value[k] for k in ["forecast (boosting)", "latest share", "historical rate"])
LEAD = main.loc["forecast (boosting)"]
assert (pct(P_MOD), pct(P_DROP), pct(P_RAND)) == ("82%", "70%", "62%")
assert (round(100 * LEAD["diff_vs_latest share"], 1), round(100 * LEAD["lo_vs_latest share"], 1),
        round(100 * LEAD["hi_vs_latest share"], 1)) == (12.0, 3.9, 15.7)
cap = pd.read_csv("results/review_queue_capacity.csv").query("L == 4 and capacity == 0.2")
cap = cap.set_index("ranking")
assert (int(cap.relationships.iloc[0]), int(cap.cases.iloc[0])) == (936, 198)
CHECKS = 0.2 * int(cap.relationships.iloc[0])  # one fifth of each list, summed over the 44 lists (report 3.4)
assert round(CHECKS) == 187
assert (round(CHECKS * P_MOD), round(CHECKS * P_DROP)) == (154, 132)

# checks (Table 2)
alu = ev[ev.weighting == "relationship, largest group left out"].set_index("ranking").value
cp = pd.read_csv("results/review_queue_checkpoints.csv").query("capacity == 0.2").set_index(["L", "ranking"]).precision
fam = pd.read_csv("results/model_family_check.csv").query("capacity == 0.2").set_index("model")
OTHERS = fam.loc[["random forest", "logistic", "elastic net"]]
assert (OTHERS.minus_boosting_lo < 0).all() and (OTHERS.minus_boosting_hi > 0).all()
FAM_ALL = fam.precision[["boosting", "random forest", "logistic", "elastic net"]]
lad = pd.read_csv("results/feature_ladder.csv").query("model == 'boosting'").set_index("step").precision20
win = pd.read_csv("results/window_sensitivity.csv")
assert win.report_window.sum() == 1 and (win.lead_lo > 0).all()
cpc = pd.read_csv("results/review_queue_capacity.csv").query("L == 4 and ranking == 'forecast (boosting)'")
assert len(cpc) == 10 and (cpc.vs_latest_lo > 0).all()
CHECK_ROWS = [
    ["Main result: month 4, top fifth of each list", pct(P_MOD), pct(P_DROP)],
    ["Without the largest case (aluminum extrusions, about half the entries)",
     pct(alu["forecast (boosting)"]), pct(alu["latest share"])],
    ["Forecast at month 6 instead of month 4", pct(cp[(6, "forecast (boosting)")]), pct(cp[(6, "latest share")])],
    ["Forecast at month 8 instead of month 4", pct(cp[(8, "forecast (boosting)")]), pct(cp[(8, "latest share")])],
    ["Four kinds of model: boosting, random forest, logistic regression, elastic net",
     f"{100 * FAM_ALL.min():.0f} to {pct(FAM_ALL.max())}", pct(fam.precision["latest share"])],
    ["Before level from months 18-13 moved as late as 12-7 before the duty",
     f"{100 * win.precision_model.min():.0f} to {pct(win.precision_model.max())}",
     f"{100 * win.precision_latest_share.min():.0f} to {pct(win.precision_latest_share.max())}"],
    ["Checking 5% to 50% of each list instead of one fifth", "always ahead", "(Fig. 8)"],
]
assert [r[1:] for r in CHECK_ROWS[:6]] == [["82%", "70%"], ["89%", "77%"], ["88%", "76%"], ["89%", "81%"],
                                           ["81 to 84%", "70%"], ["77 to 82%", "64 to 70%"]], CHECK_ROWS
assert [round(100 * lad[k]) for k in ["a case facts", "b + latest share"]] == [71, 83]
assert (round(100 * win.lead.min()), round(100 * win.lead.max())) == (10, 13)
assert (round(100 * win.lasting.min()), round(100 * win.lasting.max())) == (54, 57)

# permutation importance: the latest share against the next input (forecast/model_explain.py)
imp = pd.read_csv("results/model_importance.csv").set_index("feature").brier_increase.sort_values(ascending=False)
assert imp.index[0] == "latest" and round(imp.iloc[0] / imp.iloc[1]) == 5

# the model's chances against what happened (forecast/model_recalibration.py)
rc = pd.read_csv("results/model_recalibration.csv").set_index(["sample", "model"])
GAP = -rc.loc[("all", "raw"), "gap"]
assert round(100 * GAP, 1) == 6.5 and round(rc.loc[("all", "raw"), "auc"], 3) == 0.795

# January 2025, Taiwan (Fig. 7)
SID, HS8 = 468, "39073000"
jan = wl[wl.decision_month == "2025-01"].reset_index(drop=True)
it = jan.index[(jan.sid == SID) & (jan.hs8 == HS8)][0]
r_mod, r_drop = M.review_shares(jan.p_not_recovered.to_numpy(), 0.2), M.review_shares(-jan.latest_vs_pre.to_numpy(), 0.2)
J_MOD = (r_mod * jan.remained_down).sum() / r_mod.sum()
J_DROP = (r_drop * jan.remained_down).sum() / r_drop.sum()
assert (len(jan), int(jan["rank"][it]), int(jan.latest_vs_pre.rank(method="min")[it])) == (36, 2, 20)
assert (r_mod[it], r_drop[it], int(jan.sort_values("rank").head(7).remained_down.sum())) == (1.0, 0.0, 6)
assert (pct(J_MOD), pct(J_DROP)) == ("83%", "80%"), (J_MOD, J_DROP)

# the frozen forecast (frozen_forecast.py, made 2026-11-15; read only)
fz = pd.read_csv("frozen_forecast.csv")
per = fz.groupby("decision_month").size()
assert (len(fz), fz.decision_month.nunique(), per["2025-07"], len(fz) - per["2025-07"]) == (197, 12, 13, 184)
assert (per["2025-08"], fz[fz.decision_month == "2025-08"].month_18.iloc[0], fz.month_18.max()) == \
    (37, "2026-10", "2027-12")


# ================================================================ 1 title
s = prs.slides.add_slide(BLANK)
chrome(s, names=False)
txt(s, "Borrowed or Real?", X0, 1.95, CW, 1.0, 48, bold=True)
txt(s, "Which import declines last after a U.S. trade duty, and which to check first", X0, 3.0, CW, 0.7,
    26, color=RED)
txt(s, "Rahul Reddy Mandadi   +   Raunaksingh Khalsa", X0, 4.15, CW, 0.5, 20, bold=True)
txt(s, "DS 5500 Data Science Capstone   |   Final presentation   |   December 2026", X0, 4.67, CW, 0.5, 15,
    color=GREY)
txt(s, "github.com/rahul-mandadi/tariff-rush", X0, Y_TAKE, CW, 0.4, 15, bold=True, color=RED)
s.notes_slide.notes_text_frame.text = (
    "TIMING: 15 minutes. Rahul: slides 1 to 8, the introduction and the first half of the methods (about 7 "
    "minutes). Raunak: slides 9 to 18, the model and the test, the results and the discussion (about 8 "
    "minutes). Backup slides follow slide 18.\n\n"
    "RAHUL: Hi everyone, we're Rahul and Raunak. Our project is called Borrowed or Real. When the U.S. puts a "
    "duty on a product from one country, imports from that country usually fall. We ask which of those "
    "declines last, and how an analyst can tell early which ones to check first.")

# ================================================================ INTRODUCTION
# ---------------------------------------------------------------- 2 the tariff primer
s = slide("A trade duty is a tax on one product from one country, paid by the U.S. importer", 1, (
    "RAHUL: First, what a trade duty is, because everything else builds on it.\n\n"
    "What it is for. U.S. producers ask for it when a foreign product is sold here below a fair price. That's "
    "an antidumping duty. Or when a foreign government subsidizes it. That's a countervailing duty.\n\n"
    "Who pays. The U.S. importer, not the foreign seller. Once the duty starts, the importer pays a deposit "
    "at the border. Months later the U.S. International Trade Commission votes on whether U.S. producers "
    "were hurt. If yes, the duty stays. If no, it is lifted and deposits are refunded.\n\n"
    "What it does. That country's product now costs more here, so buyers may switch to another country.\n\n"
    "And here's what makes it useful for us. Only one country is taxed. Other countries keep selling the "
    "same product, untaxed. That gives us a comparison.\n\n"
    "If asked about the 2025 tariffs on almost every country: those tax everyone at once, so there is no "
    "untaxed country to compare with. That's why we study these narrower duties."))
boxes(s, [
    ("What it is for", "U.S. producers ask for it when a product is sold here **below a fair price** "
                       "(antidumping) or **subsidized by a foreign government** (countervailing)."),
    ("Who pays", "The **U.S. importer**, as a deposit at the border. Months later the U.S. International Trade "
                 "Commission votes: if U.S. producers were hurt, the duty stays; if not, it is lifted."),
    ("What it does", "That country's product costs more here, so **buyers may switch** to another country. "
                     "Other countries keep selling the same product, untaxed."),
], height=3.55)
caption(s, "Example: a duty on mattresses from Vietnam. Mattresses from other countries are not taxed, so "
           "they show what would have happened without the duty.")

# ---------------------------------------------------------------- 3 copper
s = slide("When the U.S. taxed copper products in 2025, total imports came back but the taxed products did not",
          1, (
    "RAHUL: Here's the example that got us started. Copper.\n\n"
    "In August 2025 the U.S. put a 50 percent tariff on some copper products. Total copper imports fell, "
    "then came back. So it looked like a passing dip. Borrowed.\n\n"
    "But look at what the tariff actually taxed. In red: wire, tubes and sheets. They fell from about 49 "
    "thousand tonnes a month to about 27, and stayed there. In grey: refined copper, which was not taxed. "
    "That's what came back.\n\n"
    "So the total hid the real story. For a buyer of copper wire, the rebound was misleading. Lesson one: "
    "follow the exact products a duty names.\n\n"
    "And one example proves very little. So we turned to hundreds of past duty cases.\n\n"
    "If asked why copper is not in the analysis: its tariff taxed every country, so there's no untaxed "
    "country to compare with."))
picture(s, "t2_copper_split.png")
caption(s, "**Fig. 1.** U.S. copper imports, thousand tonnes a month. Red: products taxed from August 2025 "
           "(wire, tubes, sheets). Grey: refined copper, not taxed.")

# ---------------------------------------------------------------- 4 the domain problem
s = slide("The domain problem: an importer's analyst must decide early whether a country's decline will last", 1, (
    "RAHUL: So who cares whether a decline lasts? Picture an analyst at a U.S. importer.\n\n"
    "They watch the products their company buys. When a duty hits one of them, imports from that country "
    "fall. The analyst has two choices: check now, or wait.\n\n"
    "What does check mean? Look into the company's own supply of that product from that country. Are our "
    "own shipments slowing too? And if so, start lining up another supplier.\n\n"
    "Why early? Approving a new supplier can take up to 18 months, buyers tell the trade commission. So "
    "waiting to see how it turns out is too late.\n\n"
    "And there are many declines each month, and time to check only a few.\n\n"
    "The stakes: these duties cover up to about 17 billion dollars of imports a year. A typical case, "
    "about 90 million.\n\n"
    "If asked where the 17 billion comes from: imports from the named country in the named products in the "
    "12 months before each duty, 2016 to 2025. It's an upper bound, because a product code can include "
    "goods the duty exempts, and it leaves out one very broad 2024 aluminum case."))
bullets(s, [
    "**Who:** an analyst at a U.S. importer, watching the products the company buys from countries hit by duties.",
    "**The decision:** check a decline now, or wait. Check means: look into the company's own supply of that "
    "product from that country, and start lining up another supplier if needed.",
    "**Why early:** approving a new supplier can take up to 18 months, so waiting for the answer is too late.",
    "**The limit:** many declines each month, time to check only a few.",
], size=19, step=0.78)
caption(s, "Stakes: these duties cover up to about $17 billion of U.S. imports a year (2016 to 2025, an upper "
           "bound), about $90 million for a typical case.")

# ---------------------------------------------------------------- 5 the data science problem
s = slide("The data science problem: at month 4, predict whether a decline will still be unrecovered at month 18",
          1, (
    "RAHUL: That gives us the data science problem.\n\n"
    "It's a prediction for a decision. A yes-or-no classification: four months after the duty, will this "
    "decline still not have recovered at month 18? We use only public data that was out by month 4. The "
    "model gives each decline a chance that it lasts.\n\n"
    "The chances rank each month's list, and the analyst checks the top.\n\n"
    "So we judge it the way the analyst would: precision in the top fifth. Of the declines checked, how "
    "many really lasted?\n\n"
    "Why not accuracy? About 62 percent of these declines last anyway. A model that always says 'it lasts' "
    "would be 62 percent accurate and useless: it tells the analyst nothing about where to start. A high "
    "accuracy number can hide that. Precision at the top of the list is what the analyst actually gets."))
bullets(s, [
    "**What kind of problem:** a yes-or-no classification made for a decision. At month 4, from public data "
    "only: will this decline still not have recovered at month 18?",
    "**What the model gives:** a chance that each decline lasts. The chances rank each month's list.",
    "**How we score it:** precision in the top fifth. Of the declines the analyst checks, how many really lasted?",
    f"**Why not accuracy:** about {pct(P_RAND)} of these declines last anyway. \"It always lasts\" is "
    f"{pct(P_RAND)} accurate and says nothing about where to start.",
], size=19, step=0.78)
caption(s, "Borrowed: the decline passes. Real: the country has not recovered by month 18.")

# ================================================================ METHODS
# ---------------------------------------------------------------- 6 what we predict
s = slide("What we predict: whether a country's lost share will still not have recovered 18 months after the duty",
          2, (
    "RAHUL: Now the methods, in the order you'd ask about them. First: what exactly are we predicting?\n\n"
    "This is an illustration, not real data. We follow the country's share: its part of that product's U.S. "
    "imports, as a three-month average.\n\n"
    "The before level, 100 here, is its average share 18 to 13 months before the duty. A typical case opens "
    "about four and a half months before its duty, so that level comes from before anyone knew about the "
    "case.\n\n"
    "Fell: within six months of the duty, below 80 percent of that level. More than a fifth down.\n\n"
    "Recovered: back at or above the before level, three months in a row, by month 18. One good month "
    "doesn't count.\n\n"
    "The forecast is made at month 4. The answer is known at month 18.\n\n"
    "Why 18 months? It's the longest supplier approval buyers report. And few countries come back late: of "
    "those that fell, 23 percent recovered within a year and 25 percent within 18 months.\n\n"
    "If asked whether the result depends on those before months: we moved them as late as 12 to 7 months "
    "before. More than half still lasted, 54 to 57 percent (Table 2, and backup)."))
picture(s, "f1_label_sketch.png")
caption(s, "**Fig. 2.** An illustration, not data. Share: the country's part of the product's U.S. imports, "
           "3-month average. Fell: below 80% of the before level within 6 months. Recovered: back to it 3 "
           "months in a row by month 18.")

# ---------------------------------------------------------------- 7 the data
s = slide("The data: 502 duty cases from government notices, matched to 15.9 million monthly U.S. import records",
          2, (
    "RAHUL: Second: from what data?\n\n"
    "Two public sources. The Federal Register, the government's daily journal, where every duty decision is "
    "published. We found 10,730 notices since 2015. Most are reviews of old duties. We kept the 687 that start "
    "a new duty, which make 502 cases: one country and one investigation each.\n\n"
    "And Census import records: each product, by its 8-digit code, from each country, each month, January "
    "2015 to August 2026. 15.9 million rows. The notices list the product codes, so we can match them.\n\n"
    "Of the 502, 381 cases have trade before the duty, at least one rival country, and 18 months after.\n\n"
    "If asked how the matching was checked: 919 of the 935 product codes in the kept notices appear in the "
    "Census data."))
STEPS = [("10,730", "Federal Register duty notices, 2015 to 2026"),
         ("687", "notices that start a new duty"),
         ("502", "cases: one country in one investigation"),
         ("381", "cases with trade before, a rival, and 18 months after")]
assert (len(ep), months[0], months[-1]) == (502, "2015-01", "2026-08")
gap_, bh_ = 0.45, 2.05
bw_ = (CW - gap_ * 3) / 4
for i, (num, lab) in enumerate(STEPS):
    bx = X0 + i * (bw_ + gap_)
    box = s.shapes.add_shape(1, Inches(bx), Inches(Y_BODY), Inches(bw_), Inches(bh_))
    box.fill.solid()
    box.fill.fore_color.rgb = PINK if i >= 2 else PALE
    box.line.fill.background()
    box.shadow.inherit = False
    txt(s, num, bx + 0.2, Y_BODY + 0.15, bw_ - 0.4, 0.7, 34, bold=True, color=RED if i >= 2 else INK)
    txt(s, lab, bx + 0.2, Y_BODY + 0.95, bw_ - 0.4, 1.0, 16, color=GREY, spacing=1.08)
    if i < 3:
        txt(s, "\u2192", bx + bw_, Y_BODY + bh_ / 2 - 0.3, gap_, 0.5, 24, color=GREY, align=PP_ALIGN.CENTER)
bullets(s, [
    "**Notices:** most of the 10,730 review duties already in place. We kept the decisions that start a new "
    "duty and read their product codes.",
    "**Imports:** 15.9 million Census records: each product (8-digit code) from each country, each month, "
    "January 2015 to August 2026.",
], top=4.5, size=18, step=0.62)
caption(s, "**Fig. 3.** From notices to cases. Each notice's product codes are matched to the Census records for "
           "that country (919 of the 935 codes appear). Every step: backup Fig. B2.")

# ---------------------------------------------------------------- 8 rivals and the fake date
s = slide("To separate the duty from everything else, we compare each country with its rivals and test a fake date",
          2, (
    "RAHUL: Third: is a drop really the duty's doing?\n\n"
    "Lots of things move imports: prices, U.S. demand, a recession. So we compare each country with its "
    "rivals, the other countries selling the same product here in the same month. Anything that hits the "
    "whole product moves the rivals too, so it cancels out.\n\n"
    "And a second check: the fake date. We move every duty date back two years, when there was no duty yet, "
    "and run exactly the same steps. If the method still found a drop there, it would be inventing drops, "
    "maybe from trends already under way. Then our real drop would not be evidence.\n\n"
    "It finds none. Raunak will show that.\n\n"
    "If asked whether this proves the duty caused the drop: not alone. The trade commission's vote also "
    "looks at import trends, so cases that get duties may differ. The comparison removes what hits the whole "
    "product, and the fake date shows the method doesn't invent drops.\n\n"
    "HANDOFF: Raunak will take you through the model and how we tested it."))
boxes(s, [
    ("Compare with rivals", "Other countries selling the **same product in the same month**. Anything that hits "
                            "the whole product, like prices or U.S. demand, moves them too, so it cancels."),
    ("Test a fake date", "Repeat every step **two years before** each duty, when there was none. If the method "
                         "found a drop there, it would be inventing drops."),
], height=3.4, size=19)
caption(s, "Example: Vietnam's share of U.S. mattress imports, against the countries still selling mattresses "
           "here untaxed.")

# ---------------------------------------------------------------- 9 the model
s = slide("The model: gradient boosting turns 23 public inputs into a chance that a decline will last", 2, (
    "RAUNAK: Thanks, Rahul. Fourth: how does the model make its guess?\n\n"
    "It uses 23 inputs, the variables, in four groups, Table 1. The market before the case, like how many "
    "rivals there were. The case itself, like the duty rate. The fall so far, like the latest share Census "
    "has published. And the month, with the trade commission's vote once it's public.\n\n"
    "How is the chance computed? Gradient boosting: many small decision trees, each one correcting the "
    "mistakes of the ones before. They're trained on older cases where we already know the answer. Their "
    "combined score becomes a probability between 0 and 1: the chance this decline does not recover by month "
    "18.\n\n"
    "We compared it with logistic regression, the simple standard.\n\n"
    "Why month 4? By then Census has usually published two months of trade after the duty, enough to see "
    "who has lost share.\n\n"
    "If asked how it was tuned: shallow trees, depth 2, because we have only a few hundred training cases. "
    "The number of trees was chosen by cross-validation inside the older cases, keeping each investigation "
    "in one fold.\n\n"
    "If asked about the vote: at month 4 it's never public yet, so it only matters at later months."))
table(s, [
    ["Group", "Examples of inputs", "Inputs"],
    ["The market before the case", "the country's share and its trend, import value, number of rivals", "5"],
    ["The case", "duty rate, retroactive duties, both kinds of duty, China", "5"],
    ["The fall so far", "**latest published share**, lowest share, months with no imports", "10"],
    ["The month", "months since the duty; the trade commission's vote once public", "3"],
], X0, Y_BODY + 0.05, [2.75, 3.95, 0.85], size=14, head_size=13, row_h=0.62, left=(0, 1))
txt(s, "How the chance is computed", X0 + 7.95, Y_BODY, CW - 7.95, 0.4, 17, bold=True)
txt(s, "Many small decision trees, each correcting the last, trained on **older cases whose outcome is "
       "known**. Their combined score becomes a probability between 0 and 1.\n\nThe simple standard we "
       "compared it with: logistic regression.", X0 + 7.95, Y_BODY + 0.5, CW - 7.95, 3.5, 16, color=GREY,
    spacing=1.12)
caption(s, "**Table 1.** The 23 inputs, all public by month 4, when Census has usually published two months of "
           "trade after the duty.")

# ---------------------------------------------------------------- 10 the test
s = slide("The test: 44 monthly lists from 2020 to 2025, each ranked by a model trained only on older cases", 2, (
    "RAUNAK: Last question for the methods: how do we know it works?\n\n"
    "We replay history. For every month from June 2020 to June 2025 that had new declines at month 4, we "
    "rebuild the list the analyst would have seen. That's 44 lists. 44 isn't a chosen number: it's how many "
    "months had a list.\n\n"
    "Each year's lists are ranked by a model trained only on cases that had already finished. So the model "
    "never sees the answers before the exam.\n\n"
    "The analyst checks the top fifth of each list. We also tried anywhere from 5 to 50 percent. And we "
    "score precision: of the checks, how many found a lasting decline.\n\n"
    "Two comparisons. Biggest drop first: anyone can do that with public data, so the model has to beat it. "
    "And random order, which is just the share of declines that last.\n\n"
    "If asked what 'out by month 4' means: Census runs about two months behind, so at month 4 we use trade "
    "through month 2."))
NM = len(months)
T0 = (int(lm[0][:4]) - 2015) * 12 + int(lm[0][5:]) - 1
T1 = (int(lm[-1][:4]) - 2015) * 12 + int(lm[-1][5:])


def xm(m):
    return X0 + CW * m / NM


for y_, m0, m1, col, lab in [(2.30, 0, NM, GREY, "Monthly U.S. imports by product and country, January 2015 to "
                                                 "August 2026"),
                             (2.78, T0, T1, RED, "44 monthly lists, June 2020 to June 2025")]:
    bar = s.shapes.add_shape(1, Inches(xm(m0)), Inches(y_), Inches(xm(m1) - xm(m0)), Inches(0.38))
    bar.fill.solid()
    bar.fill.fore_color.rgb = col
    bar.line.fill.background()
    bar.shadow.inherit = False
    txt(s, lab, xm(m0) + 0.12, y_ + 0.03, xm(m1) - xm(m0) - 0.2, 0.34, 14, bold=True, color=WHITE)
for yr in range(2015, 2027):
    txt(s, str(yr), xm((yr - 2015) * 12) - 0.3, 3.2, 0.6, 0.3, 12, color=GREY, align=PP_ALIGN.CENTER)
bullets(s, [
    "**A fair test:** each year's lists are ranked by a model trained only on cases already finished.",
    "**The analyst checks the top fifth** of each list (we also tried 5% to 50%).",
    "**Precision:** the share of checks that found a decline that had not recovered by month 18.",
    "**Two comparisons:** biggest drop first (no model), and random order.",
], top=3.65, size=18, step=0.55)
caption(s, f"**Fig. 4.** The data and the test years. {int(cap.cases.iloc[0])} cases reached a list, "
           f"{int(cap.relationships.iloc[0])} entries in all: one product from one country each.")

# ================================================================ RESULTS
# ---------------------------------------------------------------- 11 the aftermath
s = slide("Where the duty stayed, the country averaged 31% below its rivals; on a fake date there was no drop", 3, (
    "RAUNAK: Now the results. First, what happens after a duty, on average.\n\n"
    "Zero on this chart is where the country stood against its rivals before the duty. The red line is the "
    "326 cases where the trade commission kept the duty. Over the 18 months after, the country averaged "
    "about 31 percent below its rivals. By the last six months, about 37 percent. The shading is the 95 "
    "percent uncertainty interval.\n\n"
    "The grey line is the fake date, two years earlier. No drop. If anything it drifts up about 6 percent. "
    "So the drop isn't something our method creates.\n\n"
    "And where the commission lifted the duty, 45 cases, there was no lasting fall.\n\n"
    "If asked about a rush to buy before the duty: in the six months before, imports rose only about 2 "
    "percent against rivals. No widespread rush.\n\n"
    "If asked for the estimate: minus 0.37 log points, about minus 31 percent."))
picture(s, "t4_aftermath.png")
caption(s, "**Fig. 5.** The country's imports against rivals selling the same product, % change. Red: 326 cases "
           "where the duty stayed (shading: 95% interval). Grey: the same method two years earlier.")

# ---------------------------------------------------------------- 12 outcomes
s = slide("In 57% of the cases we could classify, the country lost share and had not recovered by month 18", 3, (
    "RAUNAK: That was the average. Now case by case, using the labels from Fig. 2.\n\n"
    "Top bar: the 380 cases we could classify. 26 percent did not fall. 17 percent fell and recovered. And "
    "57 percent fell and had not recovered by month 18.\n\n"
    "Bottom bar: the fake date. Only 21 percent.\n\n"
    "So more than half the time, waiting is the wrong call. And some went all the way: in 16 percent of "
    "cases, the country sold none of the product here in months 13 to 18.\n\n"
    "But an analyst doesn't act on averages. They need to know which declines will last. That's what the "
    "model is for.\n\n"
    "If asked about the cutoff: with a fall line at 90 or 70 percent instead of 80, it's 60 or 54 percent. "
    "If asked about the before months: moved as late as 12 to 7 months before, 54 to 57 percent."))
picture(s, "f2_outcomes.png")
caption(s, "**Fig. 6.** Outcomes by month 18, one count per case, at the duty date and on the fake date. Of all "
           "cases, 16% sold none of the product in months 13 to 18.")

# ---------------------------------------------------------------- 13 Taiwan
s = slide("In January 2025 the model ranked Taiwan's epoxy resins 2nd of 36; biggest drop first ranked it 20th", 3, (
    "RAUNAK: One real month, to show what the model does. A duty on epoxy resins from Taiwan began in "
    "September 2024.\n\n"
    "In January 2025, month 4, the analyst could see trade through November: the red line. Taiwan's share had "
    "fallen from 10.3 percent of these imports to 4.35 percent, 42 percent of its before level. It had been "
    "sliding even before the duty.\n\n"
    "36 declines were on the list that month, and time for about 7 checks. Biggest drop first put Taiwan "
    "20th, so it wouldn't be checked. Other products had fallen further, some to zero. The model put it "
    "2nd.\n\n"
    "The grey line is what happened next. By month 18, March 2026, Taiwan was at about a quarter of its "
    "before level. It never came back.\n\n"
    "But be fair: that month both orders did about equally well. 6 of the model's top 7 lasted, 83 percent "
    "at one in five, against 80 percent for biggest drop first. One month is an example, not evidence.\n\n"
    "If asked why the model moved it up: once a share is down about 40 percent, a deeper drop tells the "
    "model little more. Then the case and the market decide the order."))
picture(s, "t6_taiwan_later.png")
caption(s, "**Fig. 7.** Taiwan's share of U.S. epoxy resin imports, % of its before level. Red: what the analyst "
           "saw in January 2025. Grey: published later. With about 7 checks, only the model's order checks "
           "Taiwan.")

# ---------------------------------------------------------------- 14 the result
s = slide("Across 44 lists, 82% of the model's checks found a lasting decline, against 70% for biggest drop first",
          3, (
    "RAUNAK: Now all 44 lists, not one month.\n\n"
    "At one in five, the dashed line, that's about 187 checks in total. Check at random, and about 6 in 10 "
    "find a decline that lasts: 62 percent. Biggest drops first, 7 in 10: 70 percent. The model's order, "
    "about 8 in 10: 82 percent.\n\n"
    "What does that mean in practice? With the same 187 checks, the model finds about 154 lasting declines, "
    "and biggest drop first about 132. About 22 more for the same work. That's about four a year across all "
    "U.S. duty cases.\n\n"
    "The lead is 12 points. Its 90 percent interval runs from 3.9 to 15.7, above zero. And the model is "
    "ahead at every share of the list we tried, from 5 to 50 percent.\n\n"
    "If asked for AUC: 0.795. Take one decline that lasted and one that passed: the model ranks the lasting "
    "one higher about 8 times in 10.\n\n"
    "If asked about recall: the model's checks found 26 percent of all lasting declines. Even perfect picks "
    "would find only about 32 percent, because the analyst checks one in five."))
picture(s, "t7_review_result.png")
caption(s, f"**Fig. 8.** Precision by share of each list checked, 44 lists. At one in five: about {round(CHECKS)} checks; "
           f"the model found about {round(CHECKS * P_MOD)} lasting declines, biggest drop first about "
           f"{round(CHECKS * P_DROP)}. Lead 12.0 points, 90% interval 3.9 to 15.7.")

# ---------------------------------------------------------------- 15 the checks
s = slide("The model's lead held without the largest case, at months 6 and 8, with other models and other windows",
          3, (
    "RAUNAK: Is that result fragile? Table 2 is a list of skeptic's questions and the answers.\n\n"
    "One large case? Aluminum extrusions is about half the entries. Without it: 89 against 77.\n\n"
    "Just month 4? At month 6: 88 against 76. At month 8: 89 against 81.\n\n"
    "Just boosting? Four kinds of model get 81 to 84 percent, all above 70. None differs from boosting by "
    "more than its uncertainty.\n\n"
    "The months that set the before level? Kylie asked this. We moved them from 18 to 13 months before the "
    "duty to as late as 12 to 7. All the numbers move down a little, because fewer declines last, but the "
    "model still leads by 10 to 13 points.\n\n"
    "And where does the gain come from? Permutation importance: shuffle one input's values across cases and "
    "see how much worse the ranking gets. The latest published share matters most, about five times the next "
    "input. Case and market facts alone get 71 percent; adding the latest share brings it to 83.\n\n"
    "If asked: the window check and the leave-out check were added after we saw the results, as checks."))
table(s, [["Check", "Model", "Biggest drop first"]] + CHECK_ROWS, X0, Y_BODY, [8.03, 1.8, 2.0],
      size=15, row_h=0.47, head_h=0.45, mark=(1,))
caption(s, "**Table 2.** Precision at one in five under each check. Inputs: case and market facts alone give "
           f"{pct(lad['a case facts'])}; adding the latest published share gives {pct(lad['b + latest share'])}.")

# ================================================================ DISCUSSION
# ---------------------------------------------------------------- 16 for the analyst
s = slide("For the analyst: check the top fifth of each month's list, and use the model's order, not its percentages",
          4, (
    "RAUNAK: So what does this mean for the analyst? Here's the monthly routine.\n\n"
    "When Census publishes, the list ranks every decline that is four months into its duty. The analyst "
    "takes the top fifth to the buyers who use those products, and waits on the rest.\n\n"
    "What do they get? About 8 in 10 of those checks find a lasting loss, against 7 in 10 for the obvious "
    "rule. Over five years, about 22 more lasting losses caught for the same work, each months before it "
    "would otherwise be clear.\n\n"
    "Use the order, not the percentages. The model's chances understate recovery by about 6.5 points on "
    "average, so they're good for ranking, not as exact probabilities.\n\n"
    "And the question it raises is concrete. In January 2025, Taiwan's place on the list would have "
    "prompted one question: are our own resin shipments from Taiwan slowing too? That takes company "
    "records.\n\n"
    "An importer that buys only a few of the listed products can simply check them all. The order matters "
    "most when the list is long."))
bullets(s, [
    "**Each month:** when Census publishes, the list ranks every decline four months into its duty. Take the "
    "top fifth to the buyers who use those products; wait on the rest.",
    "**What it gains:** about 8 in 10 checks find a lasting loss, against 7 in 10 for biggest drop first. "
    "About 22 more caught over five years, months before they would be clear.",
    f"**Use the order:** the model's chances understate recovery by about {100 * GAP:.1f} points, so rank with "
    "them; do not read them as exact probabilities.",
    "**The question it raises:** in January 2025, \"are our own resin shipments from Taiwan slowing too?\"",
], size=18, step=0.78)
caption(s, "An importer that buys only a few of the listed products can check them all. The order matters most "
           "when the list is long and time is short.")

# ---------------------------------------------------------------- 17 the limits
s = slide("The limits: tested only on past cases, and on countries rather than a company's own suppliers", 4, (
    "RAUNAK: The limits, honestly.\n\n"
    "We chose month 4 and the model after looking at these years. So 82 percent may be optimistic. That's "
    "why the frozen forecast on the next slide matters.\n\n"
    "We predict a country's share, not one company's supplier. A supplier can hold up while its country "
    "loses share, or the other way round.\n\n"
    "Import records show the declared country of origin. Goods rerouted through another country would look "
    "like that country's. We can't see that.\n\n"
    "And no importer has used the list yet. Whether checking the top fifth changes what they do, we haven't "
    "tested."))
bullets(s, [
    "**Chosen with these years in view:** we picked month 4 and the model after seeing these lists, so 82% may "
    "be optimistic.",
    "**Countries, not companies:** a company's own supplier can hold up while its country loses share.",
    "**Rerouted goods are invisible:** Census records the declared origin, so goods sent through another "
    "country count as that country's.",
    "**Not yet used:** no importer has worked from the list.",
], size=19, step=0.78)
caption(s, "The first test on outcomes nobody had seen is the frozen forecast on the next slide.")

# ---------------------------------------------------------------- 18 the frozen forecast
s = slide("How we will know it works on new cases: a forecast frozen on November 15, scored as new data arrives", 4, (
    "RAUNAK: So how will we know it works on new cases?\n\n"
    "On November 15 we froze a forecast: 197 declines on 12 monthly lists, ranked before anyone knew how "
    "they'd turn out. One list's outcomes were already public, so 184 get scored.\n\n"
    "The first scorable list has 37 declines. It resolves with October 2026 trade data, which Census "
    "publishes in early December. The last ones resolve in early 2028.\n\n"
    "If the first list is out before today: show it as one list, not evidence.\n\n"
    "After that, the real test: work through the list with an importer.\n\n"
    "To close. More than half the declines after a duty are real, not borrowed. At month 4, a model on "
    "public data finds them better than the obvious rule: about 8 in 10 checks instead of 7. Thank you. "
    "We'd be glad to take your questions."))
boxes(s, [
    ("Frozen", f"**{len(fz)} declines** on {fz.decision_month.nunique()} monthly lists, ranked on November 15, "
               f"2026, before their outcomes were known. {len(fz) - per['2025-07']} will be scored."),
    ("Scored", f"The first list ({per['2025-08']} declines) resolves with October 2026 trade data, due in "
               "early December. The last resolve in early 2028."),
    ("Then", "Work through the monthly list with an importer, and see whether its checks find what ours did."),
], height=3.4)
caption(s, "**In short:** more than half the declines after a duty last. At month 4, the model finds them "
           "better than the obvious rule: about 8 in 10 checks, against 7 in 10.")

# ================================================================ BACKUP
s = prs.slides.add_slide(BLANK)
chrome(s, names=False)
txt(s, "Backup", X0, 2.9, CW, 1.0, 48, bold=True)
txt(s, "Details for questions.", X0, 3.95, CW, 0.6, 22, color=GREY)


def backup(title, notes=""):
    if len(title) > 108:
        raise SystemExit(f"title too long: {title!r}")
    s = prs.slides.add_slide(BLANK)
    chrome(s)
    txt(s, title, X0, Y_HEAD, CW, 1.05, 26, bold=True, spacing=0.95)
    s.notes_slide.notes_text_frame.text = notes
    return s


# ---------------------------------------------------------------- B1 terms
s = backup("Terms we use")
TERMS = [
    ("Antidumping duty", "a tax on one product from one country, found selling here below fair value."),
    ("Countervailing duty", "the same, for a product helped by its government's subsidies."),
    ("Share", "the named country's part of U.S. imports of that product, 3-month average."),
    ("Before level", "the country's average share 18 to 13 months before the duty."),
    ("Fell", "within 6 months, share more than a fifth below the before level."),
    ("Recovered", "back at or above the before level 3 months in a row by month 18."),
    ("Decline", "one product from one country that fell and has not recovered yet: what the list ranks."),
    ("Check", "the analyst looks into a decline with the company's own supply records."),
    ("Month 4", "four months after the duty starts; Census has published about two months since."),
    ("Biggest drop first", "the rule with no model: check the largest falls in share first."),
    ("Precision", "of the declines checked, the share that had not recovered by month 18."),
    ("Fake date", "every step repeated two years before the duty, where no drop should appear."),
]
ys = [Y_BODY, Y_BODY]
for n, (term, meaning) in enumerate(TERMS):
    col = 0 if n < 6 else 1
    txt(s, f"**{term}:** {meaning}", X0 + col * 6.05, ys[col], 5.75, 0.85, 15, color=GREY, spacing=1.05)
    ys[col] += 0.27 * -(-len(f"{term}: {meaning}") // 62) + 0.30

# ---------------------------------------------------------------- B2 the January 2025 list
top = jan.sort_values("rank").head(7).copy()
top["drop_rank"] = jan.latest_vs_pre.rank(method="min").astype(int)[top.index]
NAME = {"Ferrosilicon": "Ferrosilicon", "Epoxy Resins": "Epoxy resins",
        "2,4-Dichlorophenoxyacetic Acid": "2,4-D weed killer", "Ceramic Tile": "Ceramic tile"}
assert list(top.drop_rank) == [1, 20, 21, 25, 26, 23, 11] and list(top.remained_down) == [1, 1, 1, 1, 0, 1, 1]
s = backup("What the model hands the analyst: the top 7 of 36 declines in January 2025", (
    "Brazil's ferrosilicon is on twice because it is two product codes. Ten declines had no imports in the "
    "latest three months, so they tie for first on biggest drop."))
rows = [["Model's\nrank", "Product", "Country", "Share now, % of\nbefore level", "Model's chance\nit lasts",
         "Rank by\nbiggest drop", "Recovered by\nmonth 18?"]]
for _, r in top.iterrows():
    rows.append([str(r["rank"]), NAME[r["product"]], r.country, pct(r.latest_vs_pre), pct(r.p_not_recovered),
                 "1 (tied)" if r.drop_rank == 1 else str(r.drop_rank), "no" if r.remained_down else "yes"])
mark = tuple(i for i, r in enumerate(rows) if i and r[2] == "Taiwan")
table(s, rows, X0, Y_BODY, [1.1, 2.6, 1.7, 1.9, 1.65, 1.4, 1.48], size=16, head_size=12, row_h=0.45,
      head_h=0.62, mark=mark, left=(1, 2))
caption(s, "**Table B1.** Share now: the last three months Census had published, against the before level. "
           "Six of the seven had not recovered by month 18.")

# ---------------------------------------------------------------- B3 the window check
s = backup("Moving the months that set the before level keeps more than half lasting and the model ahead", (
    "Kylie's question on Presentation 2. Only windows inside months 18 to 7 before the duty were possible "
    "without rebuilding the panels. With later windows the levels fall, because some shares were already "
    "slipping before the case, so the before level is lower and easier to get back to. Exploratory: run "
    "after the results were known. measure/window_sensitivity.py."))
rows = [["Before level: months before the duty", "Lasting", "Model", "Biggest drop first", "Random",
         "Model lead, points [90% interval]"]]
for _, r in win.iterrows():
    rows.append([r.window + (" (report)" if r.report_window else "") + (", a full year" if r.window == "18 to 7" else ""),
                 f"{100 * r.lasting:.1f}%", f"{100 * r.precision_model:.1f}%",
                 f"{100 * r.precision_latest_share:.1f}%", f"{100 * r.precision_random:.1f}%",
                 f"+{100 * r.lead:.1f} [{100 * r.lead_lo:.1f}, {100 * r.lead_hi:.1f}]"])
table(s, rows, X0, Y_BODY, [3.3, 1.35, 1.35, 1.9, 1.35, 2.58], size=16, head_size=12, row_h=0.5, head_h=0.62,
      mark=(1,), left=(0,))
caption(s, "**Table B2.** Lasting: cases that fell and had not recovered by month 18. Model, biggest drop first, "
           "random: precision at one in five over the monthly lists.")

# ---------------------------------------------------------------- B4 two ways to pick 7
s = backup("In January 2025 the two orders picked different declines, and did about equally well", (
    "Each dot is one decline on the January 2025 list. Filled: did not recover by month 18. Biggest drop first "
    "picks from the left edge, where ten declines were tied at no imports; 8 of those 10 lasted. The model's "
    "top 7, ringed in red, include Taiwan."))
picture(s, "t9_two_orders.png")
caption(s, "**Fig. B1.** January 2025: each decline's share now against the model's chance it lasts. Filled: had "
           "not recovered by month 18. Red rings: the model's top 7.")

# ---------------------------------------------------------------- B5 the matching funnel
s = backup("From 10,730 notices to 502 cases: every step of the matching")
picture(s, "25_matching_funnel.png", top=Y_BODY - 0.1, maxh=4.3)
caption(s, "**Fig. B2.** Each step and what it dropped. 919 of the 935 product codes named by the kept notices "
           "appear in the Census data.")

prs.save(OUT)
print(f"wrote {OUT}: {len(prs.slides)} slides")
