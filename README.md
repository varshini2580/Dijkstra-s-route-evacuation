# Dijkstra-s-route-evacuation
Flood Evacuation Route Planner

A small-level project that finds the safest evacuation route during floods using graph algorithms. The system avoids flooded roads by assigning higher travel cost and computes the best path using Dijkstra’s algorithm.



📌Project Objective

To simulate a real-world evacuation system that:

Identifies safe routes during flood conditions
Avoids high-risk (flooded) roads
Provides optimal evacuation paths



📌Methodology

This project uses:

Graph representation of roads
Cost-based routing
Shortest path algorithm (Dijkstra)



📌Technologies Used
🐍 Python
📊 NetworkX
📈 Matplotlib

📌How It Works
Roads are modeled as a graph:
Nodes → Locations (A, B, C, …)
Edges → Roads
Each road has:
Distance
Flood level (0–3)
Cost is calculated as:
Cost = Distance × (1 + Flood_Level × 10)
The algorithm:
Avoids flooded roads automatically
Finds the safest path (minimum cost)

📌Flood Level Meaning
Level	Condition	Effect
0	Safe	Normal travel
1	Low flood	Slightly risky
2	Medium flood	High risk
3	High flood	Avoid completely

📌How to Run
1. Install dependencies
python -m pip install networkx matplotlib

2. Run the program
python flood_evacuation_mini_project.py
3. Provide input

Example:

Enter flood area/start location: A
Enter safe destination: G

Output
Displays:
Safest route
Total evacuation cost
Road details
Visual graph showing:
🟢 Safe roads
🟠 Flooded roads
🔵 Evacuation route

Example Output
Route: A -> C -> D -> G
Total evacuation cost: 19

