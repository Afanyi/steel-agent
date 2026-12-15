"""Runs one training try in a separate process.
- no API keys in its environment, hard timeout, only train/val data is read by steelseg.train.
- NOTE: this is process isolation, not a real sandbox. Run the agent on a machine/Colab with nothing
  else of value on it, or wrap this command in `docker run --network none ...` if you have time."""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from steelseg import logs  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def run_try(variant, vdir, try_no, hypothesis, reason, source, timeout_min):
    env = {k: v for k, v in os.environ.items() if "KEY" not in k and "TOKEN" not in k and "SECRET" not in k}
    env["PYTHONPATH"] = str(ROOT / "src")
    cmd = [sys.executable, "-m", "steelseg.train", "--variant", variant, "--dir", str(vdir),
           "--try", str(try_no), "--hypothesis", hypothesis, "--reason", reason, "--source", source]
    try:
        subprocess.run(cmd, cwd=ROOT, env=env, timeout=timeout_min * 60 + 300, capture_output=True, text=True)
    except subprocess.TimeoutExpired:
        return {"status": "timeout"}
    runs = logs.read(variant, "runs.jsonl")
    return runs[-1] if runs else {"status": "crashed", "error": "no run logged"}
