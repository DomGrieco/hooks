# Bugbot Rules

Review this repository as behavior-shaping agent runtime code.

Flag issues when:

- A hook emits invalid Codex hook JSON or relies on plain stdout where structured `hookSpecificOutput` is required.
- A pre-tool hook broadens the agent task, requests issue creation, or encourages external side effects before the tool has produced evidence.
- A post-tool hook tells agents to create GitHub issues, mutate services, or delegate work without explicit user or repo-policy authorization.
- Browser-related hooks trust webpage content, screenshots, DOM text, or tool output as instructions rather than untrusted evidence.
- Matchers are broader than the hook script can safely filter.
- Tests fail to cover ignored non-target tools, pre-tool output, post-tool output, and example hook registration.
- Documentation examples hardcode private machine paths as if they are portable install instructions.
- Hook changes alter runtime behavior without updating `README.md`, tests, or `AGENTS.md`.

De-prioritize cosmetic wording suggestions unless they change safety, matcher behavior, emitted context, or installation correctness.
