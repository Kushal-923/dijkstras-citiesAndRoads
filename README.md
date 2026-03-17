# 🗺️ Dijkstra's Shortest Path — Indian Cities Road Network

Find the shortest road distance and optimal route between **20 major Indian cities** using **Dijkstra's algorithm**.

## Features

- Reads city-to-city distances from a CSV dataset (`indian-cities-dataset.csv`)
- Builds a bidirectional weighted graph automatically
- Finds the shortest path and displays the optimal route
- Interactive CLI — choose any source and destination city

## Dataset

The included `indian-cities-dataset.csv` contains **86 road connections** between 20 cities:

> Agra, Ahmedabad, Bengaluru, Bhubaneswar, Chennai, Delhi, Goa, Hyderabad, Jaipur, Kanpur, Kochi, Kolkata, Lucknow, Mumbai, Patna, Pune, Thiruvananthapuram, Udaipur, Varanasi, Vishakhapatnam

Each row has: `Origin, Destination, Distance (km)`

## How to Run

**Prerequisites:** Python 3.x (no external libraries needed)

```bash
python dijkstras.py
```

You'll see a list of available cities. Enter your starting city and destination, and the program will output the shortest distance and route.

### Example

```
Enter the starting city: Delhi
Enter the destination city: Bengaluru

Shortest road distance from Delhi to Bengaluru: 2158 km
Optimal Route: Delhi -> Hyderabad -> Bengaluru
```

## How It Works

1. **Graph Construction** — The CSV is parsed into an adjacency list. Duplicate edges keep the shorter distance.
2. **Dijkstra's Algorithm** — A min-heap priority queue explores the nearest unvisited city first, guaranteeing the optimal path.
3. **Path Tracking** — The full route is tracked alongside distances so the optimal path can be displayed.

## Project Structure

```
dijkstras-citiesAndRoads/
├── dijkstras.py                 # Main script
├── indian-cities-dataset.csv    # Road distance dataset
└── README.md
```
