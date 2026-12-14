
import asyncio

from meshweaver.peer import Peer
from meshweaver.routing_table import RoutingTable
from meshweaver.discovery import (
    start_discovery_server,
    iterative_discovery
)


async def main():

    NODE_COUNT = 10
    BASE_PORT = 8888

    # Create ten independent peers.
    peers = [
        Peer("127.0.0.1", BASE_PORT + i)
        for i in range(NODE_COUNT)
    ]

    # Create an individual routing table for each peer.
    routing_tables = {
        peer.node_id: RoutingTable(peer.node_id)
        for peer in peers
    }

    servers = []

    try:
        print(f"Starting {NODE_COUNT} MeshWeaver nodes...")

        # Start all ten discovery servers.
        for peer in peers:
            table = routing_tables[peer.node_id]

            server = await start_discovery_server(
                peer,
                table
            )

            servers.append(server)

        await asyncio.sleep(1)

        print("\nAll nodes started successfully.")

        # Each node joins through the first node.
        bootstrap_peer = peers[0]

        for peer in peers[1:]:
            print(
                f"\nNode {peer.port} joining through "
                f"bootstrap node {bootstrap_peer.port}..."
            )

            table = routing_tables[peer.node_id]

            await iterative_discovery(
                peer,
                bootstrap_peer.host,
                bootstrap_peer.port,
                table
            )

        # Allow the network to finish exchanging information.
        await asyncio.sleep(1)

        print("\n========== FINAL NETWORK RESULTS ==========")

        all_successful = True

        for peer in peers:
            table = routing_tables[peer.node_id]
            discovered_count = table.get_peer_count()

            print(
                f"Node {peer.port}: "
                f"{discovered_count}/{NODE_COUNT - 1} peers discovered"
            )

            if discovered_count != NODE_COUNT - 1:
                all_successful = False

        if all_successful:
            print(
                "\nSUCCESS: All 10 nodes discovered "
                "the other 9 peers!"
            )
        else:
            print(
                "\nINCOMPLETE: Some nodes have not "
                "discovered all peers."
            )

    finally:
        print("\nShutting down discovery servers...")

        for server in servers:
            server.close()

        await asyncio.sleep(0.1)


if __name__ == "__main__":
    asyncio.run(main())
