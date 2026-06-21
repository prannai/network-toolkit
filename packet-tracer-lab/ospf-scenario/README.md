# Packet Tracer Lab — Part 2: Two-Site OSPF Dynamic Routing

Part 1 covered a single site (VLANs, inter-VLAN routing, DHCP, ACLs). This part adds
the **CCNA routing core: OSPF dynamic routing between two sites.** Two routers (HQ and
Branch) connect over a WAN link and use **OSPF** to automatically learn each other's
LANs — so a PC at HQ can reach a PC at Branch without any manual (static) routes.

> Build it in Cisco Packet Tracer by following the steps and pasting in `configs/R1.txt`
> and `configs/R2.txt`. Building it yourself is how you'll be able to explain OSPF in an interview.

---

## Topology

```
   [ PC1 ]                                            [ PC2 ]
 192.168.1.10                                       192.168.2.10
      |                                                  |
   G0/1                                               G0/1
   [ R1 / HQ ] ---- G0/0 ==== WAN 10.0.0.0/30 ==== G0/0 ---- [ R2 / Branch ]
  192.168.1.1        10.0.0.1                10.0.0.2         192.168.2.1
           \________________ OSPF area 0 ________________/
```

## Addressing plan

| Device | Interface | IP address | Purpose |
|--------|-----------|------------|---------|
| R1 (HQ) | G0/1 | 192.168.1.1 /24 | HQ LAN gateway |
| R1 (HQ) | G0/0 | 10.0.0.1 /30 | WAN link to R2 |
| R2 (Branch) | G0/1 | 192.168.2.1 /24 | Branch LAN gateway |
| R2 (Branch) | G0/0 | 10.0.0.2 /30 | WAN link to R1 |
| PC1 | — | 192.168.1.10 /24, GW 192.168.1.1 | HQ host |
| PC2 | — | 192.168.2.10 /24, GW 192.168.2.1 | Branch host |

## Objective
Use **OSPF** so each router automatically advertises its LAN to the other. After OSPF
converges, PC1 (HQ) can ping PC2 (Branch) even though neither router has a static route —
the route was *learned* dynamically.

## Build steps
1. Place **2 routers** (2911) and **2 PCs**. Cable: R1 G0/0 ↔ R2 G0/0 (the WAN link),
   R1 G0/1 ↔ PC1, R2 G0/1 ↔ PC2 (use the Automatic cable if unsure).
2. On **R1**: paste `configs/R1.txt`. On **R2**: paste `configs/R2.txt`.
3. Set **PC1** = `192.168.1.10 /24`, gateway `192.168.1.1`. Set **PC2** = `192.168.2.10 /24`, gateway `192.168.2.1`.

## Verification (proof OSPF works)
- On R1: `show ip ospf neighbor` → you should see **R2 (2.2.2.2)** as a neighbor (state FULL).
- On R1: `show ip route ospf` → you should see `192.168.2.0/24` learned via OSPF (marked **`O`**).
- From **PC1**, `ping 192.168.2.10` → **Success** ✅ — that ping crossed a route OSPF learned by itself.

## How to explain this in an interview
- *"I configured OSPF in area 0 on two routers so each advertises its LAN. The neighbors
  form an adjacency, exchange link-state info, and build their routing tables automatically —
  so end hosts at both sites can reach each other with no static routes."*
- *"I verified it with `show ip ospf neighbor` (adjacency FULL), `show ip route ospf` (the `O`
  route), and an end-to-end ping."*
- *"The win of dynamic routing over static is that if a link or route changes, OSPF reconverges
  on its own — you don't hand-edit routes."*
