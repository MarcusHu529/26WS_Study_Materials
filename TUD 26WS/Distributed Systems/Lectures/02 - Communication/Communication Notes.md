## 1. Communication fundamentals
### 1. How do distributed systems communicate?
Unlike components within one program, distributed components generally have separate address spaces and communicate through *messgae exchange.*
A message can contain 2 fundamentally different things:
1. **Command** : A request telling another system to do something.
	- *A command expresses an intention*: Please perform this action.
	- Example: CreateOrder(order).
2. **Event** : Information that something happened or changed.
	- *An event decribes a fact*: This action has happened, the receiver of an event decides how to react. It is not necessarily instructed to perform one specific operation.
	- Example: OrderCreated(orderId).
### 2. Request/Response interaction
Two communication partners:
- *Client* : initiates the communication.
- *Server*: provides services through an interface.
**Sequence of interaction:**
1. Client calls an operation.
2. Client sends a request containing operation information and data.
3. Server processes the request.
4. Server sends a response containing the result.
5. Client receives the result and continues processing.
**Important to know**
- Client and server have separate address spaces.
- Client cannot simply access the server's local variables or memory.
- Information must be transferred through messages.
### 3. A practical example
Consider an online shopping application.
A frontend service wants to retrieve a product from a Product Catalog service.
The interaction could be:
![[Pasted image 20261202193013.png]]Frontend sends request GetProduct() to the Product Catalog service, the service receives it, and processes the request. Server sends an information of that product back to Frontend, Frontend receives the product information and continue processing.
## 2. Remote Procedure Call (RPC)
### 1. What problem does RPC solve?
Consider an procedure call:
```
Product product = getProduct("P001");
```
When this function executes:
1. The problem transfers control to `getProduct()`.
2. The function receives `"P001"` as a parameter.
3. It performs its operations.
4. It returns a `Product`.
5. The original function continues.
This is a mechanism for transferring control and data within a program running on one computer.
*Distinction* :What if `getProduct()` belongs to another computer?
- You cannot direcly execute its local function or access its memory.
**RPC solves this problem** 
- Making a remote operation look like a local procedure call.
- Aiming for syntactic and semantic uniformity
**Three aspects should loook similar:**
- Call mechanism
- Language elements
- Error semantics
**Two characteristics that local calls do not:**
- Separate address spaces
- Communication through relatively narrow channels (the network)
### 2. The RPC architecture: Pair of Proxies
- *Caller Proxy (Client Stub)* : Located on the client.
- *Callee Proxy (Server Skeleton)* : Located on the server.
**Why do we need these proxies?**
Because the client and server cannot directly share function calls, parameters, or memory. The proxies translate between local procedure calls and network messages.
### 3. Understand the complete RPC process
Think of shopping application:
The frontend wants to execute:
```
Product product = getProduct("P001");
```
![[Pasted image 20261202195909.png]]
### 4. Two important terms
**Marshalling**
Converting operation information and parameters into a machine-independent representation suitable for transmission.
```
getProduct("P001")
      ↓
Encoded network message
```
**Unmarshalling**
Reconstructing the original operation information and parameter data from the received representation.
```
Encoded network message
      ↓
getProduct("P001")
```
**Remember:**
- Marshalling = encode for transmission.
- Unmarshalling = decode and reconstruct after reception.
### 5. Why are proxies important?
1. The proxies hide the communication complexity from the application.
2. No need for frontend to manually:
	- Construct metwork message
	- Encode parameters
	- Manager the communication protocol
	- Decode returned data
3. Frontend interacts with the *Caller Proxy* through an ordinary procedure-call interface.
	- *Transparency:* remote communication is presented in a way that resembles local communication
	- *Limitation:* a remote call can fail because of network problems, server crashes, or delays. A local function call does not face these same ditributed-system failure conditions.
## 3. RPC Binding - How does the client find the server?
We assumed that caller proxy knows where the callee proxy is located. But how does the client obtain the server's address in the first place?
*Definition:* Binding establishes the conncetion information needed for a client to communicate with a server.
##### 1. Direct Addressing (static binding)
The server's binding information (such as its address) is already stored in the caller's code or a local configuration file.
```
ProductCatalogService = 192.168.1.10:5000
```
Client uses this address directly
**Advantages**
- Fast binding without network communication or a discovery service.
- Scales well for searching because no discovery lookup is needed.
**Disadvantages**
- Static binding at compille or initialization time.
- No rebinding at runtime.
- Manually changing configuration across client nodes requires effort.
##### 2. Broadcast (Dynamic discovery)
The client broadcasts a message in the local network asking for a particular service. The server responds with its binding information.
```
Client: Is ProductCatalogService available?
Server: Yes, you can reach me at 192.168.1.10:5000.
```
**Advantages**
- Clients do not need to store binding information in advance.
- No separate discovery service is required.
**Disadvantages**
- Broadcast might not be possible or may be limited to the local network.
- Flooding creates high network overhead in large network infrastructures.
##### 3. Directory Service (Central discovery mechanism)
A separate Directory Service stores binding information.
The process is:
1. The server exports its binding information to the Directory Service.
2. The client imports the binding information from the Directory Service.
3. The client uses that information to contact the server.
```
Server → Directory Service: Register my address.
Client → Directory Service: Where is ProductCatalogService?
Directory Service → Client: 192.168.1.10:5000
```
**Advantages**
- Flexible binding and rebinding based on a logical service name.
- Can scale well with a distributed binding service.
**Disadvantages**
- Binding is more complex because it requires network communication and a binding service.
- The client must know the Directory Service's address in advance.
#### Comparison
|Approach|How client finds server|Main trade-off|
|---|---|---|
|Direct Addressing|Address stored locally|Simple, but static|
|Broadcast|Ask servers on the network|Dynamic, but network overhead|
|Directory Service|Query a service registry|Flexible, but requires infrastructure|
## 4. RPC Stub Generation
### 1. Interface Definition Language (IDL)
This answers a question: *How are Caller Proxy and Callee Proxy actually created?*
The basic idea:
- First, define the callee's interface: which operations are available, what parameters they accept, and what they return.
- A compiler or generator uses this specification to generate the client stub and server skeleton.
- Both sides use the generated components to communicate consistently.
```
GetProduct(productId: String) → Product
```
The generated client stub provides the client-side call interface; the generated server skeleton provides the server-side interface.
![[Pasted image 20261202213559.png]]
## 5. gRPC and Protocal Buffers
**Key points**
- *gRPC* : An open-source, language and platform-independent RPC framework.
- *Protocol Buffers (Protobuf)* : Used to define service interfaces, messages, parameters, and return types.
- *`.proto` file* : The interface definition.
- `protoc`: The compiler that generates client bindings and server stubs from the definition.
- *Binary encoding* : Protobuf uses binary encoding for data transmission.
![[Pasted image 20261202214140.png]]```
```
service ProductCatalogService {
    rpc GetProduct(GetProductRequest) returns (Product) {}
}
```
This defines an RPC operation called `GetProduct`.
- `GetProduct`: operation name.
- `GetProductRequest`: request message type.
- `Product`: response message type.
- This is a **Unary RPC**: one client request produces one server response.
## 6. Protobuf message definitions
```
message Product {
  string id = 1;
  string name = 2;
  string description = 3;
  repeated string categories = 4;
}

message GetProductRequest {
  string id = 1;
}
```
1. *Message*: Defines the structure of data exchanged between client and server.
2. *Field type and name*: For example, `string id` means the field `id` contains a string.
3. *Field number*: `= 1`, `= 2`, etc. assigns a unique number to each field within that message. Protobuf uses these numbers when encoding and decoding data.
4. `repeated string categories` means that `categories` can contain multiple strings, rather than just one.
5. `GetProductRequest` and `Product` represent different data structures with different purposes. The request contains the product ID needed to identify the requested product, while the response contains the actual product information. Separating them keeps the interface clear and avoids unnecessary data transmission.
## 7. Implementing a gRPC service
The `.proto` file defines the interface, but it does not implement the actual business logic. Developers still need to implement the server and client.
### 1. Server implementation
The server implements the operations declared in the `.proto` file.
*For example* 
`GetProduct`:
- Receives a `GetProductRequest`.
- Reads the requested product ID.
- Searches the product catalog.
- Returns the corresponding `Product`, or an error if the ID does not exist.
### 2. Server initialization
The lecture shows three important steps:
1. Create a gRPC server.
2. Register the implemented `ProductCatalogService` with the server.
3. Start serving requests on a specific port.
Registration connects the generated server interface to your actual implementation.
### 3. Client implementation
The client:
1. Establishes a connection to the server.
2. Creates a client from the generated bindings.
3. Calls `GetProduct` using a `GetProductRequest`.
4. Receives the `Product` response or an error.

|Component|Responsibility|
|---|---|
|Generated server stub (skeleton)|Handles the RPC interface and communication with the client|
|Developer's server implementation|Defines what the service actually does, such as searching the catalog and returning a product|
## 8. RPC Error Handling
*Fundamental difference between local and remote procedure calls:* a remote call can fail even when the server's operation itself is correct.
For example:
1. The client sends `DeleteProduct("P001")`.
2. The server successfully deletes the product.
3. The server sends a response.
4. The response gets lost in the network.
5. The client does not know whether the operation succeeded.
6. The client might retry the request. But this creates a problem: what if the original request was already executed?
### 1. Four RPC error-handling semantics
| Semantics     | Meaning                                                                     |
| ------------- | --------------------------------------------------------------------------- |
| Maybe         | No handling for lost or delayed messages (best effort)                      |
| At-least-once | Retries lost messages after a timeout; operation may execute multiple times |
| At-most-once  | Detects and removes duplicate requests using message IDs                    |
| Exactly-once  | Guarantees exactly one execution, including handling node crashes           |
- At-least-once guarantees at least one execution only if no node crashed.
- At-most-once guarantees one execution only if no node crashes.
- Exactly-once requires transaction concepts, including restart and recovery after node crashes.
### 2. Idempotency
An operation is idempotent if performing the same operation multiple times has the same intended effect as performing it once.
```
Set product price to 20
Set product price to 20
Set product price to 20

The final price is still 20
```
Compare this with:
```
Increase product price by €5
Increase product price by €5
Increase product price by €5

The final price changes each time
```
The first opreation is idempotent
*This distinction matters because at-least-once delivery can execute an operation multiple times.*
### 3. Four RPC error-handling semantics
|Semantics|Lost request/response|Duplicate execution|
|---|---|---|
|Maybe|No recovery guarantee|Possible|
|At-least-once|Retries after timeout|Possible|
|At-most-once|Duplicate detection and removal|Prevented|
|Exactly-once|Handles failures including node crashes|Prevented|
The key mechanism for *at-most-once* is duplicate detection using message IDs.
```
Client sends request
Request ID: 1001
----------------------------
Server receives request 1001
1. Checks whether ID 1001 has alreadt been processed.
2. If not, executes the operation and records the ID.
3. If received again, detects the duplicate and does not execute it again.
```
-  at-most-once from exactly-once: at-most-once does not guarantee successful execution if a node crashes.
- Exactly-once extends at-most-once by handling node crashes through transaction concepts and recovery, aiming to ensure that the operation is executed exactly once despite such failures.
## 9. Asynchronous RPC and Futures
### 1. Synchronous vs asynchroonous RPC
**Synchronous RPC**
The client sends a request and blocks until the server returns the reuslt.
```
Call 1 -> wait for result 1
Call 2 -> wait for result 2
Call 3 -> wait for result 3
```
**Asynchronous RPC**
The client sends a request and continues its work without immediately waiting for the result.
```
Call 1 ─┐
Call 2 ─┼─→ Server processes requests
Call 3 ─┘

Client continues working
Later: retrieve results 1, 2, 3
```
The lecture identifies threads as a mechanism for asynchronous RPC:
- Threads share a common address space.
- They are relatively lightweight to create and switch between.
- Client-side threads enable asynchronous RPC.
- Server-side threads enable parallel execution of calls.
### 2. Futures
An asynchronous call returns a *Future object,* which represents a result that may not be available yet.
- `isDone()`: checks whether the result is ready.
- `get()`: retrieves the result; it waits if the computation has not finished.
For example, after sending three asynchronous calls, the client receives three Futures: $f_1, f_2, f_3$. Each Future is associated with its corresponding result.
- Sending an asynchronous call does not mean the result is immediately available.
- A Future lets the client access that result later, without blocking at the time the call was sent.
### 3. Understanding the performance advantage
- $t_s$: round-trip message transfer time.
- $t_a$: server execution time.
**Synchronous RPC**
The execution time of one synchronous RPC is:$$T_{\text{sync}} = t_s + t_a$$
For k independent synchronous calls, the client waits for each one before sending the next.
**Asynchronous RPC**
For asynchronous calls, communication waiting can overlap with other work. This is an approximate maximum improvement factor:$$\min\left(1+\frac{t_s}{t_a},\ k\right)$$
Suppose:
- $t_s = 90\text{ ms}$
- $t_a = 10\text{ ms}$
- k = 5
The improvement factor is:$$\min\left(1+\frac{90}{10},5\right) =\min(10,5)=5$$
This means asynchronous RPC can be up to five times faster under the assumptions.

| Situation     | Asynchronous RPC benefit          |
| ------------- | --------------------------------- |
| $t_s \gg t_a$ | High — communication dominates    |
| $t_s \ll t_a$ | Low — server processing dominates |
| $k$ calls     | Maximum improvement is \(k\)-fold |
*Understanding*: Asynchronous RPC is particularly beneficial in high-latency networks, such as WANs, because the client can issue multiple requests without waiting for each response. This allows communication delays to overlap and reduces the overall execution time.
## 10. Java RMI (Remote Method Invocation)
An RPC mechanism adapted to Java's object-oriented programming model.
All communication instances are uniformly represented as objects (local or remote).
- clients communicate with **objects**, including remote objects, by invoking their methods.
For example, a remote `ProductCatalogue` object might provide methods such as:
- `searchProduct()`
- `provideProduct()`
- `deleteProduct()`
*Understanding:*
- The client invokes a method belonging to an object.
- The object may reside on another machine.
- RMI handles the communication, making the interaction resemble a local method call.
### 1. Call-by-value vs Call-by-reference
Java RMI supports both parameter sematics.
##### Call-by-value
- The parameter is passed as a copy
- The callee reads and modifies the copy
- Changes do not directly modify the caller's original object
##### Call-by-reference
- The parameter is passed as a remote reference
- The callee can directly access and modify the referenced remote object
### 2. Remote references and proxy objects
In Java RMI, call-by-reference works differently from passing a normal local object reference.
RMI implements remote references using *proxy* *objects*.
A proxy object:
- Is a local representation of a remote object.
	- the actual remote object resides in another address space and cannot be directly accessed by the client.
- Provides the methods defined in the remote object's interface.
- Contains the remote object's location: endpoint (IP address and port) and object ID.
	- *Endpoint* identifies the remote server
	- *Object ID* identifies the specific remote object on that server
- Has no application logic of its own.
- Forwards method calls to the actual remote object using Endpoint and Object ID.
### 3. RMI Registry
*Purpose* : To allow clients to find remote objects by name rather than manually knowing their endpoint and object ID.
```
Naming,rebind("ProductCatalogueService", catalogue);
```
The server registers the remote object under a logical name.
The client can look it up:
```
Naming.lookup("ProductCatalogueService");
```
**Advantages**
- Simplifies object discovery.
- Decouples clients from the object's physical location.
- Makes rebinding easier when server location changes.
### 4. RMI dynamic class loading
- *Obtaining* *a remote reference*: The client gets a reference to the specific remote `Product` object it wants to access.
- *Dynamic class loading*: The client loads the class information needed to understand and use that remote object's type.
When a client receives a reference to a remote object, it may not have the class information required to work with that object's type. Dynamic class loading provides the necessary class information, allowing the client to use the remote object through its reference.
### 5. Java RMI implementation
Think about what happens when an object is passed by value:
1. The sender has an object in memory.
2. The object must be converted into a transferable representation.
3. The receiver reconstructs a copy from that representation.
What is the name of the process that converts an object into a transferable representation?
The answer is **serialization**.
- **Serialization:** Converts an object into a transferable representation.
- **Deserialization:** Reconstructs the object from that representation on the receiving side.
In Java RMI, `ProductDescription` must implement `java.io.Serializable` so that its object data can be transferred by value.
## 11. Publish/Subscribe
**Comparison**
- *RPC*: A client directly requests an operation from a server and expects a response.
- *Publish/Subscribe*: A supplier publishes an event, and interested consumers receive notifications based on their subscriptions.
**Definition**
Publish/Subscribe supports communication between multiple independent services without requiring the supplier to know the consumers or their responsibilities. The supplier publishes an event, and all interested consumers receive the notification according to their subscriptions. This provides loose coupling and m:n communication.
### 1. Message Broker
- Subscription Management: Maintains subscriptions and processes subscribe/unsubscribe requests.
- Notification Filtering: Determines which consumers are interested in each published notification.
- Notification Routing: Forwards notifications to the appropriate consumers.
![[Pasted image 20261203204712.png]]
### 2. Notification Filtering
**4 subscription mechanisms**
- Channel selection
	- Get all messages from channel
- Subject/Topic
	- Keyword used in subscription and messages
- Hierachy
	- Path in tree determines subtree, subscription for all nodes in subtree
- Content-based
	- Rules that evaluate the whole message content
![[Pasted image 20261203210450.png]]
### 3. Notification Routing
The message Broker must decide how to forward published notifications through a distributed network of brokers to reach interested consumers
##### 1. Flooding
- Each broker forwards notifications to all its neighboring brokers.
- Only brokers connected to consumers check whether the notification matches their filters
- Notifications spread throughout the broker netwok.
*Advantages*:
- Simple routing mechanism.
- Does not require brokers to maintain detailed routing tables.
*Disadvantages*:
- Many unnecessary messages are transmitted.
- Network traffic increases as the broker network grows.
##### 2. Filter-based Routing
- Each broker maintains a routing table containing `<filter, destination>` pairs.
- The broker uses these entries to determine where notifications should be forwarded.
- Routing tables are continuously updated when consumers subscribe or unsubscribe.
- Redundant or overlapping subscriptions can be merged to optimize routing.
*Advantages*:
- Avoids forwarding notifications to irrelevant brokers.
- Can reduce network traffic.
*Disadvantages*:
- Maintaining routing tables requires additional storage and processing.
- Subscription changes require routing-table updates.
- There is a trade-off between routing-table size and routing-update effort.
###### Comparison
|Aspect|Flooding|Filter-based Routing|
|---|---|---|
|Forwarding|All neighboring brokers|Relevant destinations|
|Routing tables|Not required|Required|
|Network traffic|Potentially high|More efficient|
|Complexity|Simple|More complex|
|Main trade-off|Network overhead|Routing maintenance|
### 4. Publish/Subscribe reliability
- RPC reliability is based on client/server error handling.
- Publish/Subscribe reliability can depend on message brokers and persistent message/subscription storage.
## 12. MQTT: Message Queuing Telemetry Transport
MQTT is a lightweight messaging protocol based on the Publish/Subscribe pattern.
**Key idea**: publishers and subscribers communicate through a broker rather than calling each other directly.
### 1. MQTT Quality of Service (QoS)
MQTT provides three QoS levels. The higher the guarantee, the more communication overhead is generally required.
###### QoS 0 - At-most-once
- Best-effort delivery
- No ackowledgement from the receiver
- Sender does not store and redeliver the message
- Often called fire adn forget
If a message is lost, it is not retransmitted
*Example* : Sending frequent temperature measurements where losing an occasional reading is acceptable.
###### QoS 1 - At-least-once
- Guarantees that the message is delivered at least once.
- Receiver acknowledges delivery.
- If acknowledgement is missing, the sender can retransmit.
- A message may therefore be delivered multiple times.
*Example*: Sending an inventory update where losing the update is undesirable, but duplicate delivery can be handled.
###### QoS 2 - Exactly-once
- Guarantees that each message is received only once by the counterpart.
- Uses two acknowledgement flows between sender and receiver.
- Safest delivery level, but also the slowest.
*Example*: Sending a transaction-related message where duplicate processing must be avoided.
#### Comparison
| Property            | QoS 0             | QoS 1         | QoS 2          |
| ------------------- | ----------------- | ------------- | -------------- |
| Guarantee           | At-most-once      | At-least-once | Exactly-once   |
| Acknowledgement     | No                | Yes           | Yes, two flows |
| Possible duplicates | No retransmission | Yes           | No             |
| Relative overhead   | Lowest            | Medium        | Highest        |
*Important* *distinction*: These guarantees concern MQTT message delivery between counterparts. They do not automatically guarantee that an application-level operation is executed exactly once.
### 2. Retained Messages
A retained message is the *last message published to a topic that the broker stores*.
When a new subscriber subscribes to that topic, the broker automatically forwards the stored message.
*Example*:
1. A temperature sensor publishes `temperature = 22°C`.
2. The broker stores this as the retained message for that topic.
3. A monitoring service subscribes later.
4. The broker immediately sends it `22°C`, without waiting for another publication.
**Why is this useful?**
A newly connected subscriber can immediately obtain the latest known value instead of waiting for the publisher to send another message.
### 3. Persisten Sessions
It helps clients that frequently disconnect
The broker maintains session information and stores messages for a disconnected subscriber. When that client reconnects, it can resume its session without subscribing again and receive messages it missed while disconnected.
- *Message* *storage*: The broker stores messages intended for the disconnected subscriber.
- *Session continuity*: When the client reconnects, it resumes its existing session without subscribing again.
### 4. Last Will and Testament (LWT)
LWT handles a different problem: *how other clients are informed when a client becomes unexpectedly unavailable.*
The mechanism works as follows:
1. When connecting, a client deposits a predefined MQTT message (the Will) at the broker.
2. If the broker detects that the client has become unexpectedly unavailable, it publishes that message.
3. Other clients subscribed to the corresponding topic receive the notification.
**Example:** 
A temperature sensor disconnects unexpectedly. The broker publishes a message such as `sensor/status = offline`, allowing monitoring services to know that the sensor is unavailable.

|Feature|Purpose|
|---|---|
|Retained message|Give new subscribers the latest stored topic message|
|Persistent Session|Preserve session information and missed messages during disconnection|
|LWT|Notify other clients of unexpected disconnection|
### 5. MQTT implementation
- *Eclipse* Paho: MQTT client-side library.
- *Mosquitto*: MQTT broker.
- *Publisher*: Connects to the broker and publishes messages to topics.
- *Subscriber*: Connects, subscribes to topics, and handles incoming messages.
The important exam distinction is that the publisher and subscriber do not communicate directly. The broker mediates their communication.
### 6. RPC vs Publish/Subscribe
|Dimension|RPC|Publish/Subscribe|
|---|---|---|
|Communication|Call and result|Event notifications|
|Coupling|Close coupling|Loose coupling|
|Communication pattern|1:1|m:n|
|Nature|Inherently synchronous|Inherently asynchronous|
|Binding|Rebinding is difficult|More flexible rebinding|
|Disconnections|More problematic|Better disconnection handling|
|Reliability|Client/server error handling|Broker and persistent message/subscription storage|
**Key interpretation:**
- Choose *RPC* when a client needs to invoke a specific operation and obtain its result.
- Choose *Publish*/*Subscribe* when multiple independent consumers need to react to events without the publisher knowing who they are.