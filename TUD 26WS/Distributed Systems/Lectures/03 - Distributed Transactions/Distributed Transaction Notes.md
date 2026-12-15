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
    - Each Participant executes the decision (`Commit` or `Rollback`), releases its resources, and replies with `Ack`.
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