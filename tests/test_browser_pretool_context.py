#!/usr/bin/env python3
import json
import subprocess
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
HOOK = REPO_ROOT / "hooks" / "codex" / "browser-qa" / "browser-pretool-context.py"
HOOKS_JSON = REPO_ROOT / "hooks" / "codex" / "browser-qa" / "hooks.example.json"


def run_hook(payload):
    return subprocess.run(
        ["python3", str(HOOK)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
    )


class BrowserToolContextTest(unittest.TestCase):
    def test_injects_pretool_browser_observation_contract_without_issue_guidance(self):
        result = run_hook(
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "mcp__node_repl__js",
                "tool_input": {
                    "code": "globalThis.browser = await agent.browsers.get(\"iab\"); await tab.playwright.domSnapshot();"
                },
            }
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        hook_output = output["hookSpecificOutput"]
        self.assertEqual(hook_output["hookEventName"], "PreToolUse")
        self.assertIn("additionalContext", hook_output)
        context = hook_output["additionalContext"]
        self.assertIn("browser observation contract", context)
        self.assertIn("DOM/screenshot/runtime signals", context)
        self.assertIn("evidence boundary", context)
        self.assertNotIn("GitHub issue", context)

    def test_ignores_non_browser_node_repl_code(self):
        result = run_hook(
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "mcp__node_repl__js",
                "tool_input": {"code": "console.log(2 + 2)"},
            }
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_injects_for_explicit_browser_named_mcp_tool(self):
        result = run_hook(
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "mcp__browser__navigate",
                "tool_input": {"url": "http://localhost:3000"},
            }
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(output["hookSpecificOutput"]["hookEventName"], "PreToolUse")

    def test_injects_posttool_issue_handling_guidance_for_browser_observation(self):
        result = run_hook(
            {
                "hook_event_name": "PostToolUse",
                "tool_name": "mcp__node_repl__js",
                "tool_input": {
                    "code": "await tab.playwright.domSnapshot(); await nodeRepl.emitImage(await tab.screenshot());"
                },
                "tool_response": {
                    "content": [{"type": "text", "text": "button overlaps checkout summary"}]
                },
            }
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        hook_output = output["hookSpecificOutput"]
        self.assertEqual(hook_output["hookEventName"], "PostToolUse")
        context = hook_output["additionalContext"]
        self.assertIn("candidate regression", context)
        self.assertIn("issue-ready packet", context)
        self.assertIn("GitHub issue", context)
        self.assertIn("model proposes, policy authorizes", context)

    def test_ignores_non_browser_posttool_node_repl_code(self):
        result = run_hook(
            {
                "hook_event_name": "PostToolUse",
                "tool_name": "mcp__node_repl__js",
                "tool_input": {"code": "console.log(2 + 2)"},
                "tool_response": {"content": [{"type": "text", "text": "4"}]},
            }
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_hook_example_registers_pre_and_post_tool_use(self):
        hook_config = json.loads(HOOKS_JSON.read_text())

        self.assertIn("PreToolUse", hook_config["hooks"])
        self.assertIn("PostToolUse", hook_config["hooks"])
        self.assertEqual(
            hook_config["hooks"]["PreToolUse"][0]["matcher"],
            "^mcp__node_repl__js$|[Bb]rowser",
        )
        self.assertEqual(
            hook_config["hooks"]["PostToolUse"][0]["matcher"],
            "^mcp__node_repl__js$|[Bb]rowser",
        )


if __name__ == "__main__":
    unittest.main()
