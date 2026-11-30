## 1. Role of software architecture
### 1. What is software architecture?
An architectural model identifies the system's main structural components and their interrelationships.
These structural decisions form the **software architecture**.
1. **Early establishment:** System architecture is established at an early stage of development.
2. **Critical link:** Architecture connects requirements engineering with software design.
3. **Non-functional requirements:** Their fulfillment heavily depends on system architecture.
4. **Cost of change:** Incremental architectural development is usually not successful because refactoring an established system architecture can be expensive.
##### Example:
Imagine building an online shop. You have several functions:
-  Product catalogue
-  Order management
- Payment processing
- Inventory management
- Customer management
Implementing these functions is not enough. You must also decide:
- Which components should exist?
- What responsibility does each component have?
- How do the components communicate?
- How should they be organized into a complete system?
### 2. Importance of architecture for non-functional
Architecture is closely related to non-functional requirements such as performance, scalability, security, and maintainability.
##### Example:
Suppose there are two online shops with exactly the same functionality, both allow users to browse products, place orders, and pay.
However:
- System A can handle 100 concurrent users.
- System B can handle 100,000 concurrent users.
They offer similar functions, but their architectures may be very different.
### 3. Programming in the large vs. small
##### Programming in the small — handling the trees
Implementing individual modules using a typical programming language.
**Example:** Writing the code that calculates the payment amount.
##### Programming in the large — handling the forest
Connecting individual modules into an integrated system using a module interconnection approach.
**Example:** Deciding how payment processing interacts with order management and inventory.
##### The key distinction:
- Programming in the small focuses on **how an individual component works**.
- Programming in the large focuses on **how components work together**.
A system can contain individually correct components and still have a poorly designed architecture.
### 4. Architectural design decisions
- Architectural design is a **creative process** involving structural decisions.
- Architecture uses **decomposition**: breaking a system into components and sub-components at multiple levels of hierarchy.
- Architectural design is usually based on an **architectural pattern**.
Architectural decisions depend on the system's type and specific requirements.

**Architectural patterns** capture the essence of an architecture that has been used successfully in different software systems. They are reusable design knowledge, not a mandatory one-size-fits-all solution.
##### Trade-offs between competing non-functional requirements:
| Trade-off                       | Meaning                                                                                                                                                                             |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Performance vs. security        | Additional security checks may introduce processing overhead.                                                                                                                       |
| Performance vs. maintainability | Large, coarse-grained components may improve performance but can be harder to maintain; small, fine-grained components may improve modularity but introduce communication overhead. |
The goal is not necessarily to maximize every property. It is to find an appropriate balance for the system.

## 2. Coupling - Degree of Dependence
### 1. What is coupling?
- Coupling is the degree of interconnectedness or dependency between different components, modules, or classes within a system.
- In other words, coupling measures how much one component depends on another component.
   ![[Pasted image 20261128160033.png|460]]
- **High coupling:** Strong connections and dependencies between components.
- **Low coupling (loose coupling):** Weak connections; components can function more independently.
- Two modules are totally independent if each can function completely without the presence of the other.
Coupling is important because it affects:
- Maintainability
- Reusability
- Scalability
- Overall flexibility
### 2. Dimensions of Coupling
1. **Complexity of interface**
- Number of interfaces: how many interfaces are exposed?
- Number of operations per interface: how many operations does each interface provide?
- Number of parameters: how many parameters are passed to an operation?
1. **Type of information flow**
- Data flow: Module A passes information to Module B through the parameters.
- Control flow: Module A determines when Module B performs certain operations.
- Both data and control flow.
1. **Binding time of connection**
- Code time: The connection is determined in the source code.
- Compilation time: The connection is determined during compilation.
- Run-time: The connection is established while the system is executing.
## 3. Cohesion: Functional Relatedness
The degree to which elements within a module or component are related and work together to perform a specific function or set of related functions.
- **Coupling:** How strongly are different modules connected?
- **Cohesion:** How closely are the elements inside one module related?
High cohesion is desirable because a module with a clear, focused responsibility is easier to understand, use, and maintain.
### 1. Coupling vs. cohesion — remember this distinction
|Concept|What it examines|Desired design|
|---|---|---|
|Coupling|Relationships between modules|Low|
|Cohesion|Relationships within a module|High|
### 2. Seven levels of cohesion
ordered from **weakest to strongest**:
1. Coincidental
2. Logical
3. Temporal
4. Procedural
5. Communicational
6. Sequential
7. Functional
##### Coincidental cohesion
Elements are grouped together despite having little or no meaningful relationship.
**Example:** A utility module contains unrelated functions:
- Calculate tax.
- Resize an image.
- Send an email.
##### Logical cohesion
Elements are grouped because they belong to the same general category or are logically similar, even though they perform different tasks.
**For example**, a `DocumentOperations` module contains:
- Create a document.
- Delete a document.
- Print a document.
- Export a document.
##### Temporal cohesion
Elements are grouped because they are executed or used at the same time.
**Example:** Initialization module
- Load configuration.
- Connect to the database.
- Initialize logging.
- Load user settings.
##### Procedural cohesion
Elements are grouped because they must follow a particular sequence of execution as steps in a procedure or algorithm.
**Example:** A module performs:
1. Read customer information.
2. Check whether the customer exists.
3. Display the customer information.
##### Communicational cohesion
Elements are grouped because they operate on the **same input data or share intermediate results**.
**Example:** A customer module contains:
- Update customer address.
- Calculate customer discount.
- Generate customer report.
##### Sequential cohesion
Elements are grouped because the **output of one element becomes the input of the next element**.
**Example:**
1. Read raw customer data.
2. Validate and clean the data.
3. Calculate customer statistics using the cleaned data.
##### Functional cohesion
Elements are grouped because they all contribute to **one single, well-defined task or function**.
Example: A `CalculateTax` module contains:
- Determine the applicable tax rate.
- Calculate the taxable amount.
- Calculate the final tax.
All operations contribute directly to calculating tax.
## 4. Coupling and Cohesion in Architectural Design
##### Common design principle for distributed systems:
- **Loose coupling:** Minimize dependencies between different components.
- **High cohesion:** Keep closely related responsibilities within the same component.
This connects to the principle of **Separation of Concerns**:
- Each element should do one thing and one thing only.
- Each element should be understandable without needing to understand other elements.
- Changes should be localized to a small number of elements.
## 5. Client/Server Architecture
### 1. Client and server roles
- **Component level:** What role does a software component play when using a service?
- **Node level:** What is the main purpose of the physical or virtual machine?
##### Client component
- Requests or invokes an operation/service
##### Server component
- Implements an operation/service and provides a result
The interaction follows this pattern:
1. The client sends a request.
2. Data and control information are transferred to the server.
3. The server performs the requested operation.
4. The server returns a result through a response.
### 2. Component roles vs. node roles
|Level|Client|Server|
|---|---|---|
|Component|Requests a service|Provides a service|
|Node|Mainly interacts with users|Mainly performs processing|
**Examples**
- **Client nodes:** Laptop, desktop PC, smartphone.
- **Server nodes:** Server machines and virtual machines in a datacenter.
**Important:** A component can act as both a client and a server. It can request a service from one component while providing a service to another.
### 3. Apply the distinction
Client and server are **roles determined by service interaction**, not permanent properties of a component.
1. A component can be a client in one interaction and a server in another.
2. A server component does not need to interact directly with a human user. It only needs to provide a service to another component.
## 6. Layered Software Architecture
System functionality is logically organized into separate layers with well-defined interfaces.
Each layer:
- Uses the facilities and services offered by the layer immediately beneath it.
- Provides facilities and services to the layer above it.
**Why is this useful?**
Layers separate responsibilities. As long as interfaces remain unchanged, one layer can be modified or managed independently without requiring changes to every other layer.
- Internal implementation changes: should not affect other layers.
- Interface changes: affect the adjacent layer.
### 1. How to distribute layers?
##### Vertical distribution
Different layers are distributed across multiple machines.
**Example:**
- Machine 1: Presentation layer
- Machine 2: Business logic layer
- Machine 3: Database layer
##### Horizontal distribution
A single layer is distributed across multiple machines.
**Example:**
- Machine 1: Database server A
- Machine 2: Database server B
- Both machines belong to the database layer
##### Compare vertical and horizontal distribution

|Vertical|Horizontal|
|---|---|
|Different layers across machines|Same layer across machines|
|Presentation, business logic, database on separate machines|Three business logic servers|
### 2. Layers vs. Tiers
**Tier:** Physical distribution of software parts across computing nodes.
A system can have three logical layers but run entirely on one physical machine. It is still a three-layer architecture, but not necessarily a three-tier architecture.
- Layers = logical structure.
- Tiers = physical distribution.
### 3. Thin vs. thick clients
- A thin client performs little or no processing locally; most processing takes place on the server. 
- A thick client performs more processing locally and depends less frequently on the server.
### 4. Multi-tier distribution
- Separating layers through well-defined interfaces allows each tier to be configured, managed, and changed independently.
- Distributing layers across multiple tiers allows each tier to be configured, managed, and changed independently, provided that the interfaces between layers remain unchanged.
### 5. Middleware
A software layer comprising a collection of reusable functionality, situated between the operating system and the application with special support for distributed computing systems. It supports distributed computing and reduces redundancy by allowing multiple applications to reuse common functionality.
## 7. Component-Based Software Development
A unit of composition with contractually specified interfaces and explicit context dependency only. A component can be deployed independently and is subject to composition by third parties.
1. A component can be **deployed independently**, meaning its implementation can be installed and deployed as a separate unit on a component platform.
2. **Contractually specified interfaces** define the services a component provides and requires, establishing an agreement between interface providers and users. If two components implement the same interface specification, they can be used interchangeably. The component using the interface does not depend on the specific implementation.
3. **Explicit context dependency** means that all dependencies of a component are clearly specified. Hidden dependencies on internal superclasses or special libraries reduce reusability and make independent deployment difficult.
4. **Composition by third parties**: This means that components should be designed so that other developers or organizations can combine them with other components to build applications, reducing development effort, costs, and duplication.
### 1. Four Views on a Component
1. Component Specification
	- what the component offers and requires, independently of its implementation.
2. Component Implementation
	- Contains the actual implementation that fulfils the specification.
3. Installed Component (Deployment)
	- The implementation installed on a component platform, with configuration information separate from the code.
4. Component Object (Instance)
	- A runtime representation of a component instance, with its own identity.
### 2. Component-Based Software Design
**Requirements → Specification → Implementation → Installation → Instantiation**
- Installation: makes the component available on the platform.
- Instantiation: creates a runtime instance of the installed component.
### 3. UML Component Specification
UML (Unified Modeling Language) describes component architectures.
**Hierarchical modelling**: a larger component can be composed of smaller components.
**Advantages:**
Decomposing a large component into smaller subcomponents improves modularity, separation of concerns, maintainability, and reusability. Each subcomponent can be developed and modified more independently.
### 4. Ports and Interfaces
- **Ports** connect interfaces of internal components to elements at the next higher level in the component hierarchy.
- A port exposes an internal subcomponent's interface at the enclosing component level, allowing external components to access its functionality without needing to know the internal structure.
### 5. EJB Component Model
##### 1. Stateless Session Bean
- Does not store information about a client's session state.
- Can be deleted and recreated later.
- Provides functionality that depends on the current request rather than previously stored session information.
**Example**
A user sends a request: `searchProduct("Laptop")`
The component searches for laptops and returns the results. It does not need to remember what the user searched for previously.
##### 2. Stateful Session Bean
A Stateful Session Bean maintains information about the current client session across multiple requests. It is suitable for applications such as shopping baskets, where the component must remember previous interactions.
**Example**
You add a laptop and a mouse to the shopping basket, the basket must remember that both items are inside.
##### 3. Message-Driven Bean
- Stateless.
- Based on asynchronous communication through messaging.
	- **Synchronous:** The sender waits for the response before continuing.
	- **Asynchronous:** The sender continues working while the receiver processes the message.
- Suitable for business processes such as purchase order processing.
##### Entities (JPA)
- An Entity represents the mapping of objects to relational database storage.
- An Entity maps a Java object to relational database storage. For example, a `Product` Entity maps to a `Product` table, where each row stores one product instance. This allows product information to be stored persistently in the database.
### 6. Deployment Descriptor and Assembly Descriptor
- **Deployment descriptor:** specifies bean types, interfaces, and class implementations.
- **Assembly descriptor:** specifies composition, transaction management, state management, and security properties.
### 7. Application Server Architecture
An application server provides infrastructure for the middle tier.
**Pros**
An application server provides reusable infrastructure services, such as transaction management, security, and naming services. This avoids redundant implementations across applications, reduces development effort and costs, and simplifies application development.
### 8. Advantages and Drawbacks of Component-Based Development

| Advantages                                                                              | Drawbacks                                                                      |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Separation of code and configuration                                                    | Single unit of deployment due to close coupling of application logic and data. |
| Simplified programming interfaces for using of system services                          | Mainly use of homogeneous component model and platform                         |
| Specific tools for component-based software development                                 | Often bound to one programming language                                        |
| Component model and platform: Enterprise JavaBeans, OSGi and Microsoft .NET- Components | Close coupling of components within intranets of companies                     |
|                                                                                         | Limited flexibility for changing business processes                            |
|                                                                                         | Limitations for Scalability                                                    |
|                                                                                         | Scaling limited to replicating the entire composition.                         |
### 9. Monolithic architectures
A monolithic architecture is an application in which all functionality must be deployed together.
1. **Single-Process Monolith**
    - All application code is deployed as a single process.
2. **Modular Monolith**
    - Application functionality is divided into separate logical modules.
    - The modules must still be deployed together as one unit
3. **Distributed Monolith**
    - Application functionality is divided into multiple services.
    - Despite being distributed, the services must still be deployed together.
**Key distinction:** The number of modules or services does not determine whether an architecture is monolithic. The important factor is whether the functionality can be deployed independently
###### Benefits of a Monolithic Architecture
1. **Simple to develop**
   - Development tools and IDEs are often designed for building a single application.
2. **Easy to make radical changes**
   - Developers can change application code and the database schema together, then build and deploy the application.
3. **Straightforward to test**
   - End-to-end tests can launch the application, invoke its REST API, and test its user interface.
4. **Straightforward to deploy**
   - The application can be deployed as one unit, e.g., by copying a WAR file to a server running Tomcat.
5. **Easy to scale**
   - Multiple instances of the entire application can run behind a load balancer.
6. **Performance**
   - In-process calls avoid network latency and serialization overhead, resulting in high performance.
**Distinction:**
- A monolith can have clear internal modules and interfaces.
- Its main limitation is that the modules are deployed together.
- However, deploying the whole application together also simplifies some development, testing, and operational tasks.
- A monolithic architecture cannot scale individual components independently. If only Payment experiences increased demand, we must replicate the entire application, including Catalogue and Orders. This can waste resources because the other components are replicated even though they do not need additional capacity.
**Key concept:** Independent scaling is one of the advantages of microservices over monolithic architectures.

## 8. SOA and Microservices
### 1. What is a Service?
A service exposes a formally specified interface to provide access to its functionality while hiding its internal implementation. This promotes loose coupling because other components depend only on the interface, not on the implementation details. The service description specifies relevant constraints and policies.
- **Encapsulation:** hides internal implementation.
- **Implementation transparency:** users do not need to know how the service works internally.
- **Loose coupling:** reduces dependencies between components.
### 2. Microservices 
##### Architecture
1. Applications consist of independently deployable services.
2. Each service runs in its own process.
3. Services communicate through lightweight mechanisms, often HTTP resource APIs.
4. Services are organized around business capabilities.
5. Services can use different programming languages and data storage technologies.
6. There is a bare minimum of centralized management.
Independent deployment allows each microservice to be developed, updated, and deployed separately. This makes maintenance more flexible, reduces the impact of changes on other services, and allows teams to release updates independently.
##### Characteristics 
###### Single Responsibility / Single Concern
Each microservice is responsible for a specific business function or capability and performs it independently.
###### Carry-its-own-data
Each microservice owns its data, and that data is accessible only through the service interface.
###### Loose Coupling
- Other services depend on the service interface, not its database structure.
- Internal database changes do not directly affect other services.
- Each service can manage and modify its data independently.
###### High cohesion
Single Responsibility promotes high cohesion because all functions within a microservice are closely related and contribute to one specific business capability. This makes the service easier to understand, maintain, and modify independently.
###### Products not Projects
- Teams develop, operate, and improve their services throughout their entire lifetime.
- The team remains responsible for the service after its initial development and deployment
- It follows the principle: "You build it, you run it."
###### Smart Endpoints and Dumb pipes
- Communication infrastructure is responsible for message transport.
- Processing logic is located inside the services (endpoints).
- Counterexample: An Enterprise Service Bus (ESB) that performs sophisticated message routing and transformation.
###### Decentralized Governance
- Technology and platform choices are made by individual teams.
- Teams propagate best practices rather than following enforced company-wide standards.
- Teams have autonomy over the implementation of their services.
###### Decentralized Data Management
- Each service manages its own database (carry-its-own-data).
- A service's data is accessible to other services only through its service interface.
- Services do not directly access or manage another service's database.
###### Infrastructure Automation
- Automated build, deployment, and test pipelines.
- Mainly cloud-based.
- Automation reduces manual work involved in developing, testing, and deploying services.
###### Design for Failure
- Fault tolerance is an inherent part of service and system design .
- Extensive monitoring and logging are used to observe system behavior and detect failures.
###### Evolutionary Design
- Encourages a culture of well-controlled changes.
- The architecture and services can evolve over time as requirements change.
###### Benefits of a Microservice Architecture
- **Continuous delivery:** Smaller, focused changes support frequent releases in large, complex applications.
- **Easier maintenance:** Services with clear responsibilities are easier to understand, modify, and test.
- **Independent deployment and scaling:** Update or scale only the service that needs it.
- **Team autonomy and technology flexibility:** Teams can own their services and choose suitable technologies within a limited scope.
- **Fault isolation and incremental evolution:** Failures can be contained when resilience mechanisms prevent cascades, and individual services can be modernized without rewriting the whole system.
- **Clear service boundaries:** Business capabilities are encapsulated behind explicit interfaces.
##### Shared Data Tier
- Multiple services access a common database layer.
- Services may depend on shared database structures.
- Database changes can affect multiple service.
##### Microservices with own data
- Each microservice owns its database.
- Services access other services' data through interfaces.
- Database changes can remain local to one service.
##### Conway's Law
"Any organization that designs a system (defined broadly) will produce a design whose structure is a copy of the organization's communication structure."
- The architecture of a software system tends to reflect the communication and organizational structure of the teams developing it.
- Example: Separate Catalogue, Orders, and Payments teams may lead to corresponding Catalogue, Orders, and Payments services.

### 3. Orchestration and Choreography
- **Orchestration:** A central coordinator controls the sequence of interactions between services. It tells each service what to do next.
- **Choreography:** Each service reacts to events or messages from other services. There is no central component controlling the entire process.
**Example:**
- Orchestration: An Order Coordinator tells Stock to check availability, then Payment to process payment.
- Choreography: An order event triggers Stock; a successful stock validation event can then trigger Payment.
### 4. Decentralized Systems
- Multiple parties make their own independent decisions.
- There is no single centralized authority making decisions for everyone.
- Each party (peer) makes local, autonomous decisions toward its individual goals.
- Peers directly interact, share information, or provide services to other peers.
**Decentralized does not mean distributed.**
A distributed system has components across multiple networked nodes. A decentralized system additionally requires independent decision-making without one central authority.
**Example:** 
A distributed online shop where an Order Coordinator runs on one server and instructs Stock, Payment, and Shipping services on other servers.
- **Distributed:** Components run across multiple networked nodes.
- **Centralized:** One authority controls the decisions.
- **Decentralized:** Multiple independent peers make their own decisions.
### 5. Event-Driven Architecture
An **event-driven system** reacts to events from the outside world and other system components.
1. **Event message:** A data structure representing an event. It contains:
	- Source data: describes the event and is immutable.
	- Processing data: describes processing performed on the event by an application system.
2. **Publish/Subscribe:** Components are decoupled through event messages:
	- Identity: messages do not carry receiver information.
	- Time: messages can be queued and forwarded.

| Property            | Meaning                                       |
| ------------------- | --------------------------------------------- |
| Event               | Signals that something happened or changed    |
| Source data         | Describes the event; immutable                |
| Processing data     | Describes processing performed on the event   |
| Identity decoupling | Message does not identify its receiver        |
| Time decoupling     | Messages can be queued and forwarded          |
| Publish/Subscribe   | Components communicate through event messages |
## 9. Architecting for Scale and Fault Tolerance
### 1. Replication
**Definition:** Maintaining copies of the same service or data on several different nodes. Replication provides redundancy.
**Motivation**
- Reduce latency by keeping services and data geographically close to users.
- Avoid a single point of failure and allow the system to continue working when some parts fail.
- Scale out by increasing the number of nodes that can serve requests.
- Keep services and data local on a device to maintain availability during disconnections.
**Examples**
- Warehouse Service: multiple instances on different nodes.
- Product Database: multiple full copies of the database.
**Advantages**:
- Supports scalability, load balancing, and parallel processing.
- Fault tolerance is achievable.
**Disadvantages**:
- Requires synchronization between replicas.
- Can cause consistency issues or limit concurrency/parallelism (CAP Theorem).
### 2. Partitioning
**Definition:** Splitting services or datasets into multiple subsets, with different subsets of logic or data placed on different nodes.
- No redundancy: each node stores or handles a different subset.
- When applied to datasets, partitioning is also known as **sharding**.
**Motivation**
- Partition datasets that are too large for a single machine.
- Keep services or data geographically close to users to reduce latency.
- Split services or data for load balancing and efficient resource usage.
**Examples**
- Customer database: split according to surname (A–D, E–H, I–L, ...).
- Product database: split according to region or country.
**Advantages**:
- Supports scalability, load balancing, and parallel processing.
**Disadvantages**:
- Response times can be high if a client is far away from its partition.
- Operations involving several partitions can cause performance issues.
- Reorganizing partitions can be expensive.
### 3. Replication vs. Partitioning - vertical and horizontal distribution
##### Vertical distribution
- Different layers of multitier architecture are distributed across multiple machines.
- In principle, each layer is implemented on a different machine.
##### Horizontal distribution
- A single layer is distributed across multiple machines.
- Example: distributing a single database across multiple machines.
### 4. Scale Cube
The Scale Cube describes three dimensions for scaling an application.
The initial point (0, 0, 0) represents the least scalable configuration:
a single monolith on a single node.
**X-axis: Replication**
- Replicate services, data, or both.
- Example: Three replicas of the bookshop logic with a shared database, or two copies of the bookshop data.
**Y-axis: Partitioning Application Logic**
- Decompose application logic into separate services.
- Example: Orders, Payments, and Inventory.
**Z-axis: Partitioning Data**
- Split data into different subsets.
- Example: Separate inventory data for physical and digital products.
![[Pasted image 20261130205429.png]]

|Axis|Main operation|Example|
|---|---|---|
|X|Replication|Three identical application instances|
|Y|Partition application logic|Separate Orders, Payments, Inventory services|
|Z|Partition data|Separate physical and digital inventory data|
### 5. Challenges of Partitioning Application Logic
**Deeply interwoven functionality:** Functionality may be so tightly coupled with other application code that it is impossible to separate.
- **Increased remote communication:** Decomposition can create many remote messages, increasing latency and potentially harming performance.
- **Overly siloed system:** Services may become excessively isolated.
- **Decreased code reusability:** Separating functionality may reduce opportunities for code reuse.
### 6. Gateway Pattern
- A Gateway provides a single entry point between clients and a decomposed application.
- The frontend (Gateway) communicates with the individual services.
- **Example services**:
  - Inventory Service
  - Order Service
  - Payment Service
### 7. Replicating Services for Load Balancing (X-axis)
A service can be replicated into multiple instances running on different nodes.
- A load balancer distributes incoming requests across these instances.
- **Example**: Three Inventory Service instances handle requests through a load balancer.
- This is X-axis scaling because the same service is replicated.
###### Stateful vs. Stateless Services
- **Session:** A sequence of related requests, for example, requests made by one user.
- **Stateless service:** The server does not retain state between requests. Each request can be processed independently. Example: product search.
- **Stateful service:** Processing a request requires state created by previous requests. Example: shopping cart, where adding an item depends on the existing cart contents.
###### Consequences of Stateful Server Operations
1. **Resource consumption:** Each active session requires a server component instance. Many users or long-running sessions consume more resources.
2. **Session stickiness:** All requests belonging to one session must reach the same server instance, limiting load-balancing flexibility.
3. **Persistent session storage:** Passivating an instance requires storing its session state persistently, which consumes additional resources.
4. **State transfer:** Moving or replicating stateful components at runtime requires transferring their session state.
5. **Session cleanup:** Implicitly cancelled sessions create additional cleanup work.
###### Possible Solutions for Stateful Services
1. **Remove unnecessary session state:** Recompute or derive information instead of retaining it when practical.
2. **Externalize session state:** Store session information in a shared database or cache so any instance can access it.
3. **Make requests self-contained:** Include all information needed to process a request, avoiding dependence on previous requests.

### 8. Splitting the Database (Z-axis)
The Z-axis partitions data across nodes; this is also called **sharding**. A request router sends each request to the shard responsible for its data subset.

**Benefits**
- Horizontal scalability: storage and processing are distributed across nodes.
- Smaller local datasets and parallel processing can improve throughput and response times.

**Challenges**
- A poor shard key can create hotspots and overloaded shards.
- Rebalancing data after adding nodes or changing workloads can be expensive.
- Routing, schema changes, backups, and recovery must be coordinated across shards.
- Sharding alone adds no redundancy; replication is still needed to tolerate a shard failure.
- Cross-shard joins and foreign-key constraints may move from the persistence tier into application logic, which makes data integrity harder to enforce.

### 9. Monolith or Microservices?
Microservices are not automatically the best choice. Select an architecture because it fits the system goals and constraints, not because the technology is popular.

| Monolithic architecture is often useful when | Microservices are often useful when |
| --- | --- |
| Simple development, deployment, testing, and debugging are more valuable than independent deployment. | Individual business capabilities need independent deployment or scaling. |
| Direct in-process calls and straightforward transactions with shared data are important. | Large teams need autonomy and focused, separately maintained services. |
| Operational overhead should stay low. | Frequent, incremental delivery and technology flexibility are important. |

Both can have clear module boundaries. The central difference is operational: a monolith is deployed as one unit, whereas microservices are independently deployable services.

## 10. Alternative Architectural Styles
### 1. What is P2P?
In a peer-to-peer architecture:
- Each node is a peer.
- Every peer can act as both a service provider and a service user.
- No single node contains all system functionality or data.
- A mechanism for discovering services and data is necessary.

Several P2P architectures are possible:
- **Centralized:** A central directory supports discovery.
- **Decentralized:** Peers discover services and data through the peer network.
- **Hierarchical:** Discovery uses directory nodes organized in a hierarchy.
- **Structured:** Peers and data are organized according to a defined structure for predictable discovery.

**Typical application areas:** file sharing and collaboration.

| Client/Server                            | Peer-to-Peer                                |
| ---------------------------------------- | ------------------------------------------- |
| Client nodes primarily request services. | Each peer can request and provide services. |
| Server nodes primarily provide services. | No fixed client/server roles.               |
| Roles are more clearly separated.        | Peers act as both providers and users.      |
### 2. Service and Data Discovery in P2P Systems
![[Pasted image 20261129175024.png]]
###### Register
- **Centralized:** Register with a central directory/server.
- **Decentralized:** Make the information discoverable through the peer network.
- **Hierarchical:** Register with an appropriate directory in the hierarchy.
###### Search
During Search, a peer looks for another peer that provides the required service or data. The search mechanism depends on the discovery architecture: it may query a central server, search across peers, or navigate a hierarchy.
###### Acquaint
The searching peer establishes contact or obtains information needed to access the peer providing the resource.
###### Use
The peer actually accesses and uses the discovered service or data.
### REST Architecture
**Representational State Transfer (REST)**
- Introduced by Roy Fielding in 2000 and broadly adopted on the Web.
- Based on client/server architecture.
- Servers provide access to **resources**, rather than interfaces to operations.
- Examples of resources: web pages, data collections, images, a product catalogue, or customer data.
- Every resource has a unique identifier (URI).
- A fixed set of operations is used to manipulate resources:
    - Create
    - Read
    - Update
    - Delete
![[Pasted image 20261129175544.png]]
Traditional services provide interfaces to operations, whereas REST provides access to resources through unique URIs. Clients use a fixed set of operations — Create, Read, Update, Delete (CRUD) — to manipulate these resources.
![[Pasted image 20261129175701.png]]

| HTTP method | Collection URI                     | Individual resource URI            |
| ----------- | ---------------------------------- | ---------------------------------- |
| GET         | Retrieve collection contents       | Retrieve specific resource         |
| POST        | Create a new resource              | Not specified in the lecture table |
| PUT         | Update or replace every resource in the collection | Update an existing resource           |
| DELETE      | Delete collection                  | Delete specific resource           |

