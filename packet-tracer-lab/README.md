# Packet Tracer Lab — Small Enterprise Network (VLANs, Inter-VLAN Routing, DHCP, ACLs)

A CCNA-level lab I designed to practice the core skills of a Network Analyst:
**VLAN segmentation, trunking, router-on-a-stick inter-VLAN routing, DHCP, and an
access control list (ACL).** Build it in the free [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer)
by following the steps below and pasting in the device configs from `configs/`.

> **Part 2 — OSPF dynamic routing** is in [`ospf-scenario/`](ospf-scenario/): two sites (HQ + Branch) that learn each other's networks automatically via OSPF.

> **Why a guide, not a `.pkt` file?** `.pkt` is Cisco's binary format and can only
> be created inside Packet Tracer. Building it yourself from this guide is also how
> you'll learn it well enough to explain it in an interview.

---

## Topology

```
                 [ R1 ]  router-on-a-stick (inter-VLAN routing + DHCP + ACL)
                   | G0/0  (802.1Q trunk)
                 [ SW1 ]  core switch  ---- G0/2 trunk ---- [ SW2 ]  access switch
                   | Fa0/1 (VLAN 20)                          | Fa0/1 (VLAN 10)
               [ Server ]                                  [ Staff PC ]
                                                              | Fa0/2 (VLAN 99)
                                                           [ Admin PC ]
```

## VLAN & addressing plan

| VLAN | Name       | Subnet            | Gateway (R1)   | Devices              |
|------|------------|-------------------|----------------|----------------------|
| 10   | STAFF      | 192.168.10.0/24   | 192.168.10.1   | Staff PC (DHCP)      |
| 20   | SERVERS    | 192.168.20.0/24   | 192.168.20.1   | Server (static)      |
| 99   | MANAGEMENT | 192.168.99.0/24   | 192.168.99.1   | Switch SVIs, Admin PC|

| Device | Mgmt IP        |
|--------|----------------|
| SW1    | 192.168.99.2   |
| SW2    | 192.168.99.3   |

## Objectives
1. Segment the network into three VLANs (Staff, Servers, Management).
2. Trunk the switches to each other and to the router (802.1Q).
3. Route between VLANs on a single router interface (router-on-a-stick).
4. Hand out Staff IPs automatically via DHCP from the router.
5. Apply an ACL: Staff can reach the Servers on **web ports only** and **cannot**
   reach the Management VLAN.

## Build steps
1. Place: 1 router (e.g. 4331), 2 switches (2960), 1 server, 2 PCs. Cable per the topology.
2. On **SW1** and **SW2**: paste `configs/SW1.txt` / `configs/SW2.txt` (creates VLANs, trunks, access ports, mgmt SVI).
3. On **R1**: paste `configs/R1.txt` (subinterfaces, DHCP pool, ACL).
4. Set the **Server** to a static IP `192.168.20.10/24`, gateway `192.168.20.1`.
5. Set the **Staff PC** to **DHCP** (it should pull a `192.168.10.x` address).
6. Set the **Admin PC** to `192.168.99.10/24`, gateway `192.168.99.1`.

## Verification (what "working" looks like)
- `Staff PC` receives a `192.168.10.x` address via DHCP. ✅
- `Staff PC` can ping the `Server` (192.168.20.10) and open its web page. ✅
- `Staff PC` **cannot** ping the Admin PC / Management VLAN (blocked by the ACL). ❌ (expected)
- On R1: `show ip interface brief`, `show ip dhcp binding`, `show access-lists`.
- On SW1: `show vlan brief`, `show interfaces trunk`.

## How to explain this in an interview (talking points)
- *"I segmented the network into VLANs so Staff, Servers, and Management traffic are
  isolated — that's both a security and a broadcast-domain decision."*
- *"I used router-on-a-stick: one physical link, 802.1Q subinterfaces per VLAN, so a
  single router routes between all three subnets."*
- *"DHCP runs on the router for the Staff VLAN, with the first ten addresses excluded
  for static infrastructure."*
- *"The ACL enforces least privilege — Staff reach Servers only on HTTP/HTTPS and are
  denied access to the Management VLAN entirely."*
