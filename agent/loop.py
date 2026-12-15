"""Research-agent loop for B2 (one model) and B3 (cheap model for easy steps, strong model for hard ones).

python -m agent.loop --variant b2          (run from the repo root, ANTHROPIC_API_KEY set)

Each try: summarise results -> search papers -> plan one change + write config.yaml/model.py -> train (sandbox)."""
import argparse
import json
import shutil
from pathlib import Path

from . import literature, llm, sandbox
from steelseg import logs
from steelseg.spec import ROOT, load_spec

PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "hypothesis": {"type": "string"}, "reason": {"type": "string"},
        "source": {"type": "string", "description": "paper title + DOI"},
        "config_yaml": {"type": "string"}, "model_py": {"type": "string"},
    },
    "required": ["hypothesis", "reason", "source", "config_yaml", "model_py"],
    "additionalProperties": False,
}
QUERY_SCHEMA = {"type": "object", "properties": {"queries": {"type": "array", "items": {"type": "string"}}},
                "required": ["queries"], "additionalProperties": False}


def models_for(variant, spec):
    """Which model does which job. B2: always the same. B3: cheap for summary/search, strong for planning."""
    if variant == "b2":
        m = spec["llm"]["b2"]
        return {"summary": m, "search": m, "plan": m}
    m = spec["llm"]["b3"]
    return {"summary": m["cheap"], "search": m["cheap"], "plan": m["strong"]}


def history(variant):
    runs = logs.read(variant, "runs.jsonl")  # B0's runs come from the v-freeze commit
    keep = ["try_no", "hypothesis", "status", "val", "train_minutes", "stopped_by", "error"]
    return [{k: r.get(k) for k in keep} for r in runs if r["variant"] == variant and r.get("tag") != "final"]


def main(variant):
    spec = load_spec()
    b = spec["budget"]
    who = models_for(variant, spec)
    work = ROOT / f"variants/{variant}_agent/workspace"
    if not work.exists():
        shutil.copytree(ROOT / spec["b0"]["variant_dir"], work)
    system = (ROOT / "agent/prompts/system.md").read_text().format(
        max_epochs=b["max_epochs"], max_minutes=b["max_minutes_per_try"], tries=b["tries"])
    done = len(history(variant))
    for t in range(done + 1, b["tries"] + 1):
        try:
            llm.check_budget(variant, spec["llm"])
        except llm.BudgetExceeded as e:
            logs.append(variant, "decisions.jsonl", dict(variant=variant, try_no=t, status="stopped", reason=str(e)))
            print(f"STOP before try {t}: {e}")
            return
        hist = json.dumps(history(variant), indent=1)
        files = f"config.yaml:\n{(work / 'config.yaml').read_text()}\n\nmodel.py:\n{(work / 'model.py').read_text()}"
        summary = llm.call(variant, t, "summary", who["summary"]["model"], who["summary"]["effort"], system,
                           f"Results of previous tries (B0 baseline = starting files):\n{hist}\n\nCurrent files:\n{files}\n\n"
                           "In under 150 words: what worked, what failed, and what is the biggest remaining weakness?")
        q = llm.call(variant, t, "search_queries", who["search"]["model"], who["search"]["effort"], system,
                     f"Analysis:\n{summary}\n\nGive 2 short paper-search queries that could help with the next change.",
                     QUERY_SCHEMA)["queries"][:2]
        papers = [p for query in q for p in literature.search(query)]
        plan = llm.call(variant, t, "plan_and_code", who["plan"]["model"], who["plan"]["effort"], system,
                        f"Try {t} of {b['tries']}.\nAnalysis:\n{summary}\n\nPrevious tries:\n{hist}\n\n"
                        f"Papers found:\n{json.dumps(papers, indent=1)}\n\nCurrent files:\n{files}\n\n"
                        "Propose ONE change and return the complete new config.yaml and model.py.", PLAN_SCHEMA)
        snapshot = work.parent / f"workspace_try{t}"
        shutil.copytree(work, snapshot, dirs_exist_ok=True)  # files before this try
        (work / "config.yaml").write_text(plan["config_yaml"])
        (work / "model.py").write_text(plan["model_py"])
        res = sandbox.run_try(variant, work, t, plan["hypothesis"], plan["reason"], plan["source"], b["max_minutes_per_try"])
        earlier = history("b0") + history(variant)[:-1]  # B0 is the bar for the first try
        best = max((h["val"]["miou"] for h in earlier if h.get("val")), default=-1)
        kept = res.get("status") == "ok" and res["val"]["miou"] > best
        if not kept:  # discard the change, go back to the best files so far
            shutil.copytree(snapshot, work, dirs_exist_ok=True)
        logs.append(variant, "decisions.jsonl", dict(variant=variant, try_no=t, run_id=res.get("run_id"),
                                            status=res.get("status"), kept=kept, hypothesis=plan["hypothesis"]))
        print(f"try {t}: {res.get('status')} val={res.get('val', {}).get('miou')} kept={kept}")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--variant", required=True, choices=["b2", "b3"])
    main(a.parse_args().variant)
