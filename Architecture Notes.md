## 1. Role of software architecture
### 1. What is software architecture?
An architectural model identifies the system's main structural components and their interrelationships.
These structural decisions from the **software architecture**.
1. **Early establishment:** System architecture is established at an early stage of development.
2. **Critical link:** Architecture connects requirements engineering with software design.
3. **Non-functional requirements:** Their fulfillment heavily depends on system architecture.
4. **Cost of change:** Incremental architectural development is usually not successful because refactoring an established system architecture can be expensive.
##### Example:
Immagine building an online shop. You have serveral functions:
-  Product catalogue
-  Order management
- Payment processing
- Inventory management
- Customer management
Implementing these function is not enough. You must also decide:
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
They offer similar functions, but their architectures may be very differnt.
### 3. Programming in the large vs. small
##### Programming in the small — handling the trees
Implementing individual modules using a typical programming language.
**Example:** Writing the code that calculates the payment amount.
##### Programming in the large — handling the forest
cting individual modules into an integrated system using a module interconnection approach.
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
##### Trade-offs between competing non-functional requirements:
| Trade-off                       | Meaning                                                                                                                                                                             |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Performance vs. security        | Additional security checks may introduce processing overhead.                                                                                                                       |
| Performance vs. maintainability | Large, coarse-grained components may improve performance but can be harder to maintain; small, fine-grained components may improve modularity but introduce communication overhead. |
The goal is not necessarily to maximize every property. It is to find an appropriate balance for the system.

## 2. Coupling - Degree of Dependence
### 1. What is coupling?
- Coupling is the degree of interconnectedness or dependency between different components, modules, or classes within a system.
- In another words, coupling measures how much one component depends on another component.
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
### 2. Seven levels of cohsion
ordered from **weakest to strongest**:
1. Coincidental
2. Logical
3. Temporal
4. Procedural
5. Communicational
6. Sequential
7. Functional
##### Coincidental cohsion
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
##### Communiactional cohesion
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
## 6. Layered Softaware Architecture
System functionality is logically organized into separate layers with well-defined interfaces.
Each layer:
- Uses the facilities and services offered by the layer immediately beneath it.
- Provides facilities and services to the layer above it.
**Why is this useful?**
Layers separate responsibilities. As long as interfaces remain unchanged, one layer can be modified or managed independently without requiring changes to every other layer.
- Internal implementation changes: should not affect other layers.
- Interface changes: affect the adjacent layer.
### 1. How to dirstribute layers?
##### Vertical distribution
Different layers are distributed across multiple machines.
**Example:**
- Machine 1: Presentation layer
- Machine 2: Business logic layer
- Machine 3: Databaase layer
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
- **Ports** connects interfaces of internal components to elements at the next higher level in the component hierarchy.
- A port exposes an internal subcomponent's interface at the enclosing component level, allowing external components to access its functionality without needing to know the internal structure.
### 5. EJB Component Model
1. **Stateless Session Bean**
2. **Stateful Session Bean**
3. **Message-Driven Bean**
JPA Entities for mapping objects to relational database storage.