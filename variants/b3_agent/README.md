# B3: agent with task-dependent model choice

Run: `python -m agent.loop --variant b3`
The agent edits only `workspace/config.yaml` and `workspace/model.py` (created from B0 on first run).
Every try is trained by the frozen `steelseg.train`; LLM calls go to logs/b3/llm_calls.jsonl.
Cheap model for summaries, strong model for planning + code (see experiment_spec.yaml, llm.b3).
