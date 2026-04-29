"""
Mini Project: Flood Evacuation Route Planner
--------------------------------------------
This is a small-level project version of a flood evacuation route system.

Features:
1. Uses a small sample road network.
2. Marks some roads as flooded.
3. Assigns high cost to flooded roads.
4. Finds the safest route using Dijkstra's algorithm.
5. Shows the route visually using matplotlib.

Required libraries:
    pip install networkx matplotlib
"""

import networkx as nx
import matplotlib.pyplot as plt

# road_name, start_node, end_node, distance, flood_level
#
# flood_level:
# 0 = safe
# 1 = low flood
# 2 = medium flood
# 3 = high flood

roads = [
    ("Road A", "A", "B", 4, 0),
    ("Road B", "A", "C", 2, 0),
    ("Road C", "B", "D", 5, 1),
    ("Road D", "C", "D", 8, 0),
    ("Road E", "C", "E", 10, 2),
    ("Road F", "D", "F", 6, 0),
    ("Road G", "E", "F", 3, 3),
    ("Road H", "B", "E", 7, 1),
    ("Road I", "F", "G", 4, 0),
    ("Road J", "E", "H", 5, 2),
    ("Road K", "G", "H", 6, 0),
    ("Road L", "D", "G", 9, 0),
]




positions = {
    "A": (0, 2),
    "B": (2, 3),
    "C": (2, 1),
    "D": (4, 2),
    "E": (4, 0),
    "F": (6, 2),
    "G": (8, 2),
    "H": (8, 0),
}


G = nx.Graph()

for road_name, start, end, distance, flood_level in roads:
    # Higher flood level means higher travel risk.
    # Cost formula:
    # safe road: distance * 1
    # low flood: distance * 11
    # medium flood: distance * 21
    # high flood: distance * 31
    evacuation_cost = distance * (1 + flood_level * 10)

    G.add_edge(
        start,
        end,
        road_name=road_name,
        distance=distance,
        flood_level=flood_level,
        weight=evacuation_cost,
    )



print("\nAvailable locations:", list(G.nodes))
print("Example start location: A")
print("Example safe location: H")

start_node = input("\nEnter flood area/start location: ").strip().upper()
safe_node = input("Enter safe destination: ").strip().upper()

if start_node not in G.nodes:
    print("Invalid start location.")
    exit()

if safe_node not in G.nodes:
    print("Invalid safe destination.")
    exit()


try:
    safest_path = nx.shortest_path(
        G,
        source=start_node,
        target=safe_node,
        weight="weight"
    )

    total_cost = nx.shortest_path_length(
        G,
        source=start_node,
        target=safe_node,
        weight="weight"
    )

    print("\nSafest evacuation route found!")
    print("Route:", " -> ".join(safest_path))
    print("Total evacuation cost:", total_cost)

    print("\nRoad details:")
    for i in range(len(safest_path) - 1):
        u = safest_path[i]
        v = safest_path[i + 1]
        data = G[u][v]

        print(
            f"{data['road_name']}: {u} to {v}, "
            f"distance={data['distance']}, "
            f"flood_level={data['flood_level']}, "
            f"cost={data['weight']}"
        )

except nx.NetworkXNoPath:
    print("No evacuation route available.")
    exit()



plt.figure(figsize=(9, 6))

safe_edges = []
low_flood_edges = []
medium_flood_edges = []
high_flood_edges = []

for u, v, data in G.edges(data=True):
    if data["flood_level"] == 0:
        safe_edges.append((u, v))
    elif data["flood_level"] == 1:
        low_flood_edges.append((u, v))
    elif data["flood_level"] == 2:
        medium_flood_edges.append((u, v))
    else:
        high_flood_edges.append((u, v))

nx.draw_networkx_nodes(G, positions, node_size=900)
nx.draw_networkx_labels(G, positions, font_size=12, font_weight="bold")

nx.draw_networkx_edges(G, positions, edgelist=safe_edges, width=2, edge_color="green", label="Safe road")
nx.draw_networkx_edges(G, positions, edgelist=low_flood_edges, width=2, edge_color="orange", label="Low flood")
nx.draw_networkx_edges(G, positions, edgelist=medium_flood_edges, width=2, edge_color="red", label="Medium flood")
nx.draw_networkx_edges(G, positions, edgelist=high_flood_edges, width=2, edge_color="darkred", style="dashed", label="High flood")


route_edges = list(zip(safest_path, safest_path[1:]))
nx.draw_networkx_edges(
    G,
    positions,
    edgelist=route_edges,
    width=5,
    edge_color="blue",
    label="Evacuation route"
)


edge_labels = {}
for u, v, data in G.edges(data=True):
    edge_labels[(u, v)] = data["road_name"]

nx.draw_networkx_edge_labels(G, positions, edge_labels=edge_labels, font_size=8)

plt.title("Flood Evacuation Route Planner")
plt.legend()
plt.axis("off")
plt.tight_layout()
plt.show()
