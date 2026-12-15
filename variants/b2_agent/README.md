# B2: single-LLM agent

Run: `python -m agent.loop --variant b2`
The agent edits only `workspace/config.yaml` and `workspace/model.py` (created from B0 on first run).
Every try is trained by the frozen `steelseg.train`; LLM calls go to logs/b2/llm_calls.jsonl.
