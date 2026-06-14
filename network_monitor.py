#!/usr/bin/env python3
"""
network_monitor.py - simple NOC-style host availability monitor.

Pings each host in a list and reports UP or DOWN, appending every check to
monitor.log so you can review history. This mirrors what a Network Operations
Center (NOC) does: keep continuous eyes on whether infrastructure is reachable.

Usage:
    python3 network_monitor.py                # uses sample_hosts.txt
    python3 network_monitor.py myhosts.txt    # custom host list (one per line)
"""

import subprocess
import sys
import platform
from datetime import datetime


def ping(host, timeout=2):
    """Return True if the host replies to a single ping, else False."""
    # Ping flags differ between Windows ('-n') and macOS/Linux ('-c').
    count_flag = "-n" if platform.system() == "Windows" else "-c"
    try:
        result = subprocess.run(
            ["ping", count_flag, "1", host],
            capture_output=True,
            text=True,
            timeout=timeout + 2,
        )
        return result.returncode == 0
    except Exception:
        return False


def load_hosts(path):
    """Read hosts from a file, skipping blanks and lines starting with '#'."""
    with open(path) as f:
        return [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_hosts.txt"
    hosts = load_hosts(path)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    up = down = 0
    print(f"\nNetwork check @ {timestamp}")
    print("-" * 40)
    with open("monitor.log", "a") as log:
        for host in hosts:
            reachable = ping(host)
            status = "UP" if reachable else "DOWN"
            up, down = (up + 1, down) if reachable else (up, down + 1)
            print(f"  [{status:<4}] {host}")
            log.write(f"{timestamp}\t{host}\t{status}\n")
    print("-" * 40)
    print(f"  {up} up, {down} down, {len(hosts)} total\n")


if __name__ == "__main__":
    main()
