from collections import defaultdict, deque

class HMaze:
    def __init__(self, width: int, height: int, name: str):
        self.width: int = width
        self.height: int = height
        self.grid = defaultdict(list)
        self.name: str = name
        

    def add_undirected_edge(self,u,v):
        self.grid[u].append(v)
        self.grid[v].append(u)

    def get_directed_edges(self, u,v):
        return self.grid[u].append(v)
    
    def Pefecit_maze(self) -> bool:
        expected_cells = self.width * self.height
        if expected_cells <= 0:
            return False

        cells = set(self.grid)
        for neighbors in self.grid.values():
            cells.update(neighbors)
        if len(cells) != expected_cells:
            return False

        passage_count = 0
        for cell, neighbors in self.grid.items():
            if len(neighbors) != len(set(neighbors)):
                return False
            for neighbor in neighbors:
                if cell not in self.grid.get(neighbor, []):
                    return False
            passage_count += len(neighbors)

        passage_count //= 2
        if passage_count != expected_cells - 1:
            return False

        start = next(iter(cells))
        visited = {start}
        pending = deque([start])
        while pending:
            cell = pending.popleft()
            for neighbor in self.grid.get(cell, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    pending.append(neighbor)

        return len(visited) == expected_cells


