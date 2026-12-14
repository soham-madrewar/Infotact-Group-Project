"""Interactive local demonstration of the MeshWeaver group project."""
import asyncio
import operator

from meshweaver.peer import Peer
from meshweaver.routing_table import RoutingTable
from meshweaver.discovery import start_discovery_server, iterative_discovery
from meshweaver.gossip import start_gossip_service
from meshweaver.monitor import get_resource_usage


async def main():
    peers = [Peer("127.0.0.1", port) for port in (8888, 8889, 8890)]
    tables = [RoutingTable(peer.node_id) for peer in peers]
    servers, gossip = [], []
    try:
        for peer, table in zip(peers, tables):
            servers.append(await start_discovery_server(peer, table))
        for i in (1, 2, 0):
            seed = peers[1 if i == 0 else 0]
            await iterative_discovery(peers[i], seed.host, seed.port, tables[i])
        for peer, table in zip(peers, tables):
            gossip.append(await start_gossip_service(peer, table))
        while True:
            print("\n=== MeshWeaver | Infotact Group Project ===")
            print("1. Show discovered peers")
            print("2. Local CPU and RAM usage")
            print("3. Show received gossip updates")
            print("4. Execute local arithmetic task")
            print("5. Exit")
            choice = (await asyncio.to_thread(input, "Choice: ")).strip()
            if choice == "1":
                for peer, table in zip(peers, tables):
                    print(f"Node {peer.port}:")
                    for other in table.get_closest_peers(peer.node_id, count=20):
                        print(f"  {other.node_id[:8]} {other.host}:{other.port}")
            elif choice == "2":
                usage = await asyncio.to_thread(get_resource_usage)
                for key, value in usage.items():
                    print(f"{key}: {value}")
            elif choice == "3":
                for peer, service in zip(peers, gossip):
                    print(f"Node {peer.port}: {len(service.resource_table)} updates")
                    for node, usage in service.resource_table.items():
                        print(f"  {node[:8]} CPU={usage['cpu_percent']}% RAM={usage['ram_percent']}%")
            elif choice == "4":
                try:
                    a = float(await asyncio.to_thread(input, "First number: "))
                    b = float(await asyncio.to_thread(input, "Second number: "))
                    print("Local task result:", await asyncio.to_thread(operator.add, a, b))
                except ValueError:
                    print("Enter valid numbers.")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
    finally:
        for service in gossip:
            service.close()
        await asyncio.gather(*(service.task for service in gossip), return_exceptions=True)
        for server in servers:
            server.close()
        await asyncio.sleep(0.1)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        print("\nMeshWeaver stopped.")
    except OSError as error:
        print(f"Network error: {error}")
