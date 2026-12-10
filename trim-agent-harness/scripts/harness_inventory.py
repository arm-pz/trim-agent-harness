#!/usr/bin/env python3
"""Inventory an agent harness: prompt size, prescriptive rules, tools, timeouts, compaction.

Standard library only. Reads files, never edits them. Prints a plain-text report
so two runs on the same files give the same output.

Usage:
  python harness_inventory.py --prompt system.md [--prompt more.md]
                              [--tools tools.json] [--config agent.json ...]

--prompt  Text file holding the system prompt (repeatable).
--tools   JSON: a list of tool schemas or names, or an object with a "tools" list.
--config  Any text/JSON/YAML/TOML file to scan for timeouts and compaction
          settings (repeatable). A JSON config with a "prompt" string or a
          "tools" list is also used as prompt/tools input.

Exit codes: 0 report printed, 2 bad input.
"""
import argparse
import json
import re
import sys

# Words that tell the model HOW to work (axis A1). shortcut: English only,
# a keyword heuristic; a human still judges each hit.
RULE_RE = re.compile(
    r"\b(always|never|must|do not|don't|prefer|make sure|you should|before (?:you|editing|making|running)"
    r"|first,|step \d|checklist|lifecycle|verify|remember to|important:)",
    re.IGNORECASE,
)
# Key names that fix execution time or memory policy in advance (axes A2, A3).
TIMEOUT_RE = re.compile(r"[\w.\-]*timeout[\w.\-]*\"?\s*[:=]\s*\"?(\d+(?:\.\d+)?)", re.IGNORECASE)
COMPACT_RE = re.compile(
    r"[\w.\-]*(compact|summar|threshold|truncat|max_output|context_limit|auto_compress)[\w.\-]*\"?\s*[:=]\s*\"?(\d+(?:\.\d+)?%?)",
    re.IGNORECASE,
)
MAX_RULE_LINES = 25


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError as exc:
        print(f"error: cannot read {path}: {exc}", file=sys.stderr)
        sys.exit(2)


def tokens(text):
    # shortcut: ~4 chars per token; use the provider's tokenizer for exact counts.
    return round(len(text) / 4)


def tool_names(data):
    if isinstance(data, dict):
        data = data.get("tools", [])
    names = []
    for item in data if isinstance(data, list) else []:
        if isinstance(item, str):
            names.append(item)
        elif isinstance(item, dict):
            fn = item.get("function", item)
            names.append(str(fn.get("name", "?")))
    return names


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--prompt", action="append", default=[])
    ap.add_argument("--tools")
    ap.add_argument("--config", action="append", default=[])
    args = ap.parse_args(argv)
    if not (args.prompt or args.tools or args.config):
        ap.print_usage(sys.stderr)
        return 2

    prompt_parts, tools, tool_text, settings = [], [], "", []

    for path in args.prompt:
        prompt_parts.append((path, read(path)))

    if args.tools:
        tool_text = read(args.tools)
        try:
            tools = tool_names(json.loads(tool_text))
        except json.JSONDecodeError as exc:
            print(f"error: {args.tools} is not JSON: {exc}", file=sys.stderr)
            return 2

    for path in args.config:
        text = read(path)
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = None
        if isinstance(data, dict):
            if isinstance(data.get("prompt"), str) and not data["prompt"].startswith("file://"):
                prompt_parts.append((f"{path}#prompt", data["prompt"]))
            if isinstance(data.get("tools"), list) and not tools:
                tools = tool_names(data)
                tool_text = json.dumps(data["tools"])
        for n, line in enumerate(text.splitlines(), 1):
            for m in TIMEOUT_RE.finditer(line):
                settings.append(("timeout", path, n, m.group(0).strip()))
            for m in COMPACT_RE.finditer(line):
                settings.append(("memory", path, n, m.group(0).strip()))

    print("# Harness inventory")
    print()
    print("## A1 prompt (strategy)")
    total_words = 0
    for path, text in prompt_parts:
        words = len(text.split())
        total_words += words
        print(f"- {path}: {words} words, ~{tokens(text)} tokens")
    print(f"- total prompt words: {total_words} (Freehand reference: ~200)")
    hits = []
    for path, text in prompt_parts:
        for n, line in enumerate(text.splitlines(), 1):
            # A prompt stored as one long line still yields one hit per sentence.
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                if RULE_RE.search(sentence):
                    hits.append(f"  {path}:{n}: {sentence.strip()[:160]}")
    print(f"- prescriptive sentences: {len(hits)}")
    for h in hits[:MAX_RULE_LINES]:
        print(h)
    if len(hits) > MAX_RULE_LINES:
        print(f"  ... {len(hits) - MAX_RULE_LINES} more")
    print()
    print("## A2 tools (execution)")
    print(f"- tool count: {len(tools)} (Freehand reference: 1, bash with a model-set timeout)")
    if tools:
        print(f"- names: {', '.join(tools)}")
    if tool_text:
        print(f"- schema size: ~{tokens(tool_text)} tokens")
    timeouts = [s for s in settings if s[0] == "timeout"]
    print(f"- fixed timeout settings: {len(timeouts)}")
    for _, path, n, text in timeouts:
        print(f"  {path}:{n}: {text}")
    print()
    print("## A3 memory")
    mem = [s for s in settings if s[0] == "memory"]
    print(f"- compaction/truncation settings: {len(mem)}")
    for _, path, n, text in mem:
        print(f"  {path}:{n}: {text}")
    if not args.config:
        print("- no --config given: timeouts and compaction were not scanned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
