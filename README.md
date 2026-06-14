# Network Operations Toolkit

A small set of command-line tools I built to practice the day-to-day work of a
**Network / NOC Analyst** — monitoring host availability, subnetting, and
log triage. Each tool is a single Python file with no external dependencies,
so it runs anywhere Python 3 is installed.

**Author:** Pranay Pusuluru · [linkedin.com/in/pranaypusuluru](https://linkedin.com/in/pranaypusuluru)

---

## Tools

### 1. `network_monitor.py` — host availability monitor
Pings a list of hosts and reports which are **UP** or **DOWN**, appending every
check to `monitor.log` for history. This is the core idea behind a Network
Operations Center: continuous visibility into whether infrastructure is reachable.

```bash
python3 network_monitor.py                # uses sample_hosts.txt
python3 network_monitor.py myhosts.txt    # your own list
```

### 2. `subnet_calculator.py` — IPv4 subnet breakdown
Takes a network in CIDR notation and prints the network address, broadcast,
netmask, usable host range, and host count — the everyday math behind planning
and troubleshooting networks.

```bash
python3 subnet_calculator.py 192.168.1.0/24
```

### 3. `log_analyzer.py` — log triage for root-cause analysis
Scans a device/network log, counts messages by severity, and lists the most
frequent errors — the shortcut a NOC uses to spot recurring problems instead of
reading thousands of lines by hand.

```bash
python3 log_analyzer.py                   # uses sample_network.log
python3 log_analyzer.py /path/to/your.log
```

---

## What this demonstrates
- **Networking fundamentals:** subnetting, CIDR, IP addressing
- **NOC operations:** availability monitoring, alerting logic, log-based RCA
- **Automation:** turning repetitive manual checks into repeatable scripts (Python)

## Roadmap
- [ ] Add a Cisco Packet Tracer lab topology (multi-VLAN + routing + ACLs)
- [ ] Email/Slack alerting when a host goes DOWN
- [ ] Simple web dashboard for live status

## License
MIT — see [LICENSE](LICENSE).
