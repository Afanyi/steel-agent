"""One function for every LLM call. Logs each call to logs/<variant>/llm_calls.jsonl (tokens, cost, latency)."""
import json
import sys
import time
from pathlib import Path

import anthropic

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from steelseg import logs  # noqa: E402
from steelseg.spec import load_spec  # noqa: E402

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY (or an `ant auth login` profile)


class BudgetExceeded(RuntimeError):
    """Raised before an LLM call once the cost cap in experiment_spec.yaml (llm.cost_cap_usd) is reached."""


def spent(variant=None):
    """Logged LLM cost in $: one variant, or all variants together."""
    vs = [variant] if variant else logs.VARIANTS
    return sum(r.get("cost_usd", 0) for v in vs for r in logs.read(v, "llm_calls.jsonl"))


def check_budget(variant, spec):
    cap = spec["cost_cap_usd"]
    mine, total = spent(variant), spent()
    if mine >= cap["per_variant"] or total >= cap["total"]:
        raise BudgetExceeded(f"cost cap reached: {variant} {mine:.2f}/{cap['per_variant']} $, "
                             f"all {total:.2f}/{cap['total']} $")


def call(variant, try_no, purpose, model, effort, system, user, schema=None):
    """Returns parsed JSON if schema is given, else text. No server-side fallback on purpose:
    a silent model switch would blur the B2 vs B3 comparison. Refusals are logged and raised."""
    spec = load_spec()["llm"]
    check_budget(variant, spec)
    output_config = {"effort": effort}
    if schema:
        output_config["format"] = {"type": "json_schema", "schema": schema}
    t0 = time.time()
    resp = client.messages.create(model=model, max_tokens=spec["max_tokens"], system=system,
                                  messages=[{"role": "user", "content": user}], output_config=output_config)
    text = "".join(b.text for b in resp.content if b.type == "text")
    u = resp.usage
    price = spec["price_usd_per_mtok"].get(model, {"in": 0, "out": 0})
    tokens_in = u.input_tokens + (u.cache_read_input_tokens or 0) + (u.cache_creation_input_tokens or 0)
    logs.append(variant, "llm_calls.jsonl", dict(
        variant=variant, try_no=try_no, purpose=purpose, model=model, effort=effort,
        stop_reason=resp.stop_reason, tokens_in=tokens_in, tokens_out=u.output_tokens,
        cost_usd=round((tokens_in * price["in"] + u.output_tokens * price["out"]) / 1e6, 5),
        latency_s=round(time.time() - t0, 2), system=system, prompt=user, response=text))
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"model refused ({purpose})")
    return json.loads(text) if schema else text
