"""Checks for the pre-duty window sensitivity (measure/window_sensitivity.py, added 2026-11-30).

Run from the repository root:  python3 -m pytest tests -q
"""
import os

import pandas as pd
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
import recovery_lib as RL  # noqa: E402

W = pd.read_csv("results/window_sensitivity.csv")


def toy(target_values, rival_values):
    ks = range(-18, 19)
    rows = [dict(sid=0, hs8="00000000", k=k, m=100 + k, value=v, treated=True) for k, v in zip(ks, target_values)]
    rows += [dict(sid=0, hs8="00000000", k=k, m=100 + k, value=v, treated=False) for k, v in zip(ks, rival_values)]
    return pd.DataFrame(rows)


def test_default_window_is_the_report_window():
    t = [1.0] * 6 + [0.6] * 12 + [0.3] * 19   # share 0.5 in k -18..-13, lower after
    r = [1.0] * 37
    a = RL.categorize(toy(t, r), 18, {0: 100}, 200)
    b = RL.categorize(toy(t, r), 18, {0: 100}, 200, window=(-18, -13))
    pd.testing.assert_frame_equal(a, b)
    assert a.bench.iloc[0] == pytest.approx(0.5)


def test_window_moves_the_level():
    t = [1.0] * 6 + [0.6] * 12 + [0.3] * 19
    r = [1.0] * 37
    p = RL.categorize(toy(t, r), 18, {0: 100}, 200, window=(-12, -7))
    assert p.bench.iloc[0] == pytest.approx(0.6 / 1.6)


def test_report_window_row_matches_the_report_outputs():
    base = W[W.report_window].iloc[0]
    assert base.window == "18 to 13"
    ev = pd.read_csv("results/review_queue_eval.csv")
    ev = ev[(ev.capacity == 0.2) & (ev.weighting == "relationship") & (ev.measure == "precision")].set_index("ranking")
    assert base.precision_model == ev.loc["forecast (boosting)", "value"]
    assert base.precision_latest_share == ev.loc["latest share", "value"]
    assert base.precision_random == ev.loc["historical rate", "value"]
    assert base.lead == ev.loc["forecast (boosting)", "diff_vs_latest share"]
    rb = pd.read_csv("results/recovery_benchmark_fall20.csv")
    rb = rb[rb["sample"] == "real"].set_index("measure").value
    for c in ["no fall", "recovered", "not recovered", "exited"]:
        assert base[f"share_{c.replace(' ', '_')}"] == pytest.approx(rb[c], abs=1e-12)
    assert (base.cases, base.lists, base.entries, base.list_cases) == (380, 44, 936, 198)


def test_claims_made_about_the_check():
    # "more than half still lasted (54 to 57 percent)"
    assert W.lasting.between(0.54, 0.58).all(), W[["window", "lasting"]]
    assert W.lasting.round(3).min() == 0.543 and W.lasting.round(3).max() == 0.573
    # "the model still led biggest drop first by 10 to 13 points", every interval above zero
    assert (W.lead_lo > 0).all(), W[["window", "lead_lo"]]
    assert W.lead.round(3).min() == 0.095 and W.lead.round(3).max() == 0.129
    assert len(W) == 4
