import pygame
import random
import math
import time
from queue import PriorityQueue

# ====================== COLORS ======================
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0) 
TURQUOISE = (64, 224, 208)
GREY = (128, 128, 128)

# ====================== SPOT CLASS ======================
class Spot:
    def __init__(self, row, col, width, total_rows):
        self.row = row
        self.col = col
        self.x = col * width
        self.y = row * width
        self.color = WHITE
        self.neighbors = []
        self.width = width
        self.total_rows = total_rows
        self.g = float("inf")
        self.f = float("inf")

    def get_pos(self):
        return self.row, self.col

    def is_closed(self):    return self.color == RED
    def is_open(self):      return self.color == GREEN
    def is_barrier(self):   return self.color == BLACK
    def is_start(self):     return self.color == ORANGE
    def is_end(self):       return self.color == TURQUOISE
    def is_path(self):      return self.color == PURPLE

    def reset(self):        self.color = WHITE
    def make_start(self):   self.color = ORANGE
    def make_closed(self):  self.color = RED
    def make_open(self):    self.color = GREEN
    def make_barrier(self): self.color = BLACK
    def make_end(self):     self.color = TURQUOISE
    def make_path(self):    self.color = PURPLE

    def draw(self, win):
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

    def update_neighbors(self, grid):
        self.neighbors = []
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]   # 4-way movement
        for dr, dc in dirs:
            r, c = self.row + dr, self.col + dc
            if 0 <= r < self.total_rows and 0 <= c < self.total_rows:
                if not grid[r][c].is_barrier():
                    self.neighbors.append(grid[r][c])

    def __lt__(self, other):
        return self.f < other.f


# ====================== HEURISTIC ======================
def heuristic(p1, p2, h_type):
    x1, y1 = p1
    x2, y2 = p2
    if h_type == "manhattan":
        return abs(x1 - x2) + abs(y1 - y2)
    return math.hypot(x1 - x2, y1 - y2)   # Euclidean


# ====================== ALGORITHM (Generator) ======================
def algorithm(grid, start, end, h_type, is_a_star, draw_func):
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    came_from = {}
    g_score = {spot: float("inf") for row in grid for spot in row}
    g_score[start] = 0
    f_score = {spot: float("inf") for row in grid for spot in row}
    f_score[start] = heuristic(start.get_pos(), end.get_pos(), h_type)

    open_set_hash = {start}
    nodes_expanded = 0

    while not open_set.empty():
        current = open_set.get()[2]
        open_set_hash.remove(current)

        if current == end:
            # Reconstruct path
            path = []
            temp = current
            while temp in came_from:
                temp = came_from[temp]
                if temp != start:
                    temp.make_path()
                path.append(temp)
            path.reverse()
            return True, nodes_expanded, path

        for neighbor in current.neighbors:
            temp_g = g_score[current] + 1
            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = (g_score[neighbor] if is_a_star else 0) + heuristic(neighbor.get_pos(), end.get_pos(), h_type)

                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_open()

        draw_func()
        if current != start:
            current.make_closed()
            nodes_expanded += 1

        yield

    return False, nodes_expanded, []


# ====================== MAIN ======================
def main():
    pygame.init()
    WIDTH = 800
    WIN = pygame.display.set_mode((WIDTH, WIDTH + 160))
    pygame.display.set_caption("Dynamic Pathfinding Agent - A*/GBFS")

    ROWS = 40
    grid = [[Spot(i, j, WIDTH // ROWS, ROWS) for j in range(ROWS)] for i in range(ROWS)]

    start = grid[5][5]
    end = grid[ROWS-6][ROWS-6]
    start.make_start()
    end.make_end()

    run = True
    started = False
    algorithm_gen = None
    current_h = "manhattan"
    current_algo = "A*"
    dynamic_mode = False
    agent_path = []
    agent_idx = 0
    nodes_expanded = 0
    path_length = 0
    exec_time = 0.0
    last_spawn = time.time()

    clock = pygame.time.Clock()

    def draw():
        WIN.fill(WHITE)
        for row in grid:
            for spot in row:
                spot.draw(WIN)

        # Grid lines
        gap = WIDTH // ROWS
        for i in range(ROWS + 1):
            pygame.draw.line(WIN, GREY, (0, i * gap), (WIDTH, i * gap))
            pygame.draw.line(WIN, GREY, (i * gap, 0), (i * gap, WIDTH))

        # Dashboard
        font = pygame.font.SysFont("comicsans", 20)
        texts = [
            f"Algorithm: {current_algo}   |   Heuristic: {current_h.upper()}",
            f"Nodes Expanded: {nodes_expanded}   |   Path Length: {path_length}",
            f"Time: {exec_time:.1f} ms   |   Dynamic Mode: {'ON' if dynamic_mode else 'OFF'}",
            f"Grid Size: {ROWS} x {ROWS}",
            "SPACE = Start   |   D = Dynamic   |   R = Reset   |   M = Heuristic   |   G = Algo   |   W = Random Walls   |   ↑↓ = Size"
        ]
        y = WIDTH + 10
        for txt in texts:
            label = font.render(txt, True, BLACK)
            WIN.blit(label, (10, y))
            y += 28

        pygame.display.update()

    while run:
        clock.tick(120)
        draw()

        # === Algorithm Step ===
        if algorithm_gen:
            try:
                next(algorithm_gen)
            except StopIteration as e:
                success, nodes, path = e.value if isinstance(e.value, tuple) else (False, 0, [])
                algorithm_gen = None
                started = False
                nodes_expanded = nodes
                if success:
                    agent_path = path
                    agent_idx = 0
                    path_length = len(path)
                else:
                    agent_path = []

        # === Dynamic Mode: Move Agent + Spawn Obstacles ===
        if dynamic_mode and agent_path and agent_idx < len(agent_path):
            if pygame.time.get_ticks() % 60 == 0:          # movement speed
                next_spot = agent_path[agent_idx]
                if next_spot.is_barrier():                 # blocked → replan
                    print("Obstacle blocked path! Replanning...")
                    current_pos = agent_path[agent_idx - 1] if agent_idx > 0 else start
                    current_pos.make_start()
                    # Re-run algorithm
                    for row in grid:
                        for spot in row:
                            if spot.color not in (BLACK, ORANGE, TURQUOISE):
                                spot.reset()
                            spot.update_neighbors(grid)
                    start_time = time.time()
                    algorithm_gen = algorithm(grid, current_pos, end, current_h, current_algo == "A*", draw)
                    exec_time = (time.time() - start_time) * 1000
                    agent_path = []
                else:
                    # Move
                    if agent_idx > 0:
                        agent_path[agent_idx - 1].reset()
                    start.reset()
                    next_spot.make_start()
                    start = next_spot
                    agent_idx += 1

                # Spawn random obstacle
                if time.time() - last_spawn > 0.25 and random.random() < 0.35:
                    last_spawn = time.time()
                    for _ in range(30):   # try 30 times
                        r = random.randint(0, ROWS-1)
                        c = random.randint(0, ROWS-1)
                        s = grid[r][c]
                        if not s.is_barrier() and s != start and s != end and s not in agent_path:
                            s.make_barrier()
                            break

        # === Event Handling ===
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if pygame.mouse.get_pressed()[0] and not started:   # Left click
                pos = pygame.mouse.get_pos()
                if pos[1] < WIDTH:
                    row, col = pos[1] // (WIDTH // ROWS), pos[0] // (WIDTH // ROWS)
                    spot = grid[row][col]
                    if not start:
                        start = spot
                        spot.make_start()
                    elif not end and spot != start:
                        end = spot
                        spot.make_end()
                    elif spot != start and spot != end:
                        spot.make_barrier()

            if pygame.mouse.get_pressed()[2] and not started:   # Right click
                pos = pygame.mouse.get_pos()
                if pos[1] < WIDTH:
                    row, col = pos[1] // (WIDTH // ROWS), pos[0] // (WIDTH // ROWS)
                    spot = grid[row][col]
                    if spot.is_barrier():
                        spot.reset()
                    elif spot == start:
                        start = None
                        spot.reset()
                    elif spot == end:
                        end = None
                        spot.reset()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and start and end and not started:
                    started = True
                    for row in grid:
                        for spot in row:
                            spot.update_neighbors(grid)
                            if spot.color not in (BLACK, ORANGE, TURQUOISE):
                                spot.reset()
                    start_time = time.time()
                    algorithm_gen = algorithm(grid, start, end, current_h, current_algo == "A*", draw)
                    exec_time = (time.time() - start_time) * 1000

                if event.key == pygame.K_d:
                    dynamic_mode = not dynamic_mode

                if event.key == pygame.K_r:
                    ROWS = 40
                    grid = [[Spot(i, j, WIDTH // ROWS, ROWS) for j in range(ROWS)] for i in range(ROWS)]
                    start = grid[5][5]
                    end = grid[ROWS-6][ROWS-6]
                    start.make_start()
                    end.make_end()
                    agent_path = []
                    started = False
                    algorithm_gen = None

                if event.key == pygame.K_m:
                    current_h = "euclidean" if current_h == "manhattan" else "manhattan"

                if event.key == pygame.K_g:
                    current_algo = "GBFS" if current_algo == "A*" else "A*"

                if event.key == pygame.K_w:   # Random walls
                    for row in grid:
                        for spot in row:
                            if random.random() < 0.28 and spot != start and spot != end:
                                spot.make_barrier()

                if event.key == pygame.K_UP and ROWS > 20:
                    ROWS = max(20, ROWS - 10)
                    grid = [[Spot(i, j, WIDTH // ROWS, ROWS) for j in range(ROWS)] for i in range(ROWS)]
                    start = grid[5][5]
                    end = grid[ROWS-6][ROWS-6]
                    start.make_start()
                    end.make_end()

                if event.key == pygame.K_DOWN and ROWS < 60:
                    ROWS = min(60, ROWS + 10)
                    grid = [[Spot(i, j, WIDTH // ROWS, ROWS) for j in range(ROWS)] for i in range(ROWS)]
                    start = grid[5][5]
                    end = grid[ROWS-6][ROWS-6]
                    start.make_start()
                    end.make_end()

    pygame.quit()


if __name__ == "__main__":
    main()
