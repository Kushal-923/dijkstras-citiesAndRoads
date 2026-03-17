import heapq
import csv
import os


def load_graph_from_csv(csv_path):
    """Read the dataset CSV and build an adjacency-list graph (dict of dicts)."""
    graph = {}
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            origin = row['Origin'].strip()
            destination = row['Destination'].strip()
            distance = int(row['Distance'].strip())

            # Add edge in both directions (undirected road network)
            graph.setdefault(origin, {})[destination] = min(
                graph.get(origin, {}).get(destination, float('inf')), distance
            )
            graph.setdefault(destination, {})[origin] = min(
                graph.get(destination, {}).get(origin, float('inf')), distance
            )
    return graph


def dijkstra(graph, start_city, target_city):
    """Find the shortest path between two cities using Dijkstra's algorithm."""
    # Priority Queue: stores (cumulative_distance, current_city, path)
    pq = [(0, start_city, [start_city])]
    visited = set()

    while pq:
        (current_dist, current_node, path) = heapq.heappop(pq)

        if current_node in visited:
            continue

        # If we reach the target, the path is guaranteed to be optimal
        if current_node == target_city:
            return current_dist, path

        visited.add(current_node)

        for neighbor, weight in graph.get(current_node, {}).items():
            if neighbor not in visited:
                total_dist = current_dist + weight
                heapq.heappush(pq, (total_dist, neighbor, path + [neighbor]))

    return float("inf"), []


def main():
    # Load the road network from the CSV dataset
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            'indian-cities-dataset.csv')
    road_network = load_graph_from_csv(csv_path)

    # Show available cities
    cities = sorted(road_network.keys())
    print("=" * 50)
    print("  INDIAN CITIES ROAD NETWORK — SHORTEST PATH")
    print("=" * 50)
    print(f"\nAvailable cities ({len(cities)}):")
    for i, city in enumerate(cities, 1):
        print(f"  {i:2}. {city}")

    # Get user input
    print()
    start_city = input("Enter the starting city: ").strip()
    if start_city not in road_network:
        print(f"Error: '{start_city}' is not in the dataset.")
        return

    target_city = input("Enter the destination city: ").strip()
    if target_city not in road_network:
        print(f"Error: '{target_city}' is not in the dataset.")
        return

    if start_city == target_city:
        print("Start and destination are the same — distance is 0 km.")
        return

    # Run Dijkstra's algorithm
    distance, route = dijkstra(road_network, start_city, target_city)

    print()
    if distance == float("inf"):
        print(f"No route found from {start_city} to {target_city}.")
    else:
        print(f"Shortest road distance from {start_city} to {target_city}: {distance} km")
        print(f"Optimal Route: {' -> '.join(route)}")


if __name__ == '__main__':
    main()