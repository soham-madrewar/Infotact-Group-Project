Week 3 – Intelligent Task Scheduling

1. Objective

The main objective of Week 3 is to develop a CPU-aware task scheduling mechanism for MeshWeaver. The scheduler will identify suitable peers based on their CPU utilization and distribute tasks among available nodes.

This will help improve resource utilization and avoid assigning tasks to heavily loaded peers.

2. Introduction

MeshWeaver uses a peer-to-peer architecture where multiple nodes communicate and exchange information without depending on a centralized task broker.

During Week 1, asynchronous communication, task serialization, and TCP-based task transfer were implemented.

During Week 2, unique peer identification, routing tables, peer discovery, CPU and RAM monitoring, and gossip-based resource sharing were implemented.

Building on these modules, Week 3 focuses on introducing intelligent task scheduling based on the resource information shared by peers.

3. Planned Activities

3.1 CPU Usage Collection

- Collect CPU utilization information from known peers.
- Use the existing gossip mechanism to receive resource updates.
- Access the CPU usage values stored in the resource table.
- Consider the timestamp of each update.
- Identify outdated resource information before scheduling.

3.2 Peer Identification

- Retrieve known peers from the routing table.
- Identify peers available for task execution.
- Match peer identities with their corresponding resource information.
- Exclude peers for which valid resource information is unavailable.

3.3 CPU Usage Comparison

- Retrieve CPU utilization values from available peers.
- Compare CPU usage percentages.
- Identify the peer with the lowest reported CPU utilization.
- Use the comparison result to determine a suitable execution node.

3.4 Intelligent Peer Selection

- Develop a scheduler module for peer selection.
- Select the peer based on reported CPU utilization.
- Handle situations where no valid peer information is available.
- Return the selected peer for task distribution.

3.5 Task Distribution

- Integrate peer selection with the existing task network module.
- Prepare the task for transmission to the selected peer.
- Use the existing TCP communication mechanism.
- Receive and verify the execution result.

3.6 Testing and Validation

- Create multiple peer instances for testing.
- Provide different CPU utilization values for testing.
- Verify whether the scheduler selects the peer with the lowest CPU usage.
- Test scenarios involving unavailable or outdated resource information.
- Verify that the selected peer can receive and execute a task.

4. Existing Modules Used

The following modules will support the Week 3 implementation:

Module| Purpose
"gossip.py"| Shares CPU and RAM information between peers.
"routing_table.py"| Maintains information about discovered peers.
"monitor.py"| Collects system resource usage.
"task_network.py"| Handles TCP task transfer and remote execution.
"scheduler.py"| Planned module for CPU-based peer selection.

5. Proposed Workflow

1. A task is submitted to the MeshWeaver network.
2. The scheduler retrieves known peers from the routing table.
3. Resource information is obtained from the gossip resource table.
4. The CPU utilization of available peers is compared.
5. The peer with the lowest valid CPU usage is selected.
6. The task is prepared for transmission.
7. The task is transferred to the selected peer using TCP.
8. The selected peer executes the task.
9. The execution result is returned to the requesting peer.

6. Expected Outcome

At the end of Week 3, the expected outcome is a CPU-aware task scheduling mechanism that:

- Identifies suitable peers using resource information.
- Compares CPU utilization across available peers.
- Selects a peer with the lowest reported CPU usage.
- Supports task distribution through the existing TCP communication module.
- Improves resource-aware task allocation in the MeshWeaver network.

7. Future Work

The following features are planned for further development:

- Heartbeat Monitoring: Periodically check whether peers are active.
- Failure Detection: Identify peers that become unavailable.
- Automatic Task Rerouting: Explore sending failed tasks to another available peer.
- Fault Tolerance: Improve the system's ability to handle node failures.
- Secure Communication: Introduce TLS/SSL and cryptographic signatures.
- Live CLI Dashboard: Display peer status and resource utilization in real time.

8. Conclusion

Week 3 focuses on extending MeshWeaver with intelligent task scheduling based on CPU utilization. By using the existing peer discovery, routing, gossip, and task transfer modules, the proposed scheduler will help identify suitable nodes for task execution.

This implementation will establish the foundation for resource-aware task distribution and prepare the system for further improvements in fault tolerance, security, and distributed execution.
