# Resource Discovery

Source slides: [[05_Resource_Discovery_newCD.pdf]] (Dr. Thomas Springer, Winter Term 2026/2027)

## Learning Objectives (Slide 2)

After studying this lecture, you should be able to:
1. **Distinguish** naming services and directory services based on their purpose, architecture, advantages, and limitations.
2. **Design** distributed systems by selecting appropriate resource discovery approaches.
3. **Analyze** scaling and fault-tolerance mechanisms in distributed systems using `DNS` as a case study.

**Prerequisites & Connections:**
- `RPC binding` mechanisms (`Direct Addressing`, `Broadcast`, `Directory Service`) from [[Communication Notes|03 — Communication]].
- `Scalability`, `fault tolerance`, and the `CAP theorem` from [[Foundations of Distributed Systems|01 — Foundations]].

---

## 1. Problem Description & Level of Indirection (Slides 4–6)

### Why do we need resource discovery?
- Nodes on the Internet are reached via numeric **IP addresses** (e.g., `tu-dresden.de` → `141.76.14.10`).
- Humans are bad at memorizing numbers, while machines require them.
- Addresses are allocated dynamically or change over time (`DHCP`, `VMs`, scaling, failover).

### Core Solution: Level of Indirection
Introduce a **level of indirection** that maps symbolic, human-readable, **location-independent** names (or attribute descriptions) to current IP addresses at runtime:

```text
Client ──(1. Symbolic Name / Query)──────▶ [ Resource Discovery ]
                                                    │
Client ◀──(2. Current IP Address)───────────────────┘
  │
  └──────────(3. Direct Communication)────────────▶ Target Node (141.76.14.10)
```

### Three Discovery Queries to Answer
1. **Name-to-address:** *Which IP address belongs to a symbolic name?* → Solved by `DNS`.
2. **Attribute-based:** *Which service/resource fits my requirements best?* → Requires extended resource info (`Directory Service`).
3. **Proximity-aware:** *What is the resource in closest proximity that fits my query?* → Requires extended resource info.

### Connection to RPC Binding (Slide 6)
The three `RPC binding` approaches map directly onto the resource discovery mechanisms in this lecture:
- **Direct Addressing** (static local lookup table)
- **Broadcast** (dynamic local discovery, e.g., `DHCP`)
- **Directory / Naming Service** (separate distributed service, e.g., `DNS`, `X.500` / `LDAP`)

---

## 2. Basic Discovery Approaches (Slides 7–14)

### 2.1 Direct Addressing (Slides 7–8)
Each client maintains a local `Name | Address` table (e.g., `/etc/hosts`) and resolves names locally before contacting the target server.

```text
┌─────────────────────────────┐         ┌────────────────────────┐
│           Client            │         │  Website tu-dresden.de │
│  [Browser] ──▶ ┌────┬────┐  │         │                        │
│                │Name│Addr│──┼────────▶│  IP: 141.76.14.10      │
│                └────┴────┘  │         └────────────────────────┘
└─────────────────────────────┘
```

| Advantages | Limitations |
| --- | --- |
| Simple and fast address resolution | Mainly static information |
| No network communication or additional service needed | High effort managing local tables across many clients |
| Easy to handle in small systems | High redundancy of records (copied on every client) |
| Supports fast local changes and testing | Potential consistency issues (stale entries) |

### 2.2 Broadcast — DHCP (Slides 9–14)
When a new host joins a local network (`LAN`), it has no IP address and no preconfigured server address. **Dynamic Host Configuration Protocol (`DHCP`)** discovers a server and obtains network configuration via **subnet broadcast** in four steps (`DORA`):

```text
DHCP Client          LAN (Broadcast)      Host 1    DHCP Server 1   Host 2    DHCP Server 2
    │                      │                │             │            │            │
    │── 1. DHCPDISCOVER ──▶│═(par bcast)════╪════════════▶│═══════════▶│═══════════▶│
    │                      │                │             │            │            │
    │◀─ 2. DHCPOFFER (S1) ─│◀─────────────────────────────│            │            │
    │◀─ 2. DHCPOFFER (S2) ─│◀───────────────────────────────────────────────────────│
    │                      │                │             │            │            │
    │── 3. DHCPREQUEST ───▶│═(par bcast)════╪════════════▶│═══════════▶│═══════════▶│
    │   (selected: S1)     │                │             │            │            │
    │◀─ 4. DHCPACK (S1) ───│◀─────────────────────────────│            │            │
```

- **Why is Step 3 (`DHCPREQUEST`) broadcast instead of unicast?** It informs **all** `DHCP` servers on the subnet which offer was accepted, so unselected servers (here `server 2`) know their offer was declined and can release the provisionally reserved IP back to their pool.
- In Step 4 (`DHCPACK`), the selected server assigns the IP address along with network configuration — including the list of **`DNS` server addresses** (Slides 21–22).
- Non-DHCP hosts (`Host 1`, `Host 2`) receive the broadcast frames on the `LAN` and ignore them.

| Advantages | Limitations |
| --- | --- |
| No binding information required at clients beforehand | Network communication necessary for resolution |
| Dynamic gathering of address info at runtime | Broadcast may be unsupported or limited to local networks (`LAN`) |
| Address updates are easy; no redundancy in address data | High overhead in large infrastructures due to flooding → high network load |
| No separate discovery service necessary; well suited for local networks | |

> _Watch out:_
> - A laptop **just joining Wi-Fi / LAN** without an IP address uses **`Broadcast / DHCP`**, **not** `Direct Addressing`.
> - When explaining why an approach fails in an exam scenario, tie limitations directly to the scenario's constraints (e.g., *global clients* → routers block subnet broadcasts; *frequent IP changes across millions of clients* → static tables fail on management effort and consistency, not just redundancy).

---

## 3. Distributed Naming Service — DNS Structure (Slides 15–18)

The **Internet Domain Name System (`DNS`)** is the global naming service of the Internet.
- Maps symbolic domain names to IP addresses (and supports queries for services such as Web servers or RTP gateways).
- Uses **no single central name server** to avoid a single point of failure (`SPOF`) and performance bottleneck.

### 3.1 Hierarchical Namespace & Domain Names (Slides 16–17)
- Organized as a tree of contexts (**domains**) rooted at `.` (`root`).
- A **domain name** is the path along contexts from a node up to `root` (e.g., `order.supplier.com.` — the trailing dot represents `root`).
- Top-level name assignment is coordinated by `ICANN` *(Slide 16 writes "Internet Corporation for Assigned Names & Attributes"; the official name is "Internet Corporation for Assigned Names and Numbers")* and authorized companies/registrars.

```text
                         [ root (.) ]
                 ┌────────────┼────────────┐
              [ de ]       [ com ]      [ edu ]
            ┌────┴────┐                 ┌──┴───┐
     [uni-leipzig] [tu-dresden]    [berkeley] [ mit ]
                   ┌───┼───┐                  ┌──┴──┐
                 [inf][el][www]        [engineering][eecs]
```

### 3.2 `Domain` vs. `Zone` (Slide 16)
- **`Domain` (logical subtree):** A node and **everything beneath it** in the naming tree. Domains **overlap / nest** inside each other.
- **`Zone` (administrative partition):** A contiguous, **non-overlapping** portion of the namespace managed by an authoritative name server (or server group). Delegated subtrees are **excluded** from the parent zone.

```text
DOMAINS (nested — logical name tree)         ZONES (non-overlapping — server cut)
┌──────────────────────────────────┐         ┌───────────────────────────┐
│ Domain: tu-dresden.de            │         │ Zone: tu-dresden.de       │
│   tu-dresden.de                  │         │   tu-dresden.de           │
│    ├── www.tu-dresden.de         │         │   www.tu-dresden.de       │
│    └── ┌───────────────────────┐ │         │   (NS pointer to inf)     │
│        │ Domain: inf.tu-dresden│ │         └─────────────┬─────────────┘
│        └───────────────────────┘ │                       │ delegated
└──────────────────────────────────┘                       ▼
                                             ┌───────────────────────────┐
                                             │ Zone: inf.tu-dresden.de   │
                                             │   inf.tu-dresden.de       │
                                             └───────────────────────────┘
```

> _Watch out:_ Delegating `inf.tu-dresden.de` keeps it inside the `tu-dresden.de` **domain** (logical name hierarchy), but **removes** it from the `tu-dresden.de` **zone** — it forms its own separate zone. `www.tu-dresden.de` (not delegated) stays in the `tu-dresden.de` zone.

### 3.3 Zone Data: Resource Records (Slide 18)
Each zone stores a table of **Resource Records (`RR`)** with format `Owner name | Type | Record data`:

| Owner name | Type | Record data | Purpose |
| --- | --- | --- | --- |
| `edu.` | `NS` | `a.edu-servers.net.` | Delegates `edu.` to this authoritative **Name Server** |
| `a.edu-servers.net.` | `A` | `192.5.6.30` | Maps hostname to **IPv4 address** *(IPv6 uses `AAAA`)* |
| `eecs.mit.edu.` | `A` | `18.25.0.23` | Final IPv4 address of the target host |

- **Why include `NS` + `A` together?** The `NS` record only gives a symbolic **hostname**, but network packets can only be sent to an **IP address**. Including the `A` record lets the resolver contact the delegated server immediately without performing an extra DNS lookup first.

*(Note: Slide 18's printed table contains a minor typo writing `a.root-servers.net.` in the `NS` row for `edu.` while the `A` row below writes `a.edu-servers.net.`; in real `DNS`, the `NS` record refers to `a.edu-servers.net.`.)*

---

## 4. DNS Name Resolution (Slides 19–39)

### 4.1 Bootstrapping
1. **Client → `Recursive resolver`:** The client runs a minimal **`stub resolver`**. It obtains the IP address of its local **`recursive resolver`** via **`DHCP`** network configuration (Slides 21–22).
2. **`Recursive resolver` → `root`:** The recursive resolver comes preconfigured with **`root` server hints** (`.` `NS` records + `A` records, e.g., `a.root-servers.net.` → `198.41.0.4`, Slides 24–25).

### 4.2 Worked Example: Resolving `eecs.mit.edu IN A` (Slides 26–38)
(`IN` = Internet class; `A` = IPv4 address record.)

```text
Client                                                Authoritative Zone Servers
(stub resolver)         Recursive Resolver            (Hierarchical Zones)
      │                         │
      │── 1. eecs.mit.edu IN A ▶│  (recursive query)
      │                         │── 2. eecs.mit.edu IN A ──▶ [ root ] (198.41.0.4)
      │                         │◀─ 3. referral: edu. ───────┘  (NS + A: 192.5.6.30)
      │                         │
      │                         │── 4. eecs.mit.edu IN A ──▶ [ edu  ] (192.5.6.30)
      │                         │◀─ 5. referral: mit.edu ────┘  (NS: asia1.akam.net, NO A!)
      │                         │
      │                         │  * Slide 31: no A/AAAA provided for asia1.akam.net,
      │                         │    so resolver resolves it first → 95.100.175.6
      │                         │
      │                         │── 6. eecs.mit.edu IN A ──▶ [ mit  ] (95.100.175.6)
      │                         │◀─ 7. A: 18.25.0.23 ────────┘  (authoritative answer)
      │◀─ 8. A: 18.25.0.23 ─────│
```

- **Delegation / Referral (Slides 27–28):** If an authoritative server cannot directly answer a query, it returns the list of `NS` records (and `A`/`AAAA` records if available) for the next zone. The resolver selects one entry for the next query.
- **Missing `A`/`AAAA` record (Slide 31):** At Step 5, `edu` returns `mit.edu. NS asia1.akam.net.` (and `eur5.akam.net`) with no `A`/`AAAA` record because `akam.net` is outside `.edu`. The resolver must first resolve `asia1.akam.net.` to its IP (`95.100.175.6`) before querying `mit`.
- **Recursive vs. Iterative:**
  - Steps `1 → 8` (`Client ↔ Recursive resolver`) are **recursive** (client sends one query and expects the final answer).
  - Steps `2 → 7` (`Recursive resolver ↔ authoritative servers`) are **iterative** (each server immediately replies with a referral or the final answer; the resolver drives the remaining hops).

### 4.3 Why do `root` and `TLD` servers use iterative referrals?
For **scalability** and **DoS resistance**. Handling recursive queries would force `root`/`TLD` servers to hold waiting state and execute multi-hop lookups for billions of global requests. Returning a small, **stateless** referral offloads multi-hop work and state to distributed recursive resolvers.

### 4.4 Practical Tool (Slide 39)
```bash
dig +trace -t A eecs.mit.edu
```
Displays the live iterative referral chain starting from the root servers down to the authoritative answer.

---

## 5. DNS Scalability, Fault Tolerance & CAP Theorem (Slides 40–57)

### 5.1 Motivation (Slide 41)
`DNS` handles massive global load (e.g., Cloudflare reported ~67 million authoritative and resolver queries/sec across its network, and its `1.1.1.1` public resolver averaged ~1.9 trillion queries/day in early 2025) while remaining resilient to server failures and attacks.

### 5.2 Scale Cube Analysis of DNS (Exact Taxonomy — Slide 54)

```text
        Y-axis: Partitioning application logic
        ▲       (split by functional role)
        │
        │     ╱ Z-axis: Partitioning data
        │   ╱   (split namespace into disjoint zones)
        │ ╱
 (0,0,0)└────────────────────────▶ X-axis: Replication
                                   (clone services, data, or both)
```

| Scale Cube Category (Slide 54) | Concrete `DNS` Mechanisms | Effect (Scalability / Fault Tolerance) |
| --- | --- | --- |
| **X-axis:** Replicating services, data, or both | • **Multiple authoritative nameservers per zone** (`one primary` + `one or more secondaries`, Slide 48)<br>• **Asynchronous zone replication** from primary to secondaries<br>• **`IP anycast` across sites** (Slides 52–53)<br>• **Load balancing within a site** & retries (Slides 49–50) | **Both:** spreads query load across replicas; keeps serving if a server or site fails (or is attacked) |
| **Y-axis:** Partitioning application logic | • **Separation of `recursive resolution` and `authoritative serving`** | **Both:** keeps authoritative servers stateless and fast; clients (`stub resolvers`) stay lightweight |
| **Z-axis:** Partitioning data | • **Hierarchical partitioning of the `DNS` namespace into `zones`** and delegation to authoritative nameservers (Slide 43) | **Scalability & fault isolation:** no server stores the entire Internet; failure in one zone does not break unrelated zones |
| **Further support** *(scalability & fault tolerance)* | • **`TTL`-based caching** of answers **and delegations** (Slides 44–46)<br>• **Serve Stale** (Slide 51)<br>• **Negative caching** (`RFC 2308`, Slide 47)<br>• **Caching resolution failures** (`RFC 9520`, Slide 47) | **Scalability:** drastically cuts upstream queries to `root`/`TLD`/authoritative servers.<br>**Fault tolerance:** reduces retry storms and keeps serving briefly during outages |

**Key implementation details from Slides 47–53:**
- **Primary & Secondary servers (Slide 48):** Secondaries fetch zone changes from the primary and answer from local copies. Placed in separate networks/locations, they keep serving during a primary outage until the zone's **`EXPIRE`** interval elapses.
- **Load balancing & retries (Slides 49–50):** DNS servers can return entry lists in configurable order: **`Fixed`** (zonefile order), **`Random`**, or **`Cyclic`** (**Round-Robin**, default). Resolvers may pick randomly and **retry** another entry if a query fails.
- **Root server `IP anycast` (Slides 52–53):** `13` named root server identities (`[a-m].root-servers.net`), consisting of `2047` operational instances operated by `12` independent operators (as of 2026-12-02). Spatially distributed servers with identical content share one IP address (e.g., `D` = `199.7.91.13` in both Berlin and Dresden).
- **Serve Stale (Slide 51):** If a recursive resolver cannot refresh an expired cached record, it may still serve the stale cached value to preserve availability, even though the data may have changed.

### 5.3 Negative Caching & Resolution Failure Caching (Slide 47)
Suppose `tu-dresden.de` contains only `www.tu-dresden.de. A 141.76.14.10`:

| Query | Response | Meaning |
| --- | --- | --- |
| `xyz.tu-dresden.de IN A` | **`NXDOMAIN`** (`RFC 2308`) | The **domain name does not exist** at all |
| `www.tu-dresden.de IN AAAA` | **`NODATA`** (`RFC 2308`) | The **domain name exists**, but the requested **record type is absent** |
| `www.tu-dresden.de IN A` *(outage)* | **Resolution failure** (`RFC 9520`) | Lookup failed during an outage; briefly cached to limit retries (existence remains **unknown**) |

Caching negative results improves scalability by stopping recursive resolvers from repeating identical doomed queries to authoritative servers.

### 5.4 Applying the CAP Theorem to DNS (Slide 57)
- **Scenario:** `shop.example.com` changes on the **Primary** from `1.2.3.4` to `5.6.7.8`, while a **network partition** prevents a **Secondary** authoritative server from receiving the update.
- **Trade-off faced by the partitioned Secondary:**
  - **Consistency (`C`):** Refuse to answer queries (return an error) until it can confirm the latest zone data → sacrifices availability.
  - **Availability (`A`):** Keep answering from its local zone copy → sacrifices strong consistency (serves stale IP `1.2.3.4`).
- **`DNS`'s choice (`AP` — eventual consistency):** `DNS` prioritizes **Availability and Partition Tolerance (`AP`)**. During the partition, the Secondary continues returning `1.2.3.4` so clients still get an answer — but only until the zone's **`EXPIRE`** interval elapses (Slide 48), which puts an upper bound on staleness. Resolver caching (`TTL`) and `Serve Stale` reflect this same `AP` preference.

### 5.5 `TTL` Trade-off: Freshness vs. Scalability
| Setting | Effect on Consistency (Freshness) | Effect on Scalability (Server Load) |
| --- | --- | --- |
| **Short `TTL`** *(e.g., `10 seconds`)* | **Higher** — clients see IP changes quickly | **Lower** — frequent cache misses send far more queries to authoritative servers |
| **Long `TTL`** *(e.g., `24 hours`)* | **Lower** — stale records remain cached longer | **Higher** — high cache hit rate reduces upstream load and latency |

> _Watch out:_
> - On **Scale Cube** questions, map **concrete `DNS` mechanisms** (not generic bookshop examples like orders/payments/physical vs. digital products). Note that Slide 54 classifies caching separately under **Further support** rather than inside the X-axis.
> - Whenever asked *"what trade-off does it face?"* (`CAP` or `TTL`), explicitly state **both competing sides** before stating which side wins.
> - Do **not** invert `TTL`: lowering `TTL` from `24 hours` to `10 seconds` favors **consistency (freshness)** at the expense of **scalability**.

---

## 6. Directory Services — X.500 & LDAP (Slides 59–87)

### 6.1 Naming Service vs. Directory Service (Slides 60–61)
| Dimension | Naming Service *(e.g., `DNS`)* | Directory Service *(e.g., `X.500` / `LDAP`)* |
| --- | --- | --- |
| **Core purpose** | Maps logical names (location-independent, given by user) → addresses or object references (location-dependent) | Manages **attributes** of named instances and supports **attribute-based search** |
| **Analogy** | *"White Pages"* (you already know the name) | *"Yellow Pages"* (search by requirements/properties) |
| **Typical use cases** | Hostname → IP resolution, service location | User management, authentication, group membership management, resource discovery *(e.g., Microsoft Active Directory, NetIQ eDirectory)* |

### 6.2 X.500 Information Model (Slides 62–79, 80)
- **`DIB` (Directory Information Base):** All information stored in the directory collectively.
- **`Directory Entry`:** The basic unit of information — a node describing an object (organization, person, group, device).
- **`DIT` (Directory Information Tree):** Hierarchical tree organizing all directory entries.

**Online Shop `DIT` example (Slides 63–79):**
```text
                         [ dc=theonlineshop,dc=com ]
                  ┌───────────────────┼───────────────────┐
           [ ou=people ]    [ ou=service-accounts ]   [ ou=groups ]
                 │                    │              ┌──────┼───────┐
          [ uid=davidm ]       [ cn=readonly ]  [ou=inventory] [cn=admins] [ou=orders]
          [ uid=elenar ]                             │                        │
               ...                             [ cn=footwear-view ]    [ cn=eur-manage ]
                                               [ cn=tops-view ]              ...
                                               [ cn=tops-manage ]
```

- **`RDN` (Relative Distinguished Name):** Uniquely identifies an entry **among its siblings** using one or more `attribute=value` pairs (e.g., `uid=davidm` or `cn=footwear-view`).
- **`DN` (Distinguished Name):** Uniquely identifies an entry **within the entire `DIT`** by combining its `RDN` with its parent's `DN`, leaf-to-root (no spaces after commas):
  - `uid=davidm,ou=people,dc=theonlineshop,dc=com`
  - `cn=footwear-view,ou=inventory,ou=groups,dc=theonlineshop,dc=com`
- **Common abbreviations:** `dc` = domain component, `ou` = organizational unit, `cn` = common name, `uid` = user ID, `sn` = surname, `l` = locality.

**Attributes & Object Classes (Slides 68–70, 80):**
- Every entry has a **set of attributes** (attribute type + one or more values).
- **`Object Classes`** define an entry's schema — which attributes are mandatory (**`MUST`**) and optional (**`MAY`**) — and support **inheritance** (e.g., `top` → `person` → `organizationalPerson` → `inetOrgPerson`).
- **Common object classes:** `top`, `country`, `organization`, `organizationalUnit`, `organizationalRole`, `person`, `organizationalPerson`, `inetOrgPerson`, `residentialPerson`, `groupOfNames`, `groupOfUniqueNames`, `dcObject`, `uidObject`, `simpleSecurityObject`.
- **Group modeling (`groupOfNames`, Slides 74–79):** Group entries under `ou=inventory` and `ou=orders` avoid duplicating user records by storing **full `DN` references** to entries in `ou=people` inside the multi-valued `member` attribute:
  ```text
  dn: cn=footwear-view,ou=inventory,ou=groups,dc=theonlineshop,dc=com
  objectClass: top
  objectClass: groupOfNames
  cn: footwear-view
  description: View footwear inventory
  member: uid=elenar,ou=people,dc=theonlineshop,dc=com
  member: uid=davidm,ou=people,dc=theonlineshop,dc=com
  member: uid=isabellal,ou=people,dc=theonlineshop,dc=com
  ```

### 6.3 X.500 Architecture & LDAP (Slides 81–82)
- **`DUA` (Directory User Agent):** Client (`LDAP client`) sending search requests and receiving results.
- **`DSA` (Directory System Agent):** Directory server holding a partition or replica of the `DIT`.
- **`DAP` (Directory Access Protocol):** Original X.500 client-server protocol.
- **`LDAP` (Lightweight Directory Access Protocol):** Standardized application-layer protocol for accessing X.500-model directory services over **`TCP/IP`** (`DUA ↔ DSA`).
- **`DSP` (Directory System Protocol):** Server-to-server protocol between `DSA`s.

**Distributed Name Interpretation (when the `DIT` is partitioned/replicated across `DSA`s):**
```text
CHAINING (recursive — DSA A forwards the query via DSP):
  DUA ──(1. query)──▶ DSA A ──(2. DSP query)──▶ DSA B
  DUA ◀─(4. result)── DSA A ◀─(3. result)─────── DSA B

REFERRAL (iterative — DSA A returns a pointer to DSA B):
  DUA ──(1. query)──────────────▶ DSA A
  DUA ◀─(2. "ask DSA B")───────── DSA A
  DUA ──(3. query)───────────────────────────▶ DSA B
  DUA ◀─(4. result)─────────────────────────── DSA B
```
*(A third option listed on Slide 81 is **`multicast`**, querying multiple `DSA`s.)*

### 6.4 Worked Example: `ldapsearch` Query (Slide 83)
**Task:** Find all inventory groups of which `davidm` (`David Meyer`) is a member, retrieving only `cn` and `description` (plus `dn`, which is always returned).

| Parameter | Purpose | Value for Slide 83 |
| --- | --- | --- |
| `-x` | Simple authentication | — |
| `-LLL` | Clean LDIF output (no comments/version) | — |
| `-H` | LDAP server URI | `ldap://ds-exercise-06.netd.cs.tu-dresden.de:30389` |
| `-D` | Bind `DN` for authentication | `cn=readonly,ou=service-accounts,dc=theonlineshop,dc=com` |
| `-W` | Prompt for password | `readonly` |
| `-b` | **Search base** (`DN` where search starts) | `ou=inventory,ou=groups,dc=theonlineshop,dc=com` |
| `-s` | **Search scope** (`base`, `one`, or `sub`) | `one` *(direct children; `sub` also works; `base` checks only the container node)* |
| `<filter>` | Matching condition in `(...)` *(prefix Boolean ops like `(&(...)(...))`)* | `(member=uid=davidm,ou=people,dc=theonlineshop,dc=com)` |
| `<attributes>` | Space-separated attributes to return | `cn description` |

- **Result (from Slide 73):** `cn=tops-view`, `cn=tops-manage`, and `cn=footwear-view` — so David Meyer can **view & manage tops** and **view footwear**.

> _Watch out:_
> - Do **not** invert **`chaining`** (`DSA A` forwards the query to `DSA B` via `DSP`) and **`referral`** (`DSA A` tells `DUA` to query `DSA B` directly).
> - In `ldapsearch`: (1) use keywords **`base`**, **`one`**, or **`sub`** (never digits like `1`), (2) wrap filters in **parentheses** `(...)`, (3) avoid spaces after commas in `DNs`, and (4) check which `ou` a referenced `member` `DN` actually lives in (`uid=isabellal,ou=people,...`, **not** `ou=orders` or `ou=inventory`).

### 6.5 Why Use a Directory Service Instead of a Distributed Database? (Slide 87)
Although directory services typically use databases internally for persistent storage, they are preferred for directory workloads because of:
1. **Standardization:** Predefined, extensible information models (`objectClass`) and standardized access protocols (`LDAP`).
2. **Interoperability:** Shared access across heterogeneous applications.
3. **Access patterns:** Optimized for frequent lookups (reads) and comparatively infrequent modifications (writes).
4. **Hierarchical organization:** Structured namespaces supporting delegated administration.
5. **Integrated functionality:** Built-in authentication, attribute-based search, and fine-grained access control.
6. **Separation of concerns:** Independent management of shared directory information and application-specific business data.

---

## 7. Summary Comparison & Exam Recognition Cues (Slide 88)

| Approach | Query Answered | Scope / Scale | Core Strengths | Key Limitations |
| --- | --- | --- | --- | --- |
| **Direct Addressing** *(e.g., `/etc/hosts`)* | Known name → IP | Small / local | Fast, simple, no network traffic or extra service | Static, high update effort, redundancy, consistency issues |
| **Broadcast** *(e.g., `DHCP`)* | Dynamic local discovery | Single `LAN` / subnet | Dynamic, zero client config, no discovery service | Local network only (blocked by routers), flooding overhead |
| **Naming Service** *(e.g., `DNS`)* | Symbolic name → IP / service record | Global Internet | Hierarchical `zones` (`Z`), replication + `anycast` (`X`), role split (`Y`), `TTL`/negative/`Serve Stale` caching, `AP` | No arbitrary attribute-based search; eventual consistency (stale until `TTL`/`EXPIRE`) |
| **Directory Service** *(e.g., `X.500` / `LDAP`)* | Attribute-based search + identity/groups | Enterprise / federated | Rich schemas (`objectClass`), attribute filters, auth & access control, interoperability, read-optimized | Higher complexity than `DNS`; not intended for write-heavy transactional business data |

**Quick Exam Selection Cues:**
- Host just connected to a `LAN`/Wi-Fi and needs an IP + `DNS` resolver → **`Broadcast / DHCP`**.
- Tiny, static test setup with no network overhead allowed → **`Direct Addressing`**.
- Client already knows a symbolic domain name and needs global `name → IP` mapping → **`Naming Service (DNS)`**.
- Client does not know the resource's name, searches by requirements/attributes, or needs user auth and group management → **`Directory Service (X.500 / LDAP)`**.
