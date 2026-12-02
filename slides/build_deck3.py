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
        slides/P3_SCRIPT.md (the speaker notes)
Writes: slides/Mandadi_Khalsa_Presentation3.pptx
Run:    python3 slides/build_deck3.py
"""
import os
import sys

import numpy as np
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
SCRIPT = "slides/P3_SCRIPT.md"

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


def chrome(s, section=None, names=True, step=None):
    """Section marker top left (the current one in red, with the methods step if any), names top right,
    a rule under both."""
    if section:
        tb = s.shapes.add_textbox(Inches(X0), Inches(Y_FOOT), Inches(6.6), Inches(0.30))
        p = tb.text_frame.paragraphs[0]
        for n, name in enumerate(SECTIONS, 1):
            r = p.add_run()
            here = f"{n} {name}" + (f", STEP {step} OF 5" if step and n == section else "")
            r.text = here + ("      " if n < len(SECTIONS) else "")
            r.font.size, r.font.name = Pt(10), FONT
            r.font.bold = n == section
            r.font.color.rgb = RED if n == section else GREY
    if names:
        txt(s, FOOT, 6.6, Y_FOOT, 5.98, 0.30, 9, color=GREY, align=PP_ALIGN.RIGHT)
    rule(s, Y_RULE)


def slide(title, section, step=None):
    """A slide with its section marker and a sentence title of at most two lines; its notes come from
    slides/P3_SCRIPT.md (see the end of the main talk)."""
    if len(title) > 108:
        raise SystemExit(f"title is {len(title)} characters, over two lines at 26pt: {title!r}")
    s = prs.slides.add_slide(BLANK)
    chrome(s, section, step=step)
    txt(s, title, X0, Y_HEAD, CW, 1.05, 26, bold=True, spacing=0.95)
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
assert (round(100 * (1 - P_DROP), 1), round(100 * (1 - P_MOD), 1), round(1 - (1 - P_MOD) / (1 - P_DROP), 1)) == \
    (29.7, 17.7, 0.4)  # wasted checks, P3_SCRIPT.md slide 18
assert (round(100 * LEAD["diff_vs_latest share"], 1), round(100 * LEAD["lo_vs_latest share"], 1),
        round(100 * LEAD["hi_vs_latest share"], 1)) == (12.0, 3.9, 15.7)
cap = pd.read_csv("results/review_queue_capacity.csv").query("L == 4 and capacity == 0.2")
cap = cap.set_index("ranking")
assert (int(cap.relationships.iloc[0]), int(cap.cases.iloc[0])) == (936, 198)
CHECKS = 0.2 * int(cap.relationships.iloc[0])  # one fifth of each list, summed over the 44 lists (report 3.4)
assert round(CHECKS) == 187
# the same finds by biggest drop first: the number of checks at which its found count reaches the model's
# at one in five, interpolated between the checking shares in review_queue_capacity.csv
_f = pd.read_csv("results/review_queue_capacity.csv").query("L == 4 and ranking == 'latest share'")
_f = _f.assign(found=_f.capacity * int(cap.relationships.iloc[0]) * _f.precision).sort_values("capacity")
DROP_CHECKS = np.interp(CHECKS * P_MOD, _f.found, _f.capacity * int(cap.relationships.iloc[0]))
FEWER = DROP_CHECKS - CHECKS
assert (round(DROP_CHECKS), round(FEWER, -1)) == (217, 30), (DROP_CHECKS, FEWER)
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
    ["Main result: month 4, top fifth", pct(P_MOD), pct(P_DROP)],
    ["Without the largest case (aluminum extrusions)",
     pct(alu["forecast (boosting)"]), pct(alu["latest share"])],
    ["Month 6 instead of month 4", pct(cp[(6, "forecast (boosting)")]), pct(cp[(6, "latest share")])],
    ["Month 8 instead of month 4", pct(cp[(8, "forecast (boosting)")]), pct(cp[(8, "latest share")])],
    ["Four models: boosting, logistic, elastic net, random forest",
     f"{100 * FAM_ALL.min():.0f} to {pct(FAM_ALL.max())}", pct(fam.precision["latest share"])],
    ["Before level moved as late as 12 to 7 months before",
     f"{100 * win.precision_model.min():.0f} to {pct(win.precision_model.max())}",
     f"{100 * win.precision_latest_share.min():.0f} to {pct(win.precision_latest_share.max())}"],
    ["Checking 5% to 50% of each list", "always ahead", ""],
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
txt(s, "Which import declines last after a U.S. trade duty,\nand which to check first", X0, 3.0, CW, 0.7,
    26, color=RED)
txt(s, "Rahul Reddy Mandadi   +   Raunaksingh Khalsa", X0, 4.15, CW, 0.5, 20, bold=True)
txt(s, "DS 5500 Data Science Capstone   |   Final presentation   |   December 2026", X0, 4.67, CW, 0.5, 15,
    color=GREY)
txt(s, "github.com/rahul-mandadi/tariff-rush", X0, Y_TAKE, CW, 0.4, 15, bold=True, color=RED)

# ================================================================ INTRODUCTION
# ---------------------------------------------------------------- 2 the tariff primer
s = slide("A trade duty is a tax on one product from one country, paid by the U.S. importer", 1)
boxes(s, [
    ("What it is for", "Protects U.S. producers from goods sold **below a fair price**, or **subsidized** by a foreign government."),
    ("Who pays", "The **U.S. importer**, at the border. A U.S. agency later votes on whether it stays."),
    ("What it does", "That country's product costs more, so **buyers may switch**. Countries with no duty stay untaxed."),
], height=3.0, size=20)
caption(s, "Example: a duty on mattresses from Vietnam. Mattresses from countries without a duty are not taxed.")

# ---------------------------------------------------------------- 3 the case study: one buyer's January 2025
# A hypothetical buyer, told from their point of view (who, the situation, the problem, what the list
# changes, what happened). The January 2025 numbers are the ones asserted above; slide 15 comes back to it.
# Epoxy uses and certification: ITC Pub. 5510 (May 2024), pp. I-10, II-11, II-13.
assert pct(jan.latest_vs_pre[it]) == "42%"
R_MOD_TW, R_DROP_TW = int(jan["rank"][it]), int(jan.latest_vs_pre.rank(method="min")[it])
assert (R_MOD_TW, R_DROP_TW) == (2, 20)  # said on slide 15, where the case pays off
s = slide("One buyer's January 2025: is Taiwan's epoxy drop borrowed or real, and should they act now?", 1)
CARD_W = 3.75
card = s.shapes.add_shape(1, Inches(X0), Inches(Y_BODY), Inches(CARD_W), Inches(3.85))
card.fill.solid()
card.fill.fore_color.rgb = PALE
card.line.fill.background()
card.shadow.inherit = False
txt(s, "The buyer", X0 + 0.25, Y_BODY + 0.18, CARD_W - 0.5, 0.5, 20, bold=True, color=RED)
txt(s, "A sourcing analyst at a U.S. coatings maker. Epoxy resin goes into its coatings, and some comes "
       "from Taiwan.\n\n**Their question:** is this drop borrowed or real, and do I act now?",
    X0 + 0.25, Y_BODY + 0.78, CARD_W - 0.5, 2.9, 17, color=GREY, spacing=1.12)
TX = X0 + CARD_W + 0.4
TW_ = CW - CARD_W - 0.4
ROWS = [("Sep 2024", "A U.S. duty on epoxy resins from Taiwan. **The buyer's company pays it.**"),
        ("Jan 2025", f"Latest data (Nov): **Taiwan's share down to {pct(jan.latest_vs_pre[it])} of its 2023 level,** "
                     "most of that slide before the case."),
        ("Decision", "**Start an 18-month supplier approval now, or wait?** We come back to Taiwan with the answer.")]
for k, (when, what) in enumerate(ROWS):
    y = Y_BODY + 0.1 + k * 1.2
    txt(s, when, TX, y, 1.7, 0.5, 18, bold=True, color=RED)
    txt(s, what, TX + 1.7, y, TW_ - 1.7, 0.95, 17, color=GREY, spacing=1.08)
caption(s, "A hypothetical buyer; the numbers are real. Epoxy's uses and supplier certification: ITC (2024). "
           "The answer comes on slide 15.")

# ---------------------------------------------------------------- 4 the domain problem
s = slide("The domain problem: an importer must decide early whether a drop in imports from one country will last", 1)
bullets(s, [
    "**Who:** an analyst watching many imports, like Floor & Decor's or a supply-risk service's.",
    "**What they see:** their own orders, not whether U.S. buyers are leaving that country.",
    "**The decision:** check a drop now, or wait.",
    "**Check means:** is our supply from there at risk? Line up another supplier?",
    "**Why early:** a new supplier can take up to 18 months to approve.",
    "**The limit:** in January 2025, 36 declines and time for about 7 checks. Which 7?",
], size=21, step=0.64)
caption(s, "Duties like these cover up to about $17 billion of U.S. imports a year (2016 to 2025, an upper bound).\n"
           "Floor & Decor: annual report for 2019 (Form 10-K). Up to 18 months: purchasers' testimony to the ITC (2024).")

# ---------------------------------------------------------------- 5 borrowed or real: the 2020 mattress cases
# (replaces the copper slide: copper's tariff taxed every country, the kind of case this project leaves out)
s = slide("Borrowed or real: after the 2020 mattress duties, Indonesia came back; Vietnam, Thailand, Cambodia did not",
          1)
picture(s, "f6_mattresses.png")
caption(s, "**Fig. 1.** Mattresses of other materials (code 9404.29.90). Each country's share of U.S. imports, "
           "against its share 18 to 13 months before the duty. Rates: preliminary duties, November 2020.")

# ---------------------------------------------------------------- 6 the data science problem
s = slide("The data science problem: four months after a duty, predict which drops will still be there at month 18",
          1)
bullets(s, [
    "**The problem:** a yes-or-no classification, made at month 4 from public data.",
    "**The output:** each decline's chance of not recovering by month 18. The chances rank the list.",
    "**The score:** precision. Of the declines checked, the share that really lasted.",
    f"**Not accuracy:** on our lists, {pct(P_RAND)} last anyway, so \"it always lasts\" is {pct(P_RAND)} accurate, and useless.",
    "**Three questions:** does a duty cut imports? Do the cuts last? Can we tell early which will?",
], size=20, step=0.62)
caption(s, "Borrowed: the decline passes. Real: the country has not recovered by month 18.\n"
           "**What's new:** earlier studies estimate average effects (Prusa, 2001; Besedeš and Prusa, 2017). "
           "We predict which falls last.")

# ================================================================ METHODS
# ---------------------------------------------------------------- 7 the methods in five steps
# (KB on Presentation 2: "I don't have a clear sense of what was actually done"; each box is one of the next five slides)
s = slide("Our methods in five steps, from what counts as lasting to a test on 44 past months", 2)
STEPS5 = [("Define \"lasted\"", "Below 80% of the before level, and not back by month 18"),
          ("Build the cases", "502 duty cases, matched to monthly U.S. imports"),
          ("Test it's the duty", "Rivals as a control group; a fake date as a placebo test"),
          ("Train the model", "Gradient boosting on older cases: a chance each decline lasts"),
          ("Replay 44 months", "Rank each list, check the top fifth, compare with two simple orders")]
gap5, bh5 = 0.42, 3.55
bw5 = (CW - gap5 * 4) / 5
for i, (head, body) in enumerate(STEPS5):
    bx = X0 + i * (bw5 + gap5)
    box = s.shapes.add_shape(1, Inches(bx), Inches(Y_BODY), Inches(bw5), Inches(bh5))
    box.fill.solid()
    box.fill.fore_color.rgb = PALE
    box.line.fill.background()
    box.shadow.inherit = False
    txt(s, str(i + 1), bx + 0.2, Y_BODY + 0.12, bw5 - 0.4, 0.7, 34, bold=True, color=RED)
    txt(s, f"**{head}**", bx + 0.2, Y_BODY + 0.9, bw5 - 0.4, 0.7, 17, color=INK, spacing=1.0)
    txt(s, body, bx + 0.2, Y_BODY + 1.55, bw5 - 0.4, 1.7, 15, color=GREY, spacing=1.08)
    if i < 4:
        txt(s, "\u2192", bx + bw5, Y_BODY + bh5 / 2 - 0.3, gap5, 0.5, 22, color=GREY, align=PP_ALIGN.CENTER)
caption(s, "Each step is one of the next five slides.")

# ---------------------------------------------------------------- 8 what we predict
s = slide("A drop lasted if the country lost more than a fifth of its usual share and had not won it back by month 18",
          2, step=1)
picture(s, "f1_label_sketch.png")
caption(s, "**Fig. 2.** An illustration, not data. Share: the country's part of U.S. imports of that product. "
           "Before level: its average share 18 to 13 months before the duty. Why 18 months: the longest supplier "
           "approval buyers report.")

# ---------------------------------------------------------------- 9 the data
s = slide("The data: 502 duty cases from government notices, matched to 15.9 million monthly U.S. import records",
          2, step=2)
STEPS = [("10,730", "Federal Register duty notices, 2015 to 2026"),
         ("687", "notices that start a new duty"),
         ("502", "cases: one country in one investigation"),
         ("381", "cases with a rival and 18 months of data after the duty")]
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
    "**Notices:** the Federal Register, the government's daily journal. We kept those that start a new duty.",
    "**Imports:** 15.9 million Census records, by product (8-digit code), country and month, 2015 to 2026.",
], top=4.55, size=18, step=0.6)
caption(s, "**Fig. 3.** From notices to cases, matched by product code. Every step: backup Fig. B2.")

# ---------------------------------------------------------------- 10 rivals and the fake date
s = slide("To check the duty caused the drop, we compare with untaxed rivals and rerun it all on a date with no duty",
          2, step=3)
boxes(s, [
    ("Compare with rivals (a control group)", "Other countries selling the **same product in the same month**. What hits the "
                            "whole product, like U.S. demand, cancels."),
    ("Test a fake date (a placebo test)", "The same steps **two years earlier**, with no duty. A drop there would mean the "
                         "method invents drops."),
], height=3.0, size=21)
caption(s, "Example: Vietnam's mattresses, against mattresses from the other countries selling them here.")

# ---------------------------------------------------------------- 11 the model
s = slide("The model: gradient boosting turns 23 public inputs into a chance that a decline will last", 2, step=4)
table(s, [
    ["Group", "Examples of inputs", "Inputs"],
    ["The market before the case", "share and its trend, import value, rivals", "5"],
    ["The case", "duty rate, retroactive duties, China", "5"],
    ["The fall so far", "latest published share, lowest share", "10"],
    ["The month", "months since the duty; the trade commission's vote, once public (never by month 4)", "3"],
], X0, Y_BODY + 0.05, [2.75, 3.95, 0.85], size=15, head_size=13, row_h=0.62, left=(0, 1))
txt(s, "How the chance is computed", X0 + 7.95, Y_BODY, CW - 7.95, 0.4, 17, bold=True)
txt(s, "Many small decision trees, each correcting the last, trained on **older cases with known outcomes**. "
       "Output: a probability from 0 to 1.\n\nCompared with: logistic regression.", X0 + 7.95, Y_BODY + 0.5,
    CW - 7.95, 3.5, 17, color=GREY, spacing=1.12)
caption(s, "**Table 1.** The 23 inputs. All but the commission's vote are public by month 4; the vote counts only at later months.")

# ---------------------------------------------------------------- 12 the test
s = slide("The test: we replay 44 months, 2020 to 2025, each ranked by a model that never saw the answers", 2, step=5)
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
    "**A fair test:** each list is ranked by a model trained only on cases already resolved.",
    "**Why 44:** the months, June 2020 to June 2025, with new declines to rank.",
    "**The analyst checks the top fifth** (we also tried 5% to 50%).",
    "**The obvious rule, \"biggest drop first\":** check the largest falls first. Also: random order.",
], top=3.7, size=20, step=0.6)
caption(s, f"**Fig. 4.** The data and the test years. The lists hold {int(cap.relationships.iloc[0])} declines "
           f"(one product from one country each) from {int(cap.cases.iloc[0])} cases.")

# ================================================================ RESULTS
# ---------------------------------------------------------------- 13 the aftermath
s = slide("Where the duty stayed, imports averaged 31% below rivals; where it was lifted, or with no duty, no drop", 3)
picture(s, "f5_aftermath.png")
caption(s, "**Fig. 5.** Zero: the country against its rivals 18 to 13 months before the duty. Red: 326 cases where the duty stayed (shading: 95% interval). Black: 45 cases where the trade commission lifted it. Grey: fake date. Earlier "
           "studies found falls of 30 to 50% (Prusa, 2001).")

# ---------------------------------------------------------------- 14 outcomes
s = slide("In 57% of cases the country lost share and had not recovered by month 18", 3)
picture(s, "f2_outcomes.png")
caption(s, "**Fig. 6.** Outcomes by month 18, one count per case. Fake date: the 277 cases with data two years earlier.")

# ---------------------------------------------------------------- 15 Taiwan
s = slide("January 2025: our model ranked Taiwan's epoxy 2nd of 36, biggest drop first 20th. Still down at month 18", 3)
picture(s, "f3_taiwan.png")
caption(s, "**Fig. 7.** Taiwan's share, 3-month average, % of its before level. Red: seen in January 2025 (data through "
           "November). Grey: published later.")

# ---------------------------------------------------------------- 16 the result
s = slide(f"Of every 10 declines checked over 44 lists, {round(10 * P_MOD)} lasted with the model, {round(10 * P_DROP)} by "
          f"biggest drop first, {round(10 * P_RAND)} at random",
          3)
picture(s, "t7_review_result.png")
caption(s, f"**Fig. 8.** Y-axis: precision. Checking one in five, about {round(CHECKS)} checks: the model finds about "
           f"{round(CHECKS * P_MOD)} lasting declines, biggest drop first {round(CHECKS * P_DROP)}. Lead: "
           f"{100 * LEAD['diff_vs_latest share']:.0f} points, 90% interval {100 * LEAD['lo_vs_latest share']:.1f} to "
           f"{100 * LEAD['hi_vs_latest share']:.1f} (1,000 resamples of the 66 investigations).")

# ---------------------------------------------------------------- 17 the checks
s = slide("The model's lead held up: without the biggest case, at later months, with other models and before levels",
          3)
table(s, [["Check", "Model", "Biggest drop first"]] + CHECK_ROWS, X0, Y_BODY, [8.03, 1.8, 2.0],
      size=15, row_h=0.47, head_h=0.45, mark=(1,))
caption(s, "**Table 2.** Precision at one in five. Permutation importance (shuffle one input, see how much worse "
           "the forecast gets): the latest published share matters most.")

# ================================================================ DISCUSSION
# ---------------------------------------------------------------- 18 the recommendation: what lands on the desk
# the real month-4 list for January 2025 (the month set up on slides 3 and 4 and paid off on slide 15), as the
# analyst would have seen it: no outcomes, only the order and what to do
NAME = {"Ferrosilicon": "Ferrosilicon", "Epoxy Resins": "Epoxy resins",
        "2,4-Dichlorophenoxyacetic Acid": "2,4-D weed killer", "Ceramic Tile": "Ceramic tile"}
top7 = jan.sort_values("rank").head(7)
assert list(top7["rank"]) == list(range(1, 8)) and len(jan) - 7 == 29
s = slide("Our recommendation: each month, check the top fifth of the list now, and wait on the rest", 4)
rows = [["Rank", "Product", "Country", "Share now, % of\nbefore level", "What to do"]]
# a product from a country listed twice is two product codes (Brazil's ferrosilicon: 7202.21.10 and .50)
twice = top7.duplicated(["product", "country"], keep=False)
assert twice.sum() == 2
nth = top7.groupby(["product", "country"]).cumcount() + 1
rows += [[str(r["rank"]), NAME[r["product"]] + (f" (code {nth[i]})" if twice[i] else ""), r.country,
          pct(r.latest_vs_pre), "**Check now**"] for i, r in top7.iterrows()]
rows.append(["8 to 36", "29 more declines", "", "", "Wait"])
mark = tuple(i for i, r in enumerate(rows) if i and r[2] == "Taiwan")
table(s, rows, X0, Y_BODY, [0.85, 2.3, 1.45, 1.6, 1.4], size=15, head_size=12, row_h=0.42, head_h=0.55,
      mark=mark, left=(1, 2))
RX = X0 + 7.95
txt(s, "January 2025, as the analyst saw it", RX, Y_BODY, CW - 7.95, 0.4, 15, bold=True)
for y, line in [(2.65, "**Check now:** is your supply from that country at risk? "
                       "If so, line up another supplier."),
                (3.6, "**Wait:** look again next month, when Census updates the list."),
                (4.35, f"**Trust the order:** the model's chances run about {100 * GAP:.1f} points high."),
                (5.1, "**Few declines to watch?** Check them all; the order matters on a long list.")]:
    txt(s, line, RX, y, CW - 7.95, 1.4, 16, color=GREY, spacing=1.1)
caption(s, "**Table 3.** January 2025, top 7 of 36. **Borrowed or real? Mostly real:** 57% had not recovered by "
           f"month 18 (21% on a fake date). Wasted checks: {100 * (1 - P_DROP):.0f}% by biggest drop first, "
           f"{100 * (1 - P_MOD):.0f}% with the model.")

# ---------------------------------------------------------------- 19 the limits
s = slide("The limits: tested only on past cases, and on countries rather than a company's own suppliers", 4)
bullets(s, [
    "**Chosen with these years in view:** month 4 and the model, so 82% may be optimistic.",
    "**Countries, not companies:** the list says where to look; your records say if your supplier is hit.",
    "**Not randomized:** the commission's vote looks at import trends, so cases that kept the duty may differ.",
    "**Rerouted goods are invisible** in the import records.",
    "**Not yet used** by an importer.",
], size=20, step=0.74)
caption(s, "The first test on outcomes nobody has seen: the frozen forecast, next slide.")

# ---------------------------------------------------------------- 20 the frozen forecast: next steps
s = slide("How we will know it works on new cases: a forecast frozen on November 15, scored as new data arrives", 4)
boxes(s, [
    ("Frozen", f"**{len(fz)} declines** ranked on November 15, 2026. {len(fz) - per['2025-07']} will be scored."),
    ("Scored", f"First list ({per['2025-08']} declines): October 2026 data, due early December. Last: early 2028."),
    ("Then, a pilot", "One importer, six months: how often do its top-fifth checks find its own supply "
                      "at risk?"),
], height=3.2, size=19)
caption(s, "Until these results arrive, the evidence is the 44 past lists.")

# ---------------------------------------------------------------- 21 the conclusion: the three questions from slide 6, answered (the talk closes here)
s = slide("Three questions, three answers: duties cut imports, the cuts mostly last, and the model picks better", 4)
QA = [("Does a duty on one country cut its imports?",
       "**Yes, as far as we can test.** Where the duty stayed, imports averaged 31% below rivals. No drop on a fake date, or where the duty was lifted."),
      ("Is the decline borrowed or real?",
       "**Mostly real.** 57% of cases had not recovered by month 18, against 21% on a fake date."),
      ("Can we tell early which ones will last?",
       f"**Better than biggest drop first.** Of every 10 checks, {round(10 * P_MOD)} lasted with the model, "
       f"{round(10 * P_DROP)} by biggest drop, {round(10 * P_RAND)} at random.")]
for k, (q, ans) in enumerate(QA):
    y = Y_BODY + k * 1.3
    band = s.shapes.add_shape(1, Inches(X0), Inches(y), Inches(CW), Inches(1.12))
    band.fill.solid()
    band.fill.fore_color.rgb = PALE
    band.line.fill.background()
    band.shadow.inherit = False
    txt(s, str(k + 1), X0 + 0.2, y + 0.18, 0.5, 0.7, 30, bold=True, color=RED)
    txt(s, q, X0 + 0.8, y + 0.2, 4.0, 0.9, 19, bold=True, color=INK, spacing=1.05)
    txt(s, ans, X0 + 5.0, y + 0.16, CW - 5.2, 0.95, 17, color=GREY, spacing=1.08)
caption(s, "**So:** each month, check the top fifth of the list now, and wait on the rest. Next: the frozen forecast, "
           "scored from December.")

# ================================================================ speaker notes, from the script
# slides/P3_SCRIPT.md holds the spoken text for slides 1 to 21 ("### Slide N." sections under a "## Rahul"
# or "## Raunak" heading), so the notes and the printed script cannot differ.
MAIN, NORMAL = 21, 145  # main-talk slides; words a minute at a normal pace
PER_SLIDE = 3  # seconds a slide for changing it and pointing, on top of the words (the reading copy's clock)
script, who, cur = {}, None, None
for line in open(SCRIPT).read().split("\n"):
    if line.startswith("## "):
        who = line[3:].split(":")[0].strip().upper()
    elif line.startswith("### Slide "):
        cur = int(line.split()[2].rstrip("."))
        script[cur] = {"who": who, "title": line.split(". ", 1)[1].strip(), "talk": [], "cue": [], "asked": []}
    elif cur is not None and line.strip():
        t = line.strip()
        if t == "**If asked**":
            script[cur]["mode"] = "asked"
        elif script[cur].get("mode") == "asked":
            script[cur]["asked"].append("If asked: " + t.removeprefix("- "))
        elif t.startswith("*") and t.endswith("*") and not t.startswith("**"):
            script[cur]["cue"].append(t.strip("*"))  # a stage cue: in the notes, not spoken, not counted
        else:
            script[cur]["talk"].append(t)
assert sorted(script) == list(range(1, MAIN + 1)), sorted(script)
assert len(prs.slides) == MAIN, len(prs.slides)
words, clock, copy = {}, 0.0, []
for n, sl in enumerate(prs.slides, 1):
    sc = script[n]
    talk = "\n\n".join(sc["talk"])
    sl.notes_slide.notes_text_frame.text = (f"{sc['who']}: " + talk + "".join("\n\n[" + c + "]" for c in sc["cue"])
                                            + "".join("\n\n" + q for q in sc["asked"])).replace("**", "")
    nw = len(talk.split())
    words[sc["who"]] = words.get(sc["who"], 0) + nw
    secs = 60 * nw / NORMAL + PER_SLIDE
    clock += secs
    mm = lambda t: "%d:%02d" % divmod(int(round(t)), 60)  # noqa: E731  (59.6 seconds prints 1:00, not 0:60)
    copy += [f"## {n}. {sc['title']}", "",
             f"**{sc['who']} · {mm(secs)} · clock at end {mm(clock)}**",
             "", talk.replace("**", ""), ""] + [f"*{c}*" for c in sc["cue"]] + ["", "---", ""]
for k, v in words.items():
    print(f"{k}: {v} words, about {v / NORMAL:.1f} minutes at {NORMAL} words a minute")
print(f"total: {sum(words.values())} words, about {sum(words.values()) / NORMAL:.1f} minutes of speech; "
      f"with {PER_SLIDE} seconds a slide for changes and pointing, about {clock / 60:.1f} minutes")
with open(os.path.join(os.path.dirname(SCRIPT), "P3_READING_COPY.md"), "w") as f:
    f.write("# Final presentation, reading copy\n\n"
            "Generated by `slides/build_deck3.py` from `slides/P3_SCRIPT.md`. Do not edit this file; edit the script "
            "and rebuild.\n\n"
            f"**{sum(words.values())} spoken words.** At {NORMAL} words a minute plus {PER_SLIDE} seconds a slide, about "
            f"{clock / 60:.1f} minutes. "
            + " ".join(f"{k.title()}: {v} words." for k, v in words.items())
            + " Times below use the same pace; rehearse once with a clock and find your own.\n\n"
              "Lines in *italics* are stage cues, not spoken. Questions are answered from the If asked lines in "
              "the script and the speaker notes.\n\n---\n\n" + "\n".join(copy))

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
    ("Decline", "one product from one country that fell and has not recovered yet. The list ranks these."),
    ("Check", "the analyst looks into a decline with the company's own supply records."),
    ("Month 4", "four months after the duty starts; Census has published about two months since."),
    ("Biggest drop first", "the rule with no model. Check the largest falls in share first."),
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
    "Only windows inside months 18 to 7 before the duty were possible "
    "without rebuilding the panels. With later windows the levels fall, because some shares were already "
    "slipping before the case, so the before level is lower and easier to get back to. Exploratory: run "
    "after the results were known. measure/window_sensitivity.py."))
rows = [["Before level: months before the duty", "Lasting", "Model", "Biggest drop first", "Random",
         "Model lead, points [90% interval]"]]
for _, r in win.iterrows():
    rows.append([r.window + (" (main result)" if r.report_window else "") + (", a full year" if r.window == "18 to 7" else ""),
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
picture(s, "f4_two_orders.png")
caption(s, "**Fig. B1.** January 2025: each decline's share now against the model's chance it lasts. Filled: had "
           "not recovered by month 18. Red rings: the model's top 7.")

# ---------------------------------------------------------------- B5 the matching funnel
s = backup("From 10,730 notices to 502 cases: every step of the matching")
picture(s, "25_matching_funnel.png", top=Y_BODY - 0.1, maxh=4.3)
caption(s, "**Fig. B2.** Each step and what it dropped. 919 of the 935 product codes named by the kept notices "
           "appear in the Census data.")

prs.save(OUT)
print(f"wrote {OUT}: {len(prs.slides)} slides")
