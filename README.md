# Pathfinding Visualizer

### A* Search and Greedy Best-First Search with Dynamic Obstacles

---

##  Project Description

This project is a Python-based pathfinding visualizer built using **Pygame**.

It implements and compares two search algorithms:

* A* Search
* Greedy Best-First Search

The program allows users to:

* Create a dynamic grid
* Place start and goal nodes
* Add and remove obstacles
* Switch between algorithms
* Switch between heuristic functions
* Simulate dynamic obstacles during movement
* View real-time performance metrics

This project demonstrates how different search strategies behave in static and dynamic environments.

---

##  Features

* Dynamic grid resizing
* Interactive obstacle placement (mouse controls)
* Two search algorithms (A* and Greedy)
* Two heuristic functions (Manhattan and Euclidean)
* Real-time visualization of:

  * Open nodes
  * Closed nodes
  * Final path
* Dynamic obstacle spawning during movement
* Automatic re-planning when path is blocked
* Performance metrics display:

  * Nodes expanded
  * Path length
  * Execution time
  * Selected algorithm and heuristic

---

##  Algorithms Implemented

### 1️⃣ A* Search

Formula used:

f(n) = g(n) + h(n)

* g(n): Cost from start to current node
* h(n): Heuristic estimate to goal

A* guarantees the shortest path when the heuristic is admissible.

---

### 2️⃣ Greedy Best-First Search

Formula used:

f(n) = h(n)

* Uses only heuristic value
* Does not guarantee shortest path
* Often faster in simple environments

---

##  Heuristics Used

* Manhattan Distance
* Euclidean Distance

Users can switch between heuristics during execution.

---

##  Requirements

* Python 3.10.x
* Pygame

Install Pygame using:

```
pip install pygame
```

---

##  How to Run the Project

1. Clone the repository:

```
git clone https://github.com/your-username/your-repository-name.git
```

2. Open the project folder:

```
cd your-repository-name
```

3. Run the program:

```
python main.py
```

The GUI window will open.

---

##  Controls

Mouse Controls:

* Left Click → Place start, goal, or obstacle
* Right Click → Remove node

Keyboard Controls:

* G → Switch between A* and Greedy
* M → Switch heuristic (Manhattan / Euclidean)
* W → Generate random obstacles
* ↑ / ↓ → Increase or decrease grid size
* SPACE → Start algorithm
* R → Clear grid

---

##  Visualization Colors

* Orange → Start node
* Turquoise → Goal node
* Black → Obstacle
* Green → Open set (frontier)
* Red → Closed set (visited nodes)
* Purple → Final path

---

##  Dynamic Environment

During movement, random obstacles may appear.
If the path becomes blocked:

* The algorithm automatically recalculates a new path
* The agent continues toward the goal

This simulates real-world dynamic environments.

---

##  Project Structure

```
main.py
README.md
```

---

##  Educational Purpose

This project is developed for educational purposes to understand:

* Search algorithms
* Heuristic functions
* Path optimality
* Algorithm efficiency
* Visualization of graph search

---

##  Author

Faryal Jafferi
AI2002 Artificial Intelligence
FAST NUCES CFD

---
