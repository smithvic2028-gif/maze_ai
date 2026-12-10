class HRunner:
    def __init__(self, maze):
        self._maze = maze

    def get_maze(self):
        return self._maze

    def get_arena(self):
        return self._maze.grid

    def get_bounds(self):
        return self._maze.width, self._maze.height