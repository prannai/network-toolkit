#!/usr/bin/env python3
"""
subnet_calculator.py - break down an IPv4 subnet from CIDR notation.

Give it a network in CIDR form (e.g. 192.168.1.0/24) and it prints the network
address, broadcast, netmask, usable host range, and host count - the everyday
math a network engineer does when planning or troubleshooting a network.

Usage:
    python3 subnet_calculator.py 192.168.1.0/24
"""

import sys
import ipaddress


def describe(cidr):
    # strict=False lets you pass a host address (192.168.1.10/24), not just the
    # network address, and still get the right subnet.
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = list(net.hosts())

    print(f"\nSubnet: {net.with_prefixlen}")
    print("-" * 40)
    print(f"  Network address : {net.network_address}")
    print(f"  Broadcast       : {net.broadcast_address}")
    print(f"  Netmask         : {net.netmask}")
    print(f"  Wildcard mask   : {net.hostmask}")
    if hosts:
        print(f"  Usable range    : {hosts[0]} - {hosts[-1]}")
    usable = max(net.num_addresses - 2, 0)
    print(f"  Usable hosts    : {usable}")
    print()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 subnet_calculator.py <CIDR>   e.g. 192.168.1.0/24")
        sys.exit(1)
    try:
        describe(sys.argv[1])
    except ValueError as err:
        print(f"Invalid input: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
