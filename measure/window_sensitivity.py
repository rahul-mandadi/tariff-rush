"""How much the outcomes and the month-4 review lists depend on the months that set the pre-duty level.

The pre-duty level of a country's share is its average 18 to 13 months before the duty. This script
moves that window and reruns everything that depends on it: the labels (fell, recovered), the
forecast inputs measured against the level, the month-4 models and the monthly review lists.
Exploratory: added on 2026-11-30, after the results were known, to answer a question on
Presentation 2. The headline numbers do not change.

Only windows inside months 18 to 7 before the duty are tried: those months already define the
comparison countries, and the stacked panels start 18 months before. A typical case opens about
4.6 months before its duty, so every window ends before most cases were public.

Each window runs in a temporary folder, so no committed output is overwritten. The committed
scripts forecast/prediction_landmark.py and forecast/review_queue.py run there unchanged, reading
the repository's panels and notices. With the report's window the run must reproduce
results/prediction_landmark_heldout.csv and results/review_queue_eval.csv byte for byte, or the
script stops.

Reads:  panel/adcvd_stacks_real.parquet, panel/adcvd_stacks_decision.parquet, panel/hs8/,
        results/adcvd_episodes_collapsed.csv, events/, census_release_calendar.csv,
        results/prediction_landmark_heldout.csv, results/review_queue_eval.csv (for the check)
Writes: results/window_sensitivity.csv
Run:    python3 measure/window_sensitivity.py
        (after forecast/review_queue.py; about 6 minutes)
"""
import filecmp
import os
import subprocess
import sys
import tempfile

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ".")  # the shared modules are at the repo root
import recovery_lib as RL  # noqa: E402

BASE = (-18, -13)
WINDOWS = [BASE, (-15, -10), (-12, -7), (-18, -7)]
CATS = ["no fall", "recovered", "not recovered", "exited"]
CHECK = ["results/prediction_landmark_heldout.csv", "results/review_queue_eval.csv"]

ep = pd.read_csv("results/adcvd_episodes_collapsed.csv", dtype={"cty": str})
b_of = ep.b.to_dict()
real = pd.read_parquet("panel/adcvd_stacks_real.parquet")
decision = pd.read_parquet("panel/adcvd_stacks_decision.parquet")


def case_weighted_shares(p):
    c = p[p.category != "censored"]
    w = 1.0 / c.groupby("sid").sid.transform("size")
    return (w.groupby(c.category).sum() / w.sum()).reindex(CATS, fill_value=0.0), c.sid.nunique()


def workdir(tmp):
    """A folder that looks like the repository root to the two forecast scripts."""
    for d in ["panel", "results", "forecast"]:
        os.makedirs(f"{tmp}/{d}")
    for f in ["events", "census_release_calendar.csv", "modeling.py", "recovery_lib.py",
              "panel/hs8", "panel/adcvd_stacks_decision.parquet",
              "results/adcvd_episodes_collapsed.csv"]:
        os.symlink(f"{ROOT}/{f}", f"{tmp}/{f}")


rows = []
for w in WINDOWS:
    label = f"{-w[0]} to {-w[1]}"
    print(f"window: months {label} before the duty", flush=True)
    shares, n_cases = case_weighted_shares(RL.categorize(real, 18, b_of, int(real.m.max()), window=w))
    with tempfile.TemporaryDirectory() as tmp:
        workdir(tmp)
        p = RL.categorize(decision, 18, b_of, int(decision.m.max()), window=w)
        p["cluster"] = p.sid.map(ep.cluster)
        p["year"] = p.sid.map(ep.b) // 12
        p.to_csv(f"{tmp}/recovery_pairs_decision_fall20.csv", index=False)
        for script in ["forecast/prediction_landmark.py", "forecast/review_queue.py"]:
            run = subprocess.run([sys.executable, f"{ROOT}/{script}"], cwd=tmp,
                                 capture_output=True, text=True)
            if run.returncode != 0:
                sys.exit(f"{script} failed for window {label}:\n{run.stdout[-2000:]}{run.stderr[-2000:]}")
        if w == BASE:
            for f in CHECK:
                assert filecmp.cmp(f"{tmp}/{f}", f, shallow=False), \
                    f"the report's window does not reproduce {f}; rerun the chain first"
            print("  the report's window reproduces " + " and ".join(CHECK), flush=True)
        e = pd.read_csv(f"{tmp}/results/review_queue_eval.csv")
        lm = pd.read_csv(f"{tmp}/results/prediction_landmark.csv")
        wl = pd.read_csv(f"{tmp}/results/review_queue_watchlist.csv")
    e = e[(e.capacity == 0.2) & (e.weighting == "relationship") & (e.measure == "precision")]
    e = e.set_index("ranking")
    f = e.loc["forecast (boosting)"]
    l4 = lm[lm.L == 4].iloc[0]
    rows.append(dict(
        window=label, k_from=w[0], k_to=w[1], report_window=w == BASE,
        cases=n_cases, **{f"share_{c.replace(' ', '_')}": shares[c] for c in CATS},
        lasting=shares["not recovered"] + shares["exited"],
        lists=wl.decision_month.nunique(), entries=len(wl), list_cases=wl.sid.nunique(),
        precision_model=f.value, precision_logistic=e.loc["logistic", "value"],
        precision_latest_share=e.loc["latest share", "value"],
        precision_random=e.loc["historical rate", "value"],
        lead=f["diff_vs_latest share"], lead_lo=f["lo_vs_latest share"], lead_hi=f["hi_vs_latest share"],
        auc_boosting_m4=l4.auc_boosting, auc_logistic_m4=l4.auc_logistic))
    r = rows[-1]
    print(f"  lasting {r['lasting']:.3f} ({n_cases} cases); at 20%: model {r['precision_model']:.3f}, "
          f"biggest drop {r['precision_latest_share']:.3f}, random {r['precision_random']:.3f}; "
          f"lead {r['lead']:+.3f} [{r['lead_lo']:+.3f}, {r['lead_hi']:+.3f}]", flush=True)

out = pd.DataFrame(rows)
out.to_csv("results/window_sensitivity.csv", index=False)
print("wrote results/window_sensitivity.csv")
