## 1. Necessity of Distributed Systems
| Advantage                        | Meaning                                             | Example                           |
| -------------------------------- | --------------------------------------------------- | --------------------------------- |
| Resource sharing                 | Combine computing power, storage and services       | Multiple servers share storage    |
| Higher performance               | Divide work and process tasks in parallel           | Multiple servers process requests |
| Geographic proximity             | Place services closer to users                      | Servers in Europe and Asia        |
| Availability and fault tolerance | Continue operating despite individual node failures | Another server takes over         |
| Scalability                      | Add nodes to handle increasing workloads            | Add more application servers      |
**Higher performance vs. scalability**
- Higher performance: We want to complete existing work faster.
- Scalability: We want the system to maintain service quality as workload increases.
## 2. Distribution is not free
A distributed system is one in which the failure of a computer you didn't even know existed can render your own computer unusable.

**Eight Fallacies of Distributed Computing**
1. The network is reliable.
2. Latency is zero.
3. Bandwidth is infinite.
4. Transport cost is zero.
5. The network is secure.
6. The network is homogeneous.
7. Topology doesn't change.
8. There is one administrator.
**Characteristics of distributed systems**

| Characteristic                          | Meaning                                                                              |
| --------------------------------------- | ------------------------------------------------------------------------------------ |
| Heterogeneity                           | Different hardware, operating systems, data formats and protocols                    |
| Dynamism                                | Nodes, connections and workloads can change                                          |
| Communication and coordination overhead | Message exchange and synchronization consume time and resources                      |
| Complexity                              | Independent components make design, testing and debugging harder                     |
| Indeterminism                           | Concurrent execution and unpredictable message timing can produce different outcomes |
| Susceptibility to failures              | Nodes and network connections can fail                                               |
| Vulnerability                           | Multiple nodes and communication channels increase the attack surface                |
## 3. Definition of a Distributed System
A distributed system consists of independent components that run on networked computing nodes, which may be geographically dispersed. These components communicate by exchanging messages rather than accessing shared memory and cooperate to achieve a common objective.
###### 1. Independent components
- A distributed system consists of multiple individual components.
- Each component performs its own specific function.
###### 2. Networked computing nodes
- Components execute on computing nodes connected through a network.
- These nodes may be geographically separated.
###### 3. Message exchange instead of shared memory
- In a traditional shared-memory system, components can communicate by reading and writing to the same memory.
- In a distributed system, components exchange messages through a network.
###### 4. Common objective
- The components must cooperate to achieve a common objective.
- Having multiple independent computers alone does not automatically make something a distributed system.
## 4. System Model
###### 3 Major elements of a system model
1. Nodes - Where does computation happen
2. Network - How do nodes communicate?
3. Timing - What timing guarantees exist for their interactions?
##### Nodes
A node executes a specific piece of software.

| Model          | Basic meaning                                        |
| -------------- | ---------------------------------------------------- |
| Crash-stop     | A node crashes and never executes again              |
| Crash-recovery | A node crashes but may restart later                 |
| Byzantine      | A node may behave arbitrarily, including maliciously |
##### Network
###### 1. Network link
A network link is a bidirectional, point-to-point communication connection between two nodes.
- **Point-to-point**: connects two specific nodes.
- **Bidirectional**: messages can travel in both directions.
###### Why can a network link be unreliable?
Sending a message does not automatically guarantee that the receiving node gets it. Errors can be caused by Transmission errors, Human errors and Intended downtime due to maintenance.

| Model              | Message behavior                                                                               |
| ------------------ | ---------------------------------------------------------------------------------------------- |
| Reliable (perfect) | A message is received if and only if it is sent. Messages may be reordered.                    |
| Fair-loss          | Messages may be lost, duplicated, or reordered. Repeated retries eventually deliver a message. |
| Arbitrary          | A malicious adversary may eavesdrop, modify, drop, spoof, or replay messages.                  |
**Key distinction:** These models describe what can happen to messages during communication, not what can happen to the nodes themselves.
##### Timing
| Model                 | Timing guarantees                                                                       |
| --------------------- | --------------------------------------------------------------------------------------- |
| Synchronous           | Message latency has a known upper bound. Nodes execute algorithms at a known speed.     |
| Partially synchronous | The system is asynchronous for some finite but unknown periods, synchronous otherwise.  |
| Asynchronous          | Messages may be delayed arbitrarily; nodes may pause arbitrarily. No timing guarantees. |

## 5. Scalability
##### 1. What is scalability?
A scalable system can handle increasing demand without a significant deterioration in service quality.
- **Demand:** Number of users, orders, requests, or amount of data.
- **Service quality:** How well the systems responds, such as response time and successful request processing.
##### 2. What causes demand to increase?
**Temporal effects**: Seasonal effects, new product releases, etc.
**Business growth:** More customers, more orders, etc.
##### 3. How can we scale a system?
###### Vertical scaling (Scale up)
- Add resources to an existing node.
- **Pros**: Easy to achieve.
- **Limitation**: Hardware capacity of a node is finite.
- Example: Upgrade one server from 16 GB RAM to 64 GB RAM, or use a more powerful CPU.
###### Horizontal scaling (Scale Out)
- Add more computing nodes. 
- **Pros**: Can be extended theoretically without a fixed hardware limit on one node.
- **Limitation**: Requires an extensible software architecture that supports replication, partitioning, and distribution of nodes and data.
- Example: Increase the number of application servers from 1 to 5.
## 6. Availability and Reliability
- **Availability:** Is the system up and able to provide useful services?
- **Reliability:** Does the system correctly deliver services over a given period?
##### 1. Availability
The probability that a system is up and running and able to deliver useful services to users at any given time. $$A = \frac{T-D}{T}$$
- A: availability
- T: total time in the observation period
- D: total downtime during that perio
- $T-D$: time during which the system is available
**Example:** A system is observed for 30 days and experiences 1 hour of downtime.
$T=30\times24=720\text{ hours}$ 
$A=\frac{720-1}{720} =\frac{719}{720} \approx 0.998611$
$A\approx99.8611\%$

Higher availability means less tolerated downtime. **Four nines (99.99%)** as the starting point for high availability
##### 2. Reliability
The probability, over a given period of time, that the system will correctly deliver services as expected by the user.
###### 3 aspects of correctness:
1. **Correctness:** Services behave as specified.
2. **Precision:** Information is delivered at an appropriate level of detail.
3. **Timeliness:** Information is delivered when required.
$$R= \frac{\text{Total operations}-\text{Incorrect operations}} {\text{Total operations}}$$
**Example:** A payment service processes 10,000 transactions, of which 20 are incorrect. $$R=\frac{10,000-20}{10,000}=0.998=99.8\%$$

## 7. Dependability
The dependability of a computer system is a property of the system that reflects its trustworthiness.

| Dimension    | Meaning                                                                |
| ------------ | ---------------------------------------------------------------------- |
| Availability | The system is up and able to provide useful services.                  |
| Reliability  | The system delivers services correctly.                                |
| Safety       | How likely the system is to cause damage to people or its environment. |
| Security     | How likely the system is to resist accidental or deliberate intrusions |
## 8. Fault tolerance
1. Techniques that ensure that faults in a system do not result in system errors or that system errors do not result in system failures.
2. Fault tolerance allows a distributed system to continue providing its services despite failures of individual components.
3. Fault tolerance does not prevent servers from crashing; it prevents individual crashes from causing a system-wide failure.
4. Redundancy at one level does not guarantee fault tolerance if another critical component remains a single point of failure (**SPOF**: A component whose failure causes the entire system to fail).
## 9. CAP theorem
CAP is a trade-off between 3 properties of a distributed system:
1. Consistency
2. Availability
3. Partition tolerance
##### 1. What is a network partition?
A **network partition** occurs when communication between groups of nodes is interrupted for an extended period.
**Example:** 
![[Pasted image 20261126130819.png]]
Suppose a customer orders 4 items from Warehouse A. Warehouse A updates its stock to 1, but it cannot communicate this change to Warehouse B.
This creates a problem: the two nodes may now hold different information.
##### 2. The three CAP properties
- **Functional requirements:** What the system should do; the services and functions it provides.
- **Non-functional requirements:** How the system should operate; constraints on its services and functions.

|Property|Meaning|
|---|---|
|**Consistency (C)**|Nodes provide consistent data.|
|**Availability (A)**|The system continues to provide services.|
|**Partition tolerance (P)**|The system can operate despite network partitions.|
If a system is partitioned, either consistency or availability can be achieved but not both.
**Two possible choices:**
- **Choose availability:** Continue accepting orders, even though nodes cannot synchronize their data. This can result in inconsistent stock information.
- **Choose consistency:** Prevent data changes until synchronization is possible. This harms availability because some operations cannot proceed.
##### 3. Relaxed CAP
When a network partition occurs, nodes cannot communicate and synchronize their data. The system cannot guarantee both:
- **100% Consistency (C):** Every node provides the same, up-to-date data.
- **100% Availability (A):** Every request receives a response, even from nodes isolated by the partition.
The system must decide which property to prioritize during the partition.
**Key principle:** The choice depends on the consequences of inconsistent data versus temporarily unavailable service.
**CAP takeaway:** The right trade-off depends on the application's requirements and the consequences of inconsistent data.
###### Example:
The online shop has distributed warehouses and needs to maintain consistent article availability information.

|Strategy|Displayed information|Order volume|Shipping date|Compensation|
|---|---|---|---|---|
|A|Latest article number|Restrict small orders|Short estimate|None|
|B|Latest article number|No restriction|Conservative estimate|None|
|C|Availability only|No restriction|Short estimate|Compensate late shipping|
## 10. Exercises
### Task 1 - Advantages and challenges
**Question:** Identify two advantages of distributed systems compared with single-node systems, two challenges of distributed systems. Explain each of your choice birefly.
**Answer:**
###### Advantages:
1. **Performance:** Distributed systems can divide tasks among multiple nodes and execute them in parallel, potentially increasing processing capacity.
2. **Scalability:** They support horizontal scaling by adding more nodes to handle increasing workloads.
###### Challenges:
1. **Communication and coordination:** Nodes communicate over a network, which introduces latency and potential communication failures. Coordinating their operations is therefore more difficult than in a single-node system.
2. **Consistency and availability:** According to the CAP theorem, when a network partition occurs, a distributed system cannot guarantee both consistency and availability simultaneously. It must make a trade-off depending on its requirements.
### Task 2. Indeterminism
**Question:** Describe an example of indeterministic behavior for the online shopping system.- What happens? Why is the behavior unpredictable? Why might two executions produce different outcomes?
**Answer:** Two customers attempt to purchase the last available product at approximately the same time. Due to concurrent operations and unpredictable message delivery or processing order, the system cannot determine in advance which request will be processed first. Depending on the execution order, different outcomes may occur, such as one customer successfully purchasing the product or both customers purchasing it if the system does not handle concurrency correctly.
- **Indeterminism:** The outcome depends on unpredictable execution order or timing.
- **Concurrency problem:** Multiple operations execute during overlapping periods and may interfere with one another.
- **Inconsistency:** Different nodes or clients may observe conflicting data.
### Task 3. Definition of a distributed system
**Question:** Based on your understanding of how distributed systems are structured, formulate a definition of a distributed system.
**Answer:** A **distributed system** is a system consisting of multiple independent components running on different networked computing nodes. These components communicate and coordinate with each other by exchanging messages over a network to achieve a common objective.
### Task 4. Identify the missing aspect
**Question:** The definition characterizes a distributed system by the following criteria:
- It comprises multiple individual components.
- These components can run on spatially separated nodes.
- The components communicate by exchanging messages instead of using shared memory.
Which aspect of the definition is missing?
**Answer:** The missing aspect is that **all independent components must work together towards a common objective**. Without this requirement, a collection of independent networked components exchanging messages would not necessarily constitute one distributed system.
### Task 5. is it a distributed system?
**Question:** A multiprocessor system that runs a set of separate components for order handling that exchange data via the memory of the computer system.
Is this system a distributed system according to the definition given in the lecture?
**Answer:** This is **not a distributed system**. Although the system contains multiple independent components, they run on the same computer and communicate through shared memory rather than exchanging messages over a network between separate computing nodes.
### Task 6. Define a system model
**Question:** Consider the following online shopping system:
- Several components run on multiple spatially distributed, networked nodes.
- No timing guarantees can be provided for communication because the components communicate over the Internet. **Asynchronous**
- Messages may be lost, duplicated, or reordered. **Fair-loss**
- If a node crashes, recovery is performed automatically, and the failed node is restarted after some time. **Crash-recovery**
- All system components run within a protected infrastructure that prevents malicious activity.
Define a system model for this system.
Identify:
1. Node model.
2. Network model.
3. Timing model.
**Answer:** 
- **Node model:** Crash-recovery, because nodes can restart after crashing.
- **Network model:** Fair-loss, because messages may be lost, duplicated, or reordered.
- **Timing model:** Asynchronous, because there are no timing guarantees.
### Task 7. Functional and non-functional requirements
**Question:** Brainstorm requirements for an online shopping system.
1. Write down a list of requirements.
2. Group them into functional and non-functional requirements.
3. Select two requirements from each group for sharing.
For your written solution, provide at least four requirements in each category.
**Answer:** 

| Requirements                                             | Classification                    |
| -------------------------------------------------------- | --------------------------------- |
| Customer can browse website                              | Functional                        |
| Customer can add products to cart                        | Functional                        |
| Customer can purchase products in the cart               | Functional                        |
| Customer can track deliveries                            | Functional                        |
| System accepts orders                                    | Functional                        |
| System handles increasing demand                         | Non-Functional (**Scalability**)  |
| System responses quickly                                 | Non-Functional (**Performance**)  |
| System protect customer data against unauthorized access | Non-Functional (**Security**)     |
| System remain accessible when customers need it          | Non-Functional (**Availability**) |
**Functional requirements** describe the specific services and operations a system must provide.
**Non-functional requirements** describe quality attributes and constraints that determine how well the system operates.
### Task 8. Define scalability
**Question:** Reflect on what you know about scalability and write your own definition of scalability in five sentences maximum.
Your definition should explain what happens when demand on a system increases.
**Answer:** Scalability is the ability of a system to handle increasing workload while maintaining its performance and quality of service. A distributed system can achieve this by adding resources, such as additional computing nodes (horizontal scaling).
### Task 9. Complete the availability table
**Question:** 

| Availability | owntime per year | Downtime per 30 days | Downtime per 24 hours |
| ------------ | ---------------- | -------------------- | --------------------- |
| 99.9%        | 8.76             | 0.72                 | 0.024                 |
| 99.99%       | 0.876            | 0.072                | 0.0024                |
| 99.999%      | 0.0876           | 0.0072               | 0.00024               |
### Task 10. Calculate tolerable downtime
Calculate the maximum downtime that can be tolerated to achieve each availability target.
**Q1.** What is the maximum downtime of a system that can be tolerated to achieve 99.99% availability within 365 days?
**Q2.** What is the maximum downtime of a system that can be tolerated to achieve 99.999% availability within 30 days?
**Q3.** What is the maximum downtime of a system that can be tolerated to achieve 99.9% availability within 24 hours?
For each question:
1. Identify the total observation time T.
2. Convert availability into a decimal.
3. Rearrange the availability formula.
4. Calculate downtime D.
5. Express the result in an appropriate time unit.
**Answer:** 
Q1. 0.876 hours
Q2. 0.0072 hours
Q3. 0.024 hours
### Task 11. Network patition and business continuity
**Question:** What if the network breaks and not all nodes can communicate with all others? Can I still run my business?
Explain:
1. What happens when a network partition occurs?
2. Why might different warehouses have inconsistent inventory information?
3. What decisions must the system make regarding consistency and availability?
**Answer:** 
When a network partition occurs, some nodes cannot communicate with each other and may hold inconsistent data.
According to the CAP theorem, during a network partition, a distributed system must choose between consistency and availability.
- **Prioritizing availability:** The system continues accepting requests, even if some nodes return outdated data. This may result in conflicting inventory information or overselling.
- **Prioritizing consistency:** The system rejects or delays certain requests until consistency can be guaranteed. This prevents conflicting operations but reduces availability.
The choice depends on business requirements. For example, a ticket-booking system should prioritize consistency to prevent selling the same seat twice.
### Task 12. Relaxed CAP strategies
**Question:** The lecture presents three strategies for an online shop with distributed warehouses.
Explain:

| Strategy | Displayed information | Order volume | Shipping date         | Compensation               |
| -------- | --------------------- | ------------ | --------------------- | -------------------------- |
| A        | Latest article number | Restricted   | Short estimate        | None                       |
| B        | Latest article number | Unrestricted | Conservative estimate | None                       |
| C        | Availability only     | Unrestricted | Short estimate        | Late shipping compensation |
Answer:
1. What is the main difference between strategies A, B and C?
2. Which strategy places the strongest restrictions on ordering?
3. Which strategy accepts more business risk?
4. Which strategy would you recommend for an online shop? Justify your decision.
**Answer:** 
- **Strategy A:** Prioritizes inventory consistency by restricting order volume. This reduces the risk of overselling but limits business activity.
- **Strategy B:** Maintains accurate article-number information while accepting unrestricted orders. Conservative shipping estimates provide a buffer against possible shortages, but overselling remains possible.
- **Strategy C:** Shows only product availability and accepts unrestricted orders. It uses short estimated shipping dates and compensates customers if deliveries are late.
Strategy B represents a compromise between restricting business activity and accepting fulfilment risks.