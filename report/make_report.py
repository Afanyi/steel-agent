"""Builds the comparison table and the test-image figures from logs/<variant>/ (b0..b3).
python report/make_report.py  -> report/comparison.md, report/figures/*.png"""
import collections
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from steelseg.data import load_pair  # noqa: E402


from steelseg import logs  # noqa: E402

V = logs.VARIANTS


def jl(name):
    """All variants' lines of one log file."""
    return [r for v in V for r in logs.read(v, name)]


def dice(iou):
    """Dice from the pooled IoU of the frozen scorer: Dice = 2 IoU / (1 + IoU) (checked in tests/test_metrics.py)."""
    return 2 * iou / (1 + iou)


def time_rows():
    for v in V:
        p = logs.path(v, "time_log.csv")
        if p.exists():
            yield from csv.DictReader(open(p))


def main():
    tests = collections.defaultdict(list)
    for r in jl("test_results.jsonl"):
        tests[r["variant"]].append(r)
    runs = jl("runs.jsonl")
    llm = jl("llm_calls.jsonl")
    minutes = collections.Counter()
    for row in time_rows():
        if row["counts_for_comparison"].strip().lower() in ("1", "yes", "true"):
            m = (datetime.fromisoformat(row["end"]) - datetime.fromisoformat(row["start"])).total_seconds() / 60
            minutes[row["variant"]] += m
    lines = ["| Variant | mIoU | IoU martensite | Dice martensite | Frac. error MAE (pp) | Human min | Compute min | LLM calls | LLM cost $ |",
             "|---|---|---|---|---|---|---|---|---|"]
    for v in V:
        ms = lambda k: np.array([r["metrics"][k] for r in tests.get(v, [])])
        f = lambda a: f"{a.mean():.3f} ± {a.std():.3f}" if len(a) else "-"
        comp = sum(r.get("train_minutes", 0) for r in runs if r["variant"] == v)
        calls = [c for c in llm if c["variant"] == v]
        lines.append(f"| {v.upper()} | {f(ms('miou'))} | {f(ms('iou_martensite'))} | {f(dice(ms('iou_martensite')))} | "
                     f"{f(ms('frac_err_pp_mae'))} | "
                     f"{minutes[v]:.0f} | {comp:.1f} | {len(calls)} | {sum(c['cost_usd'] for c in calls):.2f} |")
    (ROOT / "report/comparison.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    figures(tests)


def figures(tests):
    """One figure per test image: original | truth | B0 | best variant | error map of best."""
    import matplotlib.pyplot as plt
    from PIL import Image
    if not tests:
        return
    first = lambda v: tests[v][0]["run_id"] if tests.get(v) else None
    best_v = max(tests, key=lambda v: np.mean([r["metrics"]["miou"] for r in tests[v]]))
    out = ROOT / "report/figures"; out.mkdir(exist_ok=True)
    for i in tests[best_v][0]["metrics"]["image_ids"]:
        img, gt = load_pair(i)
        pb0 = np.array(Image.open(ROOT / f"outputs/{first('b0')}/test_preds/{i}.png")) if first("b0") else None
        pbest = np.array(Image.open(ROOT / f"outputs/{first(best_v)}/test_preds/{i}.png"))
        err = np.where(gt == 255, 0.5, (pbest != gt).astype(float))
        panels = [("SEM image", img, "gray"), ("Ground truth", gt % 255, "viridis"),
                  ("B0", pb0, "viridis"), (f"Best ({best_v.upper()})", pbest, "viridis"), ("Errors (red)", err, "Reds")]
        fig, ax = plt.subplots(1, 5, figsize=(20, 4.4))
        for a, (t, im, cm) in zip(ax, panels):
            a.axis("off"); a.set_title(t)
            if im is not None:
                a.imshow(im, cmap=cm, vmin=0, vmax=1)
        fig.tight_layout(); fig.savefig(out / f"{i}.png", dpi=110); plt.close(fig)


if __name__ == "__main__":
    main()
