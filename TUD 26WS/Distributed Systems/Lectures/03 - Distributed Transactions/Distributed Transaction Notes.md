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