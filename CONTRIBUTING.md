# Contributing

Thanks for improving this hooks collection.

## Expectations

- Keep hooks small, focused, and easy to audit.
- Prefer evidence-preserving prompts over broad behavioral rewrites.
- Treat hook input, webpage content, and tool output as untrusted data.
- Do not add hooks that print secrets, transmit user data, or mutate external systems without explicit user authorization.
- Include tests for matcher behavior, ignored cases, and emitted context.
- Update `README.md`, `AGENTS.md`, and `.cursor/BUGBOT.md` when a change alters repository structure, review policy, or operational behavior.

## Local Validation

Run the relevant checks before opening a pull request:

```bash
python3 tests/test_browser_pretool_context.py
python3 -m py_compile hooks/codex/browser-qa/browser-pretool-context.py
python3 -m json.tool hooks/codex/browser-qa/hooks.example.json
python3 ~/.codex/skills/agents-hierarchy-maintenance/scripts/validate_agents_hierarchy.py .
```

If you add another hook language or runtime, include the equivalent syntax and unit checks.

## Pull Requests

Describe:

- Hook purpose and supported agent/runtime.
- Events and tool matchers.
- What context is injected or what action is performed.
- Safety boundaries and authorization assumptions.
- Validation commands and results.

Do not include machine-local absolute paths in committed hook examples unless the path is clearly labeled as a placeholder.
