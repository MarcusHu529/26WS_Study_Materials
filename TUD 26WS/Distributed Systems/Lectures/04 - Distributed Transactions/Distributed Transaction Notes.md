## 0. Questions
1. Isolation gap
## 1. Why Scaling Data Breaks ACID
### 1. Motivation & Concrete Example
Consider an online shop where the business requirement is:
- Customers must see *accurate, up-to-date* item *availability* and receive orders by their *promised delivery dates*
When a client calls `placeOrder(cart)`, two logical operations must happen together:
1. The Order Component calls `create Order(...)` to record the order.
2. The Inventory Conponent calls `reserveStock(...)` to decrement/reserver the item in stock.
### 2. Single-Database Case: y-Axis Scaling
In a y-axis scaled architecture, application logic is partitioned into separate components (`Order Component` and `Inventory Component`), but both write to a *single shared databased* holding both Order and Inventory data.

Because both opeartions execute within a single *database transaction*, the databse management system (DBMS) automatically enforces ACID:
- **Atomicity:** Execution of a set of statements either succeeds completely or leaves no impacts (all-or-nothing).
- **Consistency:** Transformation from one consistent state to another.
- **Isolation:** No interference of concurrently executed transactions, i.e., intermediary results of one transaction are not visible to other transactions.
- **Durability:** once committed, effects of completed transactions are recorded to survive even system failure (persistent storage)
### 3. The Problem: z-Axis Scaling/Microservices
When we scale further along the z-axis (typical of *Microservices*, where each service owns its own database), `Order Data` and `Inventory Data` are split into *separate databases*.

Now `createOrder(...)` runs in a local transaction on the Oder DB, and `reserveStock(...)` runs in a separate local transaction on the Inventory DB. Each database still guarantees ACID locally, but there is no single DBMS coordinating both - so *guaranteed atomicity of the combined operation is lost*.
(Additional intuition: From the perspective of the Order DB, commutting the order is completely valid; it has no awareness of whether the Inventory DB later crashes, rejects the stock reservation, or is unreachable over the network.)
## 2. Achieving Atomicity - Two-Phase Commit (2PC)
To restore global atomicity across multiple independent databases, we cannot let each database ddecide to commit on its own. We need an explicit coordination protocal.
### 1. Core Idea & Roles
The *Two-Phase Commit Protocal (2PC)* coordinates the databases involed in a distributed transaction to guarantee an tomic outcome: either **all** participants commit, or **all** abort (rollback). It defines two roles:
- Participant (typically the database systems):
	- Executes the local operations of the transaction.
	- Maintains a **persistent transaction log** on stable storage.
- Coordinator (a client or an interconnceted server):
	- The Coordinator collects all votes. If **every** Participant replied `Ready`, it sends `Commit` to all Participants; if **any** Participant replied `Abort` (or fails to reply), it sends `Rollback` to all Participants.
	- Each Participant executes the decision (`Commit` or `Rollback`), releases its resources, and replies with `Ack`.
### 2. The Two Phases
Once the application finishes executing all operations(e.g., `createOrder` and `reserveStock`) and requests a commit, 2PC runs in two phases:
- **Phase 1: Voting**
	- The Coordinator sends a `Prepare` message to every Participant.
    - Each Participant checks whether it can safely commit locally and replies with either `Ready` or `Abort`.
- **Phase 2: Commit**
    - The Coordinator collects all votes. If **every** Participant replied `Ready`, it sends `Commit` to all Participants; if **any** Participant replied `Abort` (or fails to reply), it sends `Rollback` to all Participants.
    - Each Participant executes the decision (`Commit` or `Rollback`), releases its resources, and replies with `Ack` (Acknowledgment).
(Additional Explanation: Notice the asymmetry in authority. Before replying `Ready`, a participant can still unilaterally abort. The moment it replies `Ready`, it promises the coordinator: "I can definitely commit this if you tell me to—even if I crash and restart." From that moment on, the participant surrenders its right to decide on its own.)
### 3. Error Handling Under Crash-Recovery
Assuming a **crash-recovery** node model (nodes crash, lose RAM, and later restart), the lecture highlights two key failure scenarios:
- **Coordinator Crash (during Phase 1/2):**
    - If the Coordinator crashes after sending `Prepare`, the Participants do not receive `Commit` or `Rollback`.
    - This creates a **period of uncertainty**: until the decision arrives, Participants **cannot release locks or other transaction resources** (logs, data copies, state).
    - Once the Coordinator recovers, it resumes by resending `Prepare` (or re-driving the protocol from its log).
- **Participant Crash (after voting `Ready`):**
    - Suppose Participant 2 replies `Ready`, then crashes and misses the `Commit`/`Rollback` message (and therefore never sends `Ack`).
    - After restarting, Participant 2 reads its persistent log, sees the unresolved transaction, and **asks the Coordinator or another Participant** for the final outcome so it can finish committing or rolling back.
_(Additional Explanation: This "period of uncertainty" is why 2PC is called a **blocking protocol**—a single coordinator outage can hold locks across all participating databases until the coordinator recovers.)_
## 3. Implementing 2PC in Practice - Transaction Monitors & the DTP Model
Now that we have 2PC protocal conceptually, how is it actually built into real software systems?
### 1. Transaction Monitor
A **Transaction Monitor (TM)** is middleware that supports distributed transactions across heterogeneous systems:
- Provides driver software to connect different databases (**Resource Managers**).
- Implements the **2PC protocol** (acting as the Coordinator) and provides administration tools.
- Real-world implementations include systems from IBM, Oracle, SAP, and Microsoft.
- Supported operations include local transactions, remote object calls, parallelizing remote transactions via threads, calling other Transaction Monitors, and nested transactions.
### 2. The Distributed Transaction Processing (DTP) Model 
Standardized by **The Open Group**, the **DTP Model** defines a reference software architecture—components and standard interfaces—so applications, transaction monitors, and different database vendors can interoperate:
- **Components:**
    - **AP (Application Programme):** Your application logic (e.g., the Order/Checkout service) that executes business operations and defines transaction boundaries.
    - **RM (Resource Manager):** A managed resource such as a database system (e.g., Order DB, Inventory DB) acting as a 2PC Participant.
    - **TM (Transaction Monitor / Manager):** Coordinates the distributed transaction across RMs using 2PC.
    - **CRM (Communication Resource Manager) & OSI TP:** Handles communication when transactions span multiple TMs across different nodes.
- **Key Interfaces:**
    - **Resource-specific (e.g., SQL):** Between **AP** and **RM** for normal data reads/writes.
    - **TX interface:** Between **AP** and **TM** for transaction demarcation:
        - `tx_open`, `tx_close`: connect to / disconnect from the Transaction Manager.
        - `tx_begin`, `tx_commit`, `tx_rollback`: start, commit, or abort a transaction.
    - **XA interface:** Between **TM** and **RM** for coordinating transaction branches and running 2PC:
        - `xa_open`, `xa_close`: initialize before any other call; terminate after all other calls.
        - `xa_start`, `xa_end`: associate subsequent resource calls (e.g., SQL queries) with a transaction branch, and disassociate them when work on that branch finishes.
        - `xa_prepare`, `xa_commit`, `xa_rollback`: the classic Two-Phase Commit calls.
        - `ax_reg`, `ax_unreg`: dynamically register/unregister an RM with a TM.
_(Additional explanation: Notice the clean separation of concerns. Your application (`AP`) never implements 2PC itself—it only talks to the `TM` via `TX` to say "begin" and "commit", and talks to the databases (`RM`) via SQL. Behind the scenes, the `TM` translates `tx_commit` into `xa_prepare` and `xa_commit`/`xa_rollback` across every involved `RM`.)_
## Concept 4: Achieving Isolation — Pessimistic Concurrency Control & 2PL
2PC solves **Atomicity**, not **Isolation**. To prevent concurrent transactions from interfering with each other, systems use **Concurrency Control Mechanisms**, which split into two paradigms:
- **Pessimistic Approach:** Assumes conflicts are **frequent** and undoing transactions is **expensive** → prevent conflicts upfront using **locks**.
- **Optimistic Approach:** Assumes conflicts are **rare** and undoing/retrying is **cheaper** than locking and deadlock analysis → execute without locks, then validate before committing.
### 1. Distributed Locking
Under locking, a transaction reserves data exclusively so other transactions must wait until the lock is released. This introduces two classic issues: **deadlocks** (two transactions each waiting for a lock held by the other) and **limited concurrency**.

To extend locking to distributed systems, there are two architectural options:
- **Central lock manager:** Simple, but becomes a **bottleneck** and a **single point of failure**.
- **Distributed lock management:** Each local database handles setting and releasing locks on its own local data.
### 2. Two-Phase Locking (2PL) Variants
2PL divides every transaction's lock lifecycle into two strict phases: **Phase 1 (Setting locks)** and **Phase 2 (Releasing locks)**—once a transaction releases its first lock, it may never acquire another. The lecture contrasts three variants:

|**Variant**|**Phase 1: When locks are acquired**|**Phase 2: When locks are released**|**Deadlocks?**|**Cascading Rollbacks?**|
|---|---|---|---|---|
|**Conservative 2PL**|**All** locks acquired upfront _before_ any operation (requires predeclared read- and write-set)|Only at the end of the transaction (`2PC - Phase 2 - Commit`)|**Avoided**|**Avoided**|
|**Simple 2PL**|On demand, right before each data access (`createOrder`, `reserveStock`)|As soon as access to that item finishes (and no more locks will be acquired) → _higher concurrency_|**Possible** (needs detection)|**Possible**|
|**Strict 2PL**|On demand, right before each data access|Only at the end of the transaction (`2PC - Phase 2 - Commit`)|**Possible** (needs detection)|**Avoided**|

(Note on Slide 28: The diagram for **Strict 2PL** correctly shows locks being released only at `2PC - Phase 2 - Commit`, and Slide 29 confirms this. The bullet text on Slide 28 is a copy-paste from Simple 2PL—trust the diagram and Slide 29.)

For **Simple** and **Strict 2PL**, deadlocks must be handled using detection/resolution strategies such as **timeouts** or **cycle detection in waits-for graphs**.
### 3. Crucial Limitation in Distributed Setups
Even with **Strict** or **Conservative 2PL** combined with **2PC**, complete global isolation across multiple databases still **cannot be guaranteed**, because the local `Commit` operations at different databases do not occur at the exact same instant.
## Concept 5: Optimistic Concurrency Control & Distributed Databases
### 1. Optimistic Approach
Instead of blocking transactions with locks upfront, the **Optimistic Approach** assumes conflicts are rare and that undoing/retrying an aborted transaction is cheaper than locking and deadlock detection. Every transaction moves through three sequential phases:
- **Work Phase:** The transaction executes without acquiring locks, tracking its *Read-Set* (the data objects it reads/accesses) and its *Write-Set* (the changes it intends to make to those objects).
- **Validation Phase:** Before committing, the system checks whether the *Read-Set* has become inconsistent—that is, whether any object in the Read-Set was modified by another transaction since it was read during the Work Phase. If so, the transaction is **cancelled** and its uncommitted changes are revoked.
- **Securing Phase:** If validation succeeds, the Write-Set is committed to the database. In a distributed setup, this commit is coordinated across databases using the Two-Phase Commit (2PC) protocol.
_(Additional intuition: Notice that Optimistic CC avoids deadlocks entirely during the Work Phase because no locks are held. Its cost shifts from "waiting up front" to "wasted work if validation fails.")_
### 2. Distributed Databases as an Alternative
Rather than stitching together independent microservice databases with a Transaction Monitor, large-scale **distributed databases** (such as **Google Spanner**) present multiple partitioned data stores (e.g., Order Data and Inventory Data) as a **single logical database**.
- They handle **atomicity and isolation transparently** from the application's perspective.
- **Trade-off:** They are expensive in terms of data center infrastructure and specialized hardware such as **atomic clocks** for precise distributed timing.
(Additional intuition: Remember the isolation gap from Slide 29—multiple independent databases cannot commit at the exact same instant. Systems like Spanner use tightly synchronized physical clocks, like TrueTime, to establish a consistent global commit order across geographically distributed nodes.)
## Concept 6: Limitations of Distributed Transactions & the SAGA Pattern
We have seen how 2PC + 2PL/OCC work, as well as their cost in large-scale setups. Now we hit their fundamental wall: *Long-Lived Transactions (LLTs)*.
### 1. Long-Lived Transactions (LLTs)
An *LLT* is a business process (like full order fulfillment: checking availability, updating warehouse tables, calculating prices/discounts, validating payment, and dispatching) that:
- Runs for a *long period of time* (hours to days).
- Accesses *many database objects*.
- Involves *lengthy computation* or *pauses for user input*.

Running an LLT as a single traditional ACID distributed transaction breaks down because:
- **Severe blocking:** Locks must be held until the entire LLT completes, blocking or delaying other transactions for hours or days.
- **Expensive aborts:** If a late step fails, all previously completed work inside the transaction is lost.
- **Lack of parallelism**.
### 2. The SAGA Pattern (Garcia-Molina & Salem, 1987)
A *SAGA* solves the LLT problem by breaking one long-lived transaction into a sequence of *independent, shorter sub-transactions* $T_1, T_2, \dots, T_n$:
- Each $T_i$ is executed and committed immediately as a standard **local ACID transaction** on a single database (releasing local locks right away).
- Because $T_1, \dots, T_n$ are logically related, partial execution is undesirable. Every $T_i$ is paired with a *compensating transaction* $C_i$ that semantically undoes the effect of the already-committed $T_i$.
- **Formal SAGA Guarantee:** Either the full forward sequence$$T_1, T_2, \dots, T_n$$is executed, **or** the partial-plus-compensated sequence$$T_1, T_2, \dots, T_j, C_j, \dots, C_2, C_1 \quad \text{for some } 0 \le j < n$$is executed.
- **Trade-off (Relaxed ACID):** A SAGA has only two hierarchy levels (the top-level SAGA and its simple transactions) and **does not provide full atomicity or isolation at the outer level**—other concurrent SAGAs can observe the committed partial results of an in-progress SAGA.
### 3. Architecture & Compensating Transactions
A **Saga Execution Coordinator (SEC)** drives the workflow using commands (`begin-saga`, `end-saga`, `begin-transaction`, `end-transaction`, `abort-transaction`, `abort-saga`) and records every step in a persistent **Saga-Log**.

For our online shop example:
- $T_1$: Create order $\longrightarrow$ $C_1$: Delete order from order list
- $T_2$: Reserve items from inventory $\longrightarrow$ $C_2$: Release reservation so other orders aren't blocked
- $T_3$: Perform payment $\longrightarrow$ $C_3$: Refund payment using the same payment type
- $T_4$: Send order confirmation to customer $\longrightarrow$ $C_4$: Send a second notification informing the customer of the problem
Notice the key caveat: **Compensation is not identical to a database rollback**. You cannot "unsend" an email or erase a side effect that another service already observed—you can only apply a new forward action that semantically counteracts it.
### 4. Error Handling: Backward vs. Forward Recovery
- **Backward Recovery:** After an `abort-saga`, the SEC reads the Saga-Log and executes the compensating transactions in **reverse order** ($C_j, \dots, C_1$) to return the system to its starting state, then logs `end-saga`.
- **Forward Recovery:** Uses **save-points** recorded in the Saga-Log. Instead of aborting the whole SAGA, the SEC compensates only back to the last save-point and **retries** forward until the SAGA finishes (e.g., if a failure happens after $T_5$ with a save-point after $T_3$, the execution trace is $T_1, T_2, \dots, T_3, T_4, T_5, C_5, C_4, T_4, T_5, T_6$). This is not applicable to all use cases.