#!/usr/bin/env python3
"""Run a command with OPENROUTER_API_KEY selected from OPENROUTER_API_KEY_<slot>.

This keeps the actual key out of the process command line while still allowing
parallel runs to use different OpenRouter keys.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from dotenv import dotenv_values


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slot", required=True, choices=["A", "B"])
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    if args.command and args.command[0] == "--":
        args.command = args.command[1:]
    if not args.command:
        parser.error("missing command")

    env_file = Path(".env")
    values = dotenv_values(env_file)
    key_name = f"OPENROUTER_API_KEY_{args.slot}"
    key = values.get(key_name)
    if not key:
        raise SystemExit(f"{key_name} is not set in {env_file}")

    env = os.environ.copy()
    env["OPENROUTER_API_KEY"] = key
    os.execvpe(args.command[0], args.command, env)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
