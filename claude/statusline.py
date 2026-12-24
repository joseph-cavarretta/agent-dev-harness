#!/usr/bin/env python3
"""Claude Code status line: model · effort · context % · cost, in Atom One Dark colors.

Claude Code pipes the session JSON on stdin and shows the first line printed.
"""

import json
import sys

RESET = "\033[0m"
GRAY = "\033[38;2;92;99;112m"  # #5c6370
CYAN = "\033[38;2;86;182;194m"  # #56b6c2
PURPLE = "\033[38;2;198;120;221m"  # #c678dd
GREEN = "\033[38;2;152;195;121m"  # #98c379
YELLOW = "\033[38;2;229;192;123m"  # #e5c07b
RED = "\033[38;2;224;108;117m"  # #e06c75

DOT = f" {GRAY}·{RESET} "


def _section(session: dict[str, object], key: str) -> dict[str, object]:
    """Return a nested object from the session JSON, or an empty dict if absent."""
    value = session.get(key)
    return value if isinstance(value, dict) else {}


def _threshold_color(value: float, low: float, high: float) -> str:
    """Green below low, yellow below high, red otherwise."""
    if value < low:
        return GREEN
    if value < high:
        return YELLOW
    return RED


def render(session: dict[str, object]) -> str:
    """Build the colored status line from the session JSON."""
    segments: list[str] = []

    model = _section(session, "model")
    name = model.get("display_name") or model.get("id")
    if name:
        segments.append(f"{CYAN}{name}{RESET}")

    effort = _section(session, "effort").get("level")
    if effort:
        segments.append(f"{PURPLE}{effort}{RESET}")

    used_pct = _section(session, "context_window").get("used_percentage")
    if isinstance(used_pct, int | float):
        color = _threshold_color(used_pct, 50, 80)
        segments.append(f"{color}{used_pct:.0f}%{RESET}")

    cost = _section(session, "cost").get("total_cost_usd")
    if isinstance(cost, int | float):
        segments.append(f"{_threshold_color(cost, 2, 5)}${cost:.2f}{RESET}")

    return DOT.join(segments)


def main() -> None:
    """Read the session JSON from stdin and print the status line."""
    try:
        session = json.load(sys.stdin)
    except json.JSONDecodeError:
        session = {}
    print(render(session if isinstance(session, dict) else {}))


if __name__ == "__main__":
    main()
