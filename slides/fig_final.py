"""Figures for the final presentation (December 2026), in the style of slides/fig_talk.py.

f1_label_sketch: an illustration (not data) of how a decline is labeled: the before level, the fall
line, the month-4 forecast and the month-18 outcome, with one path that recovers and one that does not.
f2_outcomes: the outcomes by month 18, real cases against the fake date, with the same three labels in
the same order on both bars (Kylie Bemis found the Presentation 2 version, t5_outcomes, confusing).
f3_taiwan and f4_two_orders: t6_taiwan_later and t9_two_orders redrawn with the deck's words, "before
level" for the pre-duty share (the talk figures say "earlier level"); same data, same checks.
f5_aftermath: t4_aftermath redrawn with the line labeled "duty stayed", the words of the slide title and
script ("became permanent" overstated it: orders come up for review every five years); same data.
f6_mattresses: borrowed or real in one product, the 2020 mattress cases (mattresses of other materials,
9404.29.90): Indonesia (preliminary rate 2.61%) fell and came back; Vietnam (up to 989.9%), Thailand
(572.56%) and Cambodia (252.74%) fell and had not recovered by month 18. Labels from
recovery_pairs_decision_fall20.csv, rates from events/adcvd_margins.csv; replaces the copper slide.
t4_aftermath, t5_outcomes and the other talk figures are unchanged (the frozen Presentation 2 builders use
them).

Reads:  events/adcvd_events.csv, events/adcvd_margins.csv, results/itc_compare_paths.csv, results/adcvd_stacked_paths.csv, results/recovery_benchmark_fall20.csv, panel/adcvd_stacks_decision.parquet,
        recovery_pairs_decision_fall20.csv, results/review_queue_watchlist.csv
Writes: slides/fig/f1_label_sketch.png, slides/fig/f2_outcomes.png, slides/fig/f3_taiwan.png,
        slides/fig/f4_two_orders.png, slides/fig/f5_aftermath.png,
        slides/fig/f6_mattresses.png
Run:    python3 slides/fig_final.py      (from the repo root)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

plt.rcParams.update({
    "font.family": "Avenir Next", "font.size": 20, "axes.labelsize": 20,
    "xtick.labelsize": 19, "ytick.labelsize": 19, "axes.edgecolor": "#6E737C",
    "axes.spines.top": False, "axes.spines.right": False, "text.color": "#14161A",
    "figure.dpi": 200, "savefig.bbox": "tight", "savefig.facecolor": "white"})
INK, GREY, RED, LGREY, MGREY = "#14161A", "#6E737C", "#C8102E", "#C9CDD2", "#9BA1A9"


def save(fig, name):
    fig.savefig(f"slides/fig/{name}.png")
    plt.close(fig)
    print(f"wrote slides/fig/{name}.png")


# ---------------------------------------------------------------- f1: how a decline is labeled (illustration)
k = np.arange(-18, 19)
before = 100 + 4 * np.sin(k / 2.0)
stays = np.where(k < 0, before, 100 - 48 * (1 - np.exp(-(k + 0.5) / 2.2)) + 3 * np.sin(k / 1.7))
back = np.where(k < 0, before, np.where(k <= 4, 100 - 9 * k, 64 + 6.4 * (k - 4)))
back = np.minimum(back, 108 + 2 * np.sin(k))

fig, ax = plt.subplots(figsize=(12, 5.0))
ax.axvspan(-18.4, -12.6, color="#EEEFF2", lw=0)
ax.text(-15.5, 45, "before level:\naverage of\nthese months", ha="center", va="center", fontsize=16, color=GREY)
ax.axvspan(0, 6, color="#FBE7EA", lw=0)
ax.text(3, 133, "fall window:\nmonths 0 to 6", ha="center", va="top", fontsize=16, color=RED)
ax.axhline(100, color=GREY, lw=1.6, ls=":")
ax.axhline(80, color=RED, lw=1.6, ls="--")
ax.text(-11.8, 95.5, "100 = before level", fontsize=16, color=GREY, va="top")
ax.text(-11.8, 78, "80 = fall line", fontsize=16, color=RED, va="top")
ax.axvline(0, color=INK, lw=1.6, ls="--")
ax.text(-0.3, 12, "duty\nstarts", ha="right", va="bottom", fontsize=16, fontweight="600")
for m, lab in [(4, "month 4:\nforecast made"), (18, "month 18:\noutcome known")]:
    ax.plot([m, m], [0, 6], color=INK, lw=2.4)
    ax.text(m + (0.3 if m == 4 else -0.3), 8, lab, fontsize=16, fontweight="600",
            ha="left" if m == 4 else "right", va="bottom")
ax.plot(k, back, color=GREY, lw=3.2)
ax.plot(k, stays, color=RED, lw=3.4)
ax.annotate("fell, recovered: at or above 100\nfor 3 months in a row", (12, back[k == 12][0]), xytext=(6.6, 122),
            fontsize=16, fontweight="600", color=GREY, arrowprops=dict(arrowstyle="-", color=GREY, lw=1))
ax.annotate("fell, did not recover\nby month 18", (14, stays[k == 14][0]), xytext=(9.0, 30),
            fontsize=16, fontweight="600", color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.set_xlim(-18.5, 18.5)
ax.set_ylim(0, 138)
ax.set_xticks([-18, -12, -6, 0, 6, 12, 18])
ax.set_yticks([0, 50, 100])
ax.set_xlabel("months from the duty")
ax.set_ylabel("country's share,\n% of its before level")
ax.grid(axis="y", color="#E3E5E8", lw=1)
ax.set_axisbelow(True)
save(fig, "f1_label_sketch")

# ---------------------------------------------------------------- f2: outcomes by month 18, three labels
b = pd.read_csv("results/recovery_benchmark_fall20.csv").set_index(["sample", "measure"]).value
CATS = [("did not fall", ["no fall"], LGREY, INK),
        ("fell and recovered", ["recovered"], MGREY, INK),
        ("fell and did not recover", ["not recovered", "exited"], RED, "white")]
BARS = [("real", "duty date\n(380 cases)"), ("placebo", "fake date, 2 years\nearlier (277 cases)")]
vals = {s_: [100 * sum(b[(s_, m)] for m in ms) for _, ms, _, _ in CATS] for s_, _ in BARS}
assert [round(v) for v in vals["real"]] == [26, 17, 57] and [round(v) for v in vals["placebo"]] == [50, 29, 21]

fig, ax = plt.subplots(figsize=(12, 3.9))
for i, (s_, _) in enumerate(BARS):
    left = 0
    for (lab, _, col, tc), v in zip(CATS, vals[s_]):
        ax.barh(i, v - 0.5, left=left + 0.25, color=col, height=0.62, lw=0)
        ax.text(left + v / 2, i, f"{v:.0f}%", ha="center", va="center", color=tc, fontweight="700", fontsize=22)
        left += v
# one legend row, in the order the segments run
x = 0
for lab, _, col, _ in CATS:
    ax.add_patch(plt.Rectangle((x, -0.86), 2.6, 0.24, color=col, lw=0, clip_on=False))
    ax.text(x + 3.4, -0.74, lab, va="center", fontsize=18, fontweight="600")
    x += 3.4 + 1.25 * len(lab) + 4
ax.set_yticks([0, 1])
ax.set_yticklabels([lab for _, lab in BARS], fontsize=18)
ax.set_xlim(0, 100)
ax.set_ylim(1.45, -1.0)
ax.set_xticks([])
for sp in ["left", "bottom"]:
    ax.spines[sp].set_visible(False)
ax.tick_params(left=False)
save(fig, "f2_outcomes")

# ---------------------------------------------------------------- f3: Taiwan, what was seen and what came later
SID, HS8, MONTH, SEEN = 468, "39073000", "2025-01", 2
d = pd.read_parquet("panel/adcvd_stacks_decision.parquet")
d = d[(d.sid == SID) & (d.hs8.astype(str).str.zfill(8) == HS8)]
tot = d.groupby("k").value.sum()
tw = d[d.treated].groupby("k").value.sum().reindex(tot.index, fill_value=0)
avg3 = (tw / tot).reindex(range(-18, 19)).rolling(3, min_periods=3).mean()
pairs = pd.read_csv("recovery_pairs_decision_fall20.csv", dtype={"hs8": str})
pairs["hs8"] = pairs.hs8.str.zfill(8)
pr = pairs[(pairs.sid == SID) & (pairs.hs8 == HS8)].iloc[0]
rel = 100 * avg3 / pr.bench
assert pd.isna(pr.rec_at) and round(rel[SEEN]) == 42 and round(rel[18]) == 26

fig, ax = plt.subplots(figsize=(12, 4.6))
ax.axhline(100, color=GREY, lw=1.4, ls=":")
ax.text(3, 104, "before level", color=GREY, fontsize=18)
ax.axvline(0, color=INK, ls="--", lw=1.6)
ax.text(-0.4, 136, "duty starts", ha="right", va="top", fontsize=18, fontweight="600")
ax.plot(rel.loc[:SEEN].index, rel.loc[:SEEN], color=RED, lw=3.4)
ax.plot([SEEN], [rel[SEEN]], "o", color=RED, ms=11)
ax.plot(rel.loc[SEEN:].index, rel.loc[SEEN:], color=GREY, lw=3, ls="--")
ax.plot([18], [rel[18]], "o", color=INK, ms=11)
ax.annotate(f"seen in Jan 2025 (month 4):\ndata through Nov, {rel[SEEN]:.0f}%", (SEEN, rel[SEEN]), xytext=(-17.5, 6), va="bottom",
            textcoords="data", color=RED, fontweight="600", fontsize=18,
            arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.annotate(f"month 18, March 2026:\n{rel[18]:.0f}%, not recovered", (18, rel[18]), xytext=(-20, 40),
            textcoords="offset points", ha="right", va="bottom", fontweight="600", fontsize=18,
            arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(10, 126, "published later", color=GREY, ha="center", fontsize=18, fontweight="600")
ax.set_xlim(-18.5, 18.5)
ax.set_ylim(0, 140)
ax.set_xticks([-18, -12, -6, 0, 6, 12, 18])
ax.set_xlabel("months from the duty (0 = Sep 2024)")
ax.set_ylabel("Taiwan's share, % of\nits before level")
ax.grid(axis="y", color="#E3E5E8", lw=1)
ax.set_axisbelow(True)
save(fig, "f3_taiwan")

# ---------------------------------------------------------------- f4: January 2025's list, two ways to pick 7
w = pd.read_csv("results/review_queue_watchlist.csv", dtype={"hs8": str})
w["hs8"] = w.hs8.str.zfill(8)
jl = w[w.decision_month == MONTH].reset_index(drop=True)
jl["now"] = 100 * jl.latest_vs_pre
assert len(jl) == 36 and (jl.now == 0).sum() == 10 and (jl.now > 120).sum() == 1
CAP = 112
xx = np.minimum(jl.now, CAP)
t_ = jl[(jl.sid == SID) & (jl.hs8 == HS8)].index[0]
fig, ax = plt.subplots(figsize=(11, 4.7))
top7 = jl["rank"] <= 7
down = jl.remained_down == 1
for m_, face in [(down, INK), (~down, "white")]:
    ax.scatter(xx[m_], 100 * jl.p_not_recovered[m_], s=140, facecolor=face, edgecolor=INK, lw=1.6, zorder=3)
ax.scatter(xx[top7], 100 * jl.p_not_recovered[top7], s=420, facecolor="none", edgecolor=RED, lw=2.4, zorder=4)
ax.axvspan(-4, 4, color=GREY, alpha=0.12, lw=0)
ax.text(64, 99, "red rings: the model's top 7", color=RED, fontsize=16, fontweight="600", va="top")
ax.text(CAP, 100 * jl.p_not_recovered[jl.now > 120].iloc[0] + 4, "279%", color=GREY, fontsize=12, ha="center")
ax.text(5.5, 4, "biggest drop first\npicks from here", color=GREY, fontsize=15, fontweight="600", va="bottom")
ax.annotate("Taiwan", (xx[t_], 100 * jl.p_not_recovered[t_]), xytext=(52, 70), color=RED, fontsize=16,
            fontweight="600", arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.set_xlim(-6, 118)
ax.set_ylim(0, 101)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xlabel("share now, % of its before level (100 = no change)")
ax.set_ylabel("model's chance it\ndoes not recover, %")
ax.grid(axis="y", color="#E3E5E8", lw=1)
ax.set_axisbelow(True)
save(fig, "f4_two_orders")

# ---------------------------------------------------------------- f5: where the duty stayed (t4_aftermath relabeled)
pct_ = lambda b_: 100 * (np.exp(b_) - 1)  # noqa: E731
p_ = pd.read_csv("results/itc_compare_paths.csv")
o = p_[(p_.outcome == "PPML value, zeros in") & (p_["sample"] == "final stage: order")].set_index("k")
ng = p_[(p_.outcome == "PPML value, zeros in") & (p_["sample"] == "final stage: negative")].set_index("k")  # duty lifted
q_ = pd.read_csv("results/adcvd_stacked_paths.csv")
fk = q_[(q_.outcome == "PPML value, zeros in") & (q_["sample"] == "placebo, 24 months earlier")].set_index("k")
fig, ax = plt.subplots(figsize=(12, 4.6))
ax.axhline(0, color=GREY, lw=1.2)
ax.axvline(0, color=INK, ls="--", lw=1.6)
ax.text(0.3, 27, "duty starts", fontweight="600", va="top")
ax.fill_between(o.index, pct_(o.coef - 1.96 * o.se), pct_(o.coef + 1.96 * o.se), color=RED, alpha=.12, lw=0)
ax.plot(fk.index, pct_(fk.coef), color=GREY, lw=2.6, ls="--")
ax.plot(ng.index, pct_(ng.coef), color=INK, lw=2.2)
ax.plot(o.index, pct_(o.coef), color=RED, lw=3.4)
end = o.index.max()
ax.annotate("duty stayed", (end, pct_(o.coef[end])), xytext=(10, 0), textcoords="offset points",
            va="center", color=RED, fontweight="600")
ax.annotate("fake date, 2 years earlier", (end, pct_(fk.coef[end])), xytext=(10, 12), textcoords="offset points",
            va="center", color=GREY, fontweight="600")
ax.annotate("duty lifted", (end, pct_(ng.coef[end])), xytext=(10, -10), textcoords="offset points",
            va="center", color=INK, fontweight="600")
ax.set_xlim(-12.5, 18.5)
ax.set_ylim(-56, 30)
ax.set_xticks([-12, -6, 0, 6, 12, 18])
ax.set_xlabel("months from the duty")
ax.set_ylabel("% vs other countries\nselling the same product")
ax.grid(axis="y", color="#E3E5E8", lw=1)
ax.set_axisbelow(True)
save(fig, "f5_aftermath")

# ---------------------------------------------------------------- f6: borrowed or real, the 2020 mattress cases
MAT = "94042990"                                    # mattresses of other materials
MCASE = {304: ("Indonesia", "INDONESIA"), 258: ("Vietnam", "VIETNAM"), 242: ("Thailand", "THAILAND"),
         280: ("Cambodia", "CAMBODIA")}            # stack id: label, country in the notices
ev = pd.read_csv("events/adcvd_events.csv")
mg = pd.read_csv("events/adcvd_margins.csv")
pre = ev[(ev.stage == "preliminary") & ev.title.str.startswith("Mattresses From")
         & (ev.publication_date == "2020-11-03")].merge(mg, on="document_number")
rate = {lab: pre[pre.country == c].rate.iloc[0] for lab, c in MCASE.values()}
assert rate == {"Indonesia": 2.61, "Vietnam": 989.9, "Thailand": 572.56, "Cambodia": 252.74}
dm = pd.read_parquet("panel/adcvd_stacks_decision.parquet")
k0 = dm[(dm.sid == 258) & (dm.k == 0)].m.iloc[0]
assert k0 == dm[(dm.sid == SID) & (dm.k == 0)].m.iloc[0] - 46   # Taiwan's month 0 is Sep 2024: this is Nov 2020
dm = dm[dm.hs8.astype(str).str.zfill(8) == MAT]
path, cat = {}, {}
for sid_, (lab, _) in MCASE.items():
    x = dm[dm.sid == sid_]
    tot_ = x.groupby("k").value.sum()
    own = x[x.treated].groupby("k").value.sum().reindex(tot_.index, fill_value=0)
    pr_ = pairs[(pairs.sid == sid_) & (pairs.hs8 == MAT)].iloc[0]
    path[lab] = 100 * (own / tot_).reindex(range(-18, 19)).rolling(3, min_periods=3).mean() / pr_.bench
    cat[lab] = (pr_.category, pr_.fell_at, pr_.rec_at)
assert cat["Indonesia"] == ("recovered", 1.0, 6.0)
assert all(cat[c][0] == "not recovered" and pd.isna(cat[c][2]) for c in ["Vietnam", "Thailand", "Cambodia"])
assert [round(path[c][18]) for c in ["Indonesia", "Vietnam", "Thailand", "Cambodia"]] == [115, 68, 0, 1]

# after the duty only: before it, these shares had surged far above their before level (imports moved
# here after the 2019 duty on China's mattresses), which would push the lines off any readable scale
KK = range(0, 19)
fig, ax = plt.subplots(figsize=(12, 4.6))
ax.axhline(100, color=GREY, lw=1.4, ls=":")
ax.text(9.3, 103, "before level", color=GREY, fontsize=17)
for lab, col, lw_, al, ls_ in [("Thailand", RED, 2.4, .5, ":"), ("Cambodia", RED, 2.4, .5, "--"),
                               ("Vietnam", RED, 3.4, 1, "-"), ("Indonesia", GREY, 3.6, 1, "-")]:
    ax.plot(list(KK), path[lab].loc[0:18], color=col, lw=lw_, alpha=al, ls=ls_)
ax.text(18.4, path["Indonesia"][18], f"Indonesia, {rate['Indonesia']:.1f}% duty:\nback above its before level",
        color=GREY, fontsize=16, fontweight="600", va="center")
ax.text(18.4, path["Vietnam"][18] - 4, "Vietnam, up to 990%:\npartway, not back", color=RED, fontsize=16,
        fontweight="600", va="center")
ax.text(18.4, 8, "Thailand (dotted), Cambodia\n(dashed), 250 to 570%: near zero", color=RED, fontsize=16, fontweight="600",
        va="center")
ax.set_xlim(-0.3, 18.3)
ax.set_ylim(0, 150)
ax.set_xticks([0, 3, 6, 9, 12, 15, 18])
ax.set_yticks([0, 50, 100, 150])
ax.set_xlabel("months after the duty started (0 = Nov 2020)")
ax.set_ylabel("country's share, % of\nits before level")
ax.grid(axis="y", color="#E3E5E8", lw=1)
ax.set_axisbelow(True)
save(fig, "f6_mattresses")
