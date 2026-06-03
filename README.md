# Hooks

Reusable hooks for agentic development workflows.

This repository starts with a Codex Browser QA hook that injects lightweight browser-observation guidance before and after Codex-controlled browser tool use. The hook is designed to keep the active task primary while encouraging agents to notice visual, formatting, rendering, runtime, and regression signals during QA runbooks.

## Hooks

### Codex Browser QA

Path: `hooks/codex/browser-qa/`

Files:

- `browser-pretool-context.py`: command hook that emits Codex `additionalContext` for browser-related `PreToolUse` and `PostToolUse` events.
- `hooks.example.json`: example Codex hook registration.

The pre-tool context asks the agent to add a narrow visual/runtime QA pass while using the browser. The post-tool context asks the agent to classify observations as no issue, candidate regression, or blocked/insufficient evidence, and to prepare issue-ready packets only when evidence supports them.

## Install

Copy the relevant hook registration into your Codex hooks configuration, then replace the example command path with the absolute path to this checkout.

Example command path:

```json
"command": "python3 /Users/you/Documents/projects/hooks/hooks/codex/browser-qa/browser-pretool-context.py"
```

Codex may require hook trust approval in settings before command hooks execute.

## Validate

```bash
python3 tests/test_browser_pretool_context.py
python3 -m py_compile hooks/codex/browser-qa/browser-pretool-context.py
python3 -m json.tool hooks/codex/browser-qa/hooks.example.json
```

## Design Notes

- Hook output uses `hookSpecificOutput.additionalContext`.
- The matcher targets Browser-named tools and Codex Browser usage through `mcp__node_repl__js`.
- Non-browser Node REPL calls are ignored.
- GitHub issue creation is intentionally post-tool guidance only and remains authorization-bound.

## License

MIT
