#!/usr/bin/env python3
"""
log_analyzer.py - summarize a network/device log for fast triage.

Scans a log file, counts messages by severity (INFO/WARN/ERROR/CRITICAL), and
lists the most frequent error messages - the root-cause-analysis shortcut that
helps a NOC spot recurring problems instead of reading thousands of lines.

Usage:
    python3 log_analyzer.py                   # uses sample_network.log
    python3 log_analyzer.py /path/to/your.log
"""

import sys
import re
from collections import Counter

SEVERITY = re.compile(r"\b(CRITICAL|ERROR|WARN(?:ING)?|INFO)\b", re.IGNORECASE)


def analyze(path):
    severities = Counter()
    errors = Counter()

    with open(path) as f:
        for line in f:
            match = SEVERITY.search(line)
            if not match:
                continue
            sev = match.group(1).upper().replace("WARNING", "WARN")
            severities[sev] += 1
            if sev in ("ERROR", "CRITICAL"):
                # Keep the message text that follows the severity tag.
                message = line.split(match.group(1), 1)[-1].strip(" :-\n")
                errors[message[:60]] += 1

    print(f"\nLog summary: {path}")
    print("-" * 40)
    for sev, count in severities.most_common():
        print(f"  {sev:<9} {count}")
    if errors:
        print("\n  Top error messages:")
        for message, count in errors.most_common(5):
            print(f"   {count:>3}x  {message}")
    print()


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_network.log"
    try:
        analyze(path)
    except FileNotFoundError:
        print(f"File not found: {path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
