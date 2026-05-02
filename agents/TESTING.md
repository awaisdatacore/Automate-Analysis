# Testing the Agents

These agents are currently **spec/documentation-based**, not ML model binaries. The best way to test them now is to validate the spec files and run quick smoke checks.

## 1) Run the built-in validation script

From repo root:

```bash
python3 agents/test_agents.py
```

Expected output:
- `[PASS]` for each agent README.
- Final line: `All agent specs passed validation`.

## 2) Manual checklist

For each file in `agents/*/README.md`, verify:
- Has purpose statement at the top.
- Includes `Responsibilities`, `Inputs`, and `Outputs` sections.
- Responsibilities match the intended agent behavior.

## 3) Optional CI command

If you want one command in CI:

```bash
python3 agents/test_agents.py && echo "Agent spec checks passed"
```

## 4) Next step (if you want real model behavior)

If you'd like, we can add executable Python implementations for each agent (e.g., `run.py` per agent) plus unit tests with `pytest`.
