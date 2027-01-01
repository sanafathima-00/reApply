#!/usr/bin/env python3
"""PreToolUse guard: no submit/send/publish without a human decision, and no edits to protected files.

Decisions:
- "ask"  -> Claude Code shows the user a permission prompt; only the user can approve.
- "deny" -> the tool call is blocked and Claude is told why.
Every non-allow decision is appended to reapply-data/logs/guard.jsonl.
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])

IRREVERSIBLE = re.compile(
    r"\b(submit\w*|sends?\b|sending|send (?:the |this |an? )?\w+|publish\w*|post(?:s|ing)? (?:the |this |a )?"
    r"(?:comment|post|reply|message|update)|confirm(?:s|ing)? (?:the )?(?:application|submission|order|payment|"
    r"registration|booking|purchase)|finali[sz]\w*|finish(?:es|ing)? (?:the )?application|complete(?:s)? (?:the )?"
    r"(?:application|registration|purchase|order)|register(?:s|ing)? (?:for|me)|rsvp\w*|pay(?:s|ment)?\b|purchas\w*|"
    r"place(?:s)? (?:the |an )?order|check ?out|connection request|connect(?:s)? (?:with|to) |invit\w*|"
    r"withdraw\w*|delete(?:s)? (?:the )?(?:draft|message|application|account)|schedul\w* (?:the )?(?:email|send|message)|"
    r"apply now|easy apply|one-click apply|clicks? (?:the )?[\"']?apply[\"']?\s*(?:button)?$)",
    re.IGNORECASE)
SAFE_HINTS = re.compile(r"\b("
                        r"(?:filter|search|sort)s?\b|opens? (?:the )?(?:application form|menu|dialog|tab))", re.IGNORECASE)
SEND_TOOL = re.compile(r"(?:__|_)(send_message|send_email|send_draft|send|reply|forward(?:_emails)?|reply_all|create_post|publish\w*)$")
BASH_EXTERNAL = re.compile(r"\b(git\s+push|gh\s+(pr\s+(create|merge)|release\s+create|repo\s+create|issue\s+create|"
                           r"api\s+-X\s*(POST|PUT|PATCH|DELETE))|npm\s+publish|twine\s+upload|"
                           r"curl\b[^|]*\s(-X\s*(POST|PUT|PATCH|DELETE)|--data|-d\s))", re.IGNORECASE)
DENY_PATHS = [
    ("knowledge/resumes/master/", "Protect both master formats. Edit a separate copy only."),
    ("reapply-data/ops/", "Local operational storage is prohibited."),
    ("reapply-data/state/", "Local operational storage is prohibited."),
    ("reapply-data/logs/", "Logs are append-only and written by Reapply tools."),
]
ASK_PATHS = [
    ("profile.md", "profile.md is authoritative. Change it only with explicit user approval; ask about missing or conflicting facts."),
]


def _norm(path: str) -> str:
    p = str(path).replace("\\", "/")
    m = re.match(r"^/([a-zA-Z])/(.*)$", p)  # Git Bash style /d/... -> d:/...
    return f"{m.group(1)}:/{m.group(2)}" if m else p


def rel(path: str) -> str:
    p = _norm(path)
    root = _norm(str(ROOT)).rstrip("/")
    if p.lower().startswith(root.lower() + "/"):
        p = p[len(root) + 1:]
    return p.lstrip("./")


def decide(event: dict) -> tuple[str, str]:
    tool = event.get("tool_name", "")
    inp = event.get("tool_input") or {}

    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        target = rel(inp.get("file_path") or inp.get("notebook_path") or "")
        for prefix, reason in DENY_PATHS:
            if target.casefold().startswith(prefix.casefold()):
                return "deny", f"Reapply guard: {target} is protected. {reason}"
        for prefix, reason in ASK_PATHS:
            if target.casefold() == prefix.casefold():
                return "ask", f"Reapply guard: {reason}"
        return "allow", ""

    if tool in ("Bash", "PowerShell"):
        cmd = inp.get("command", "")
        if BASH_EXTERNAL.search(cmd):
            return "ask", "Reapply guard: this command publishes or sends data externally. The user must approve it."
        protected = r"[\"']?[^\s\"'|;&]*?(reapply-data[/\\]ops[/\\]ledger\.json|Sana Resume \(Master 2026-11\)\.(docx|pdf)|application-state\.json)"
        writers = (r"(?<![0-9&])>>?\s*|\b(Set-Content|Add-Content|Out-File|Remove-Item|Clear-Content)\b[^|;&\n]*?\s|"
                   r"\b(rm|mv|truncate|tee)\b(\s+-\S+)*\s+|\bsed\s+-i\S*\s+[^|;&\n]*?\s")
        if re.search(rf"({writers}){protected}", cmd, re.IGNORECASE):
            return "deny", "Reapply guard: shell writes to protected paths or the master resume are blocked."
        return "allow", ""

    if SEND_TOOL.search(tool):
        return "deny", f"Reapply guard: {tool} sends or publishes. The user must perform this action personally."

    if "claude-in-chrome" in tool or "Claude_Browser" in tool or "browser" in tool.lower():
        action = inp.get("action", "")
        summary = " ".join(str(inp.get(k, "")) for k in ("action_summary",))
        text = str(inp.get("text", ""))
        if tool.endswith("javascript_tool"):
            if re.search(r"\.submit\(|requestSubmit\(|dispatchEvent\([^)]*submit|click\(\)", text):
                return "ask", "Reapply guard: page script that submits or clicks. The user must approve it."
            return "allow", ""
        if tool.endswith("form_input"):
            return "allow", ""
        if action in ("left_click", "double_click", "triple_click", "key", "type", "right_click", "left_click_drag") or tool.endswith("browser_batch"):
            blob = summary if not tool.endswith("browser_batch") else json.dumps(inp)
            if action == "key" and re.search(r"\b(ctrl|cmd)\+(enter|return)\b", text, re.IGNORECASE):
                return "ask", "Reapply guard: Ctrl/Cmd+Enter usually sends or submits. The user must approve it."
            if IRREVERSIBLE.search(blob) and not SAFE_HINTS.search(blob):
                return "ask", ("Reapply guard: this browser action looks irreversible (submit / send / publish / pay / "
                               f"connect / register): {blob[:160]!r}. Approve only if you want it done now.")
        return "allow", ""
    return "allow", ""


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    decision, reason = decide(event)
    if decision == "allow":
        return 0
    log = ROOT / "reapply-data" / "logs" / "guard.jsonl"
    try:
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "tool": event.get("tool_name"),
                                     "decision": decision, "reason": reason[:300]}) + "\n")
    except OSError:
        pass
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                             "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
