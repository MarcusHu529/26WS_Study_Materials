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
|Model|Timing guarantees|
|---|---|
|Synchronous|Message latency has a known upper bound. Nodes execute algorithms at a known speed.|
|Partially synchronous|The system is asynchronous for some finite but unknown periods, synchronous otherwise.|
|Asynchronous|Messages may be delayed arbitrarily; nodes may pause arbitrarily. No timing guarantees.|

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
**Example:** A payment service processes 10,000 transactions, of which 20 are incorrect.$$R=\frac{10,000-20}{10,000}=0.998=99.8\%$$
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
4. Redundancy at one level does not guarantee fault tolerance if another critical component remains a single point of failure.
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